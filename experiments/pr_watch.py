"""Read one pull request. Never write to GitHub or infer merge permission."""

import argparse
import json
import re
import subprocess
import time
from pathlib import Path

QUERY = """
query Snapshot($owner:String!, $name:String!, $number:Int!) {
  repository(owner:$owner, name:$name) {
    pullRequest(number:$number) {
      state isDraft headRefOid baseRefOid mergeStateStatus reviewDecision
      reviewThreads(first:100) { pageInfo { hasNextPage } nodes { isResolved } }
      latestOpinionatedReviews(first:100) {
        pageInfo { hasNextPage }
        nodes { state commit { oid } }
      }
      commits(last:1) { nodes { commit {
        oid
        statusCheckRollup {
          state
          contexts(first:100) {
            pageInfo { hasNextPage }
            nodes {
              ... on CheckRun { name status conclusion }
              ... on StatusContext { context state }
            }
          }
        }
      } } }
    }
  }
}
"""


def page(data):
    if data["pageInfo"]["hasNextPage"] is not False:
        raise ValueError("Incomplete page")
    return data["nodes"]


def normalize(data):
    if data.get("errors"):
        raise ValueError("GraphQL failure")
    pr = data["data"]["repository"]["pullRequest"]
    head = pr["headRefOid"]
    summary = dict(head=head, base=pr["baseRefOid"], state=pr["state"])
    if pr["state"] in ("CLOSED", "MERGED"):
        return summary
    (last,) = pr["commits"]["nodes"]
    if last["commit"]["oid"] != head:
        raise ValueError("Head changed")
    rollup = last["commit"]["statusCheckRollup"]
    checks = {}
    for c in page(rollup["contexts"]) if rollup else []:
        if "name" in c:
            name = c["name"]
            status = c["conclusion"] if c["status"] == "COMPLETED" else "PENDING"
        else:
            name, status = c["context"], c["state"]
        if name in checks:
            raise ValueError("Ambiguous check name")
        checks[name] = status
    reviews = page(pr["latestOpinionatedReviews"])
    approval = any(
        x["state"] == "APPROVED" and (x["commit"] or {}).get("oid") == head
        for x in reviews
    )
    return dict(
        **summary,
        checks=checks,
        rollup=rollup["state"] if rollup else "PENDING",
        draft=pr["isDraft"],
        merge=pr["mergeStateStatus"],
        review=pr["reviewDecision"],
        approval=approval,
        threads=sum(x["isResolved"] is not True for x in page(pr["reviewThreads"])),
    )


def signal(snapshot, required):
    """Report one signal. READY requires positive evidence for the entire snapshot."""
    try:
        s = snapshot
        if not isinstance(s, dict) or not all(
            isinstance(s[x], str) and s[x] for x in ("base", "head")
        ):
            return "UNKNOWN"
        if s["state"] in ("CLOSED", "MERGED"):
            return s["state"]
        if (
            s["state"] != "OPEN"
            or not required
            or not all(isinstance(x, str) and x for x in required)
        ):
            return "UNKNOWN"
        if (
            not isinstance(s["checks"], dict)
            or type(s["threads"]) is not int
            or s["threads"] < 0
        ):
            return "UNKNOWN"
        if s["merge"] in ("BEHIND", "DIRTY"):
            return "UPDATE"
        if s["threads"] or s["review"] == "CHANGES_REQUESTED":
            return "REVIEW"
        failed = {
            "FAILURE",
            "ERROR",
            "TIMED_OUT",
            "CANCELLED",
            "ACTION_REQUIRED",
            "STALE",
            "STARTUP_FAILURE",
        }
        if s["rollup"] in failed or any(v in failed for v in s["checks"].values()):
            return "FIX"
        if s["merge"] == "UNKNOWN" or s["draft"] is not False:
            return "WAIT"
        if s["review"] not in (None, "APPROVED", "REVIEW_REQUIRED"):
            return "UNKNOWN"
        if s["review"] != "APPROVED" or s["approval"] is not True:
            return "WAIT"
        if not all(s["checks"].get(k) == "SUCCESS" for k in required):
            return "WAIT"
        if s["merge"] != "CLEAN" or s["rollup"] != "SUCCESS":
            return "WAIT"
        return "READY"
    except (TypeError, KeyError):
        return "UNKNOWN"


def fetch(repo, number):
    owner, name = repo.split("/")
    command = [
        "gh",
        "api",
        "graphql",
        "-f",
        "query=" + QUERY,
        "-f",
        "owner=" + owner,
        "-f",
        "name=" + name,
        "-F",
        "number=" + str(number),
    ]
    result = subprocess.run(command, capture_output=True, timeout=30, check=True)
    return normalize(json.loads(result.stdout))


def observe(read, required, count, delay, pause=time.sleep):
    previous = None
    for i in range(count):
        if i:
            pause(delay)
        try:
            s = read()
            if not isinstance(s, dict):
                raise ValueError("Invalid snapshot")
            state = signal(s, required)
        except (
            ValueError,
            TypeError,
            KeyError,
            AttributeError,
            OSError,
            subprocess.SubprocessError,
        ):
            s = {}
            state = "UNKNOWN"
        # Include the evidence, so a changed check or base wakes a waiting host.
        key = json.dumps([state, s], sort_keys=True)
        if key != previous:
            yield dict(
                sample=i + 1, signal=state, head=s.get("head"), base=s.get("base")
            )
            previous = key
        if state != "WAIT":
            return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--repo")
    source.add_argument("--snapshot", type=Path)
    parser.add_argument("--pr", type=int)
    parser.add_argument("--require", action="append", required=True)
    parser.add_argument("--polls", type=int, default=1)
    parser.add_argument("--interval", type=int, default=30)
    a = parser.parse_args()
    if (
        not 1 <= a.polls <= 120
        or not 5 <= a.interval <= 3600
        or not all(k.strip() for k in a.require)
    ):
        parser.error("Use 1..120 samples, 5..3600 seconds, and named checks")
    if a.repo is not None:
        if (
            not re.fullmatch(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+", a.repo)
            or not a.pr
            or a.pr < 1
        ):
            parser.error("Specify owner/name and a positive PR number")
    elif a.pr is not None or a.polls != 1:
        parser.error("Local snapshots are single samples")

    def read():
        return (
            fetch(a.repo, a.pr)
            if a.repo
            else json.loads(a.snapshot.read_text(encoding="utf-8"))
        )

    for event in observe(read, a.require, a.polls, a.interval):
        print(json.dumps(event), flush=True)
    return (
        0
        if event["signal"] in ("READY", "MERGED")
        else 2
        if event["signal"] == "UNKNOWN"
        else 1
    )


if __name__ == "__main__":
    raise SystemExit(main())
