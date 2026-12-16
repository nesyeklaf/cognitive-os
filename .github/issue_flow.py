"""Transition one story using gh. Run 'test' offline or 'show OWNER/REPO N' first."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ALLOWED = {
    "Open": {"In Progress", "Blocked"},
    "In Progress": {"Verification", "Blocked"},
    "Verification": {"Review", "In Progress", "Blocked"},
    "Review": {"Done", "In Progress", "Blocked"},
    "Blocked": {"In Progress", "Open"},
    "Done": {"Open"},
}
HEADINGS = ["Goal", "Standing rules", "Acceptance criteria", "Verification",
            "Current state", "Next step"]


def inspect(issue):
    body = issue["body"].replace("\r\n", "\n")
    if re.findall(r"^## (.+)$", body, re.M) != HEADINGS or "pull_request" in issue:
        raise ValueError("Expected the six story headings in order")
    status, = re.findall(r"^\*\*Status\*\* — (.+)$", body, re.M)
    labels = [x["name"] for x in issue["labels"]]
    if status not in ALLOWED or [x for x in labels if x.startswith("status:")] != ["status:" + status.lower()]:
        raise ValueError("Inconsistent status")
    if issue["state"] != ("closed" if status == "Done" else "open"):
        raise ValueError("Inconsistent native state")
    criteria = body.split("## Acceptance criteria\n")[1].split("\n## Verification")[0]
    boxes = re.findall(r"^- \[([ xX])\] \S", criteria, re.M)
    if not boxes or len(boxes) != len(re.findall(r"^- ", criteria, re.M)):
        raise ValueError("Expected checkable criteria")
    if status == "Done" and (" " in boxes or not re.search(r"^\*\*Evidence\*\* — \S", body, re.M)
                             or "Pending verification." in body):
        raise ValueError("Missing completion evidence")
    return status, labels


def change(issue, target, evidence, step, verified=False):
    old, labels = inspect(issue)
    if target not in ALLOWED[old] or not evidence.strip() or not step.strip():
        raise ValueError("Illegal transition or missing evidence / next step")
    body = issue["body"].replace("\r\n", "\n").split("## Current state\n")[0]
    if verified:
        if target != "Review":
            raise ValueError("Only certify verified results at review")
        start, rest = body.split("## Acceptance criteria\n")
        checks, end = rest.split("## Verification\n")
        body = start + "## Acceptance criteria\n" + checks.replace("- [ ] ", "- [x] ") + "## Verification\n" + end
    if old == "Done" or target == "In Progress":
        body = re.sub(r"^- \[[xX]\] ", "- [ ] ", body, flags=re.M)
    body += f"## Current state\n\n**Status** — {target}\n\n**Evidence** — {evidence}\n\n## Next step\n\n{step}"
    labels = [x for x in labels if not x.startswith("status:")] + ["status:" + target.lower()]
    state = "closed" if target == "Done" else "open"
    inspect(dict(body=body, state=state, labels=[dict(name=x) for x in labels]))
    patch = dict(body=body, labels=labels, state=state)
    if state != issue["state"]:
        patch.update(state_reason="completed" if state == "closed" else "reopened")
    return patch


def api(url, data=None):
    cmd = ["gh", "api", url]
    if data is not None:
        cmd += ["-X", "PATCH", "--input", "-"]
    return json.loads(subprocess.check_output(cmd, input=json.dumps(data).encode() if data else None))


def move(repo, number, target, evidence, step, verified=False):
    url = f"repos/{repo}/issues/{int(number)}"
    before = api(url)
    patch = change(before, target, evidence, step, verified)
    actual = api(url, patch)
    if (inspect(actual)[0] != target or actual["body"].strip() != patch["body"].strip()
            or sorted(x["name"] for x in actual["labels"]) != sorted(patch["labels"])):
        raise RuntimeError("Unexpected write result. Inspect the issue before retrying.")
    print(number, target, flush=True)


def test():
    source = (Path(__file__).parent / "ISSUE_TEMPLATE/story.md").read_text(encoding="utf-8")
    initial = source.split("---\n", 2)[-1].replace("[Open / In progress / Blocked / Complete]", "Open")
    i = dict(body=initial, labels=[dict(name="status:open"), dict(name="type:story")], state="open")

    def reject(fn):
        try:
            fn()
        except ValueError:
            return
        raise AssertionError("Invalid change passed")

    def apply(target, verified=False):
        result = change(i, target, "Test observation", "Check", verified)
        i.update(result, labels=[dict(name=x) for x in result["labels"]])
        if "type:story" not in inspect(i)[1]:
            raise AssertionError("Lost unrelated label")

    reject(lambda: apply("Done"))
    reject(lambda: inspect(dict(i, body=i["body"].replace("## Verification", "## Missing"))))
    apply("In Progress")
    apply("Blocked")
    apply("In Progress")
    apply("Verification")
    reject(lambda: apply("Done"))
    apply("Review")
    reject(lambda: apply("Done"))
    apply("In Progress")
    apply("Verification")
    apply("Review", True)
    reject(lambda: change(i, "Done", "", "None"))
    apply("Done")
    apply("Open")
    if "- [x]" in i["body"]:
        raise AssertionError("Reopened with stale evidence")
    print("PASS lifecycle, blocking, reopening, heading, evidence, labels and closure guards")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["test", "show", "move"])
    p.add_argument("repo", nargs="?")
    p.add_argument("number", nargs="?", type=int)
    p.add_argument("--to", choices=ALLOWED)
    p.add_argument("--evidence")
    p.add_argument("--next")
    p.add_argument("--verified", action="store_true", help="Certify all acceptance checks at Review")
    a = p.parse_args()
    if a.action == "test":
        test()
    elif not a.repo or not a.number:
        p.error("Specify OWNER/REPO and issue number")
    elif a.action == "show":
        print(inspect(api(f"repos/{a.repo}/issues/{a.number}")))
    elif a.to and a.evidence and a.next:
        move(a.repo, a.number, a.to, a.evidence, a.next, a.verified)
    else:
        p.error("Specify --to, --evidence and --next")
