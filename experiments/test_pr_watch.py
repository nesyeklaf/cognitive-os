import unittest
from unittest.mock import patch
import subprocess
import pr_watch as w


def clean():
    return dict(
        state="OPEN",
        head="b",
        base="a",
        draft=False,
        merge="CLEAN",
        threads=0,
        review="APPROVED",
        approval=True,
        checks={"unit": "SUCCESS"},
        rollup="SUCCESS",
    )


def connection(*nodes):
    return dict(pageInfo=dict(hasNextPage=False), nodes=list(nodes))


def sample():
    checks = connection(
        dict(name="unit", status="COMPLETED", conclusion="SUCCESS"),
        dict(context="lint", state="SUCCESS"),
    )
    return dict(
        state="OPEN",
        headRefOid="b",
        baseRefOid="a",
        isDraft=False,
        mergeStateStatus="CLEAN",
        reviewDecision="APPROVED",
        commits=connection(
            dict(
                commit=dict(
                    oid="b", statusCheckRollup=dict(state="SUCCESS", contexts=checks)
                )
            )
        ),
        reviewThreads=connection(),
        latestOpinionatedReviews=connection(
            dict(state="APPROVED", commit=dict(oid="b"))
        ),
    )


def from_pr(pr):
    return w.normalize(dict(data=dict(repository=dict(pullRequest=pr))))


class Monitor(unittest.TestCase):
    def test_require_positive_evidence(self):
        self.assertEqual(w.signal(clean(), ["unit"]), "READY")
        for field in clean():
            s = clean()
            del s[field]
            self.assertNotEqual(w.signal(s, ["unit"]), "READY", field)
        self.assertEqual(w.signal(clean(), ["missing"]), "WAIT")
        self.assertEqual(w.signal(clean(), []), "UNKNOWN")
        for status in ("SKIPPED", "NEUTRAL", "PENDING", "FAILURE", None):
            self.assertNotEqual(
                w.signal(dict(clean(), checks={"unit": status}), ["unit"]), "READY"
            )

    def test_live_shape(self):
        s = sample()
        self.assertEqual(w.signal(from_pr(s), ["unit", "lint"]), "READY")
        s["latestOpinionatedReviews"]["nodes"][0]["commit"]["oid"] = "old"
        self.assertEqual(w.signal(from_pr(s), ["unit"]), "WAIT")
        s["commits"]["nodes"][0]["commit"]["oid"] = "old"
        with self.assertRaises(ValueError):
            from_pr(s)
        s = sample()
        s["reviewThreads"]["pageInfo"]["hasNextPage"] = True
        with self.assertRaises(ValueError):
            from_pr(s)
        s = sample()
        s["commits"]["nodes"][0]["commit"]["statusCheckRollup"]["contexts"][
            "nodes"
        ].append(dict(context="unit", state="FAILURE"))
        with self.assertRaises(ValueError):
            from_pr(s)

    def test_stop(self):
        for change, state in [
            ({"threads": 1}, "REVIEW"),
            ({"review": "CHANGES_REQUESTED"}, "REVIEW"),
            ({"state": "MERGED"}, "MERGED"),
            ({"state": "CLOSED"}, "CLOSED"),
            ({"merge": "BEHIND"}, "UPDATE"),
            ({"merge": "DIRTY"}, "UPDATE"),
            ({"rollup": "FAILURE"}, "FIX"),
            ({"draft": True}, "WAIT"),
        ]:
            self.assertEqual(w.signal(dict(clean(), **change), ["unit"]), state)

    def test_deduplicate_and_bound(self):
        pending = dict(clean(), approval=False)
        items = iter(
            [pending, pending, dict(pending, head="c"), dict(clean(), head="c")]
        )
        sleeps = []
        events = list(w.observe(items.__next__, ["unit"], 4, 20, sleeps.append))
        self.assertEqual([x["sample"] for x in events], [1, 3, 4])
        self.assertEqual(sleeps, [20] * 3)
        self.assertEqual(
            len(list(w.observe(lambda: pending, ["unit"], 2, 30, lambda _: None))), 1
        )

    def test_fail_closed(self):
        with patch(
            "pr_watch.subprocess.run",
            side_effect=subprocess.CalledProcessError(1, "gh"),
        ) as run:
            events = list(w.observe(lambda: w.fetch("a/b", 1), ["unit"], 2, 20))
            self.assertEqual(events[0]["signal"], "UNKNOWN")
            self.assertEqual(run.call_count, 1)
            self.assertNotIn("mutation", w.QUERY.lower())
        for s in ({}, None, [], dict(clean(), checks=None)):
            self.assertEqual(
                list(w.observe(lambda: s, ["unit"], 1, 10))[0]["signal"], "UNKNOWN"
            )


if __name__ == "__main__":
    unittest.main()
