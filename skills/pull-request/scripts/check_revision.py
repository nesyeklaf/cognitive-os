"""Confirm revision identity and detect scheduled merges. Does not grant readiness."""
import argparse
import json
import re
import subprocess
import sys


QUERY = """
query Revision($owner: String!, $repo: String!, $pr: Int!) {
  repository(owner: $owner, name: $repo) {
    pullRequest(number: $pr) {
      state headRefOid baseRefOid baseRefName
      autoMergeRequest { enabledAt }
      mergeQueueEntry { position }
    }
  }
}
"""


def inspect(response, target, head, base):
    if not isinstance(response, dict) or response.get("errors"):
        return "UNKNOWN"
    try:
        pr = response["data"]["repository"]["pullRequest"]
        if pr["state"] in ("CLOSED", "MERGED"):
            return pr["state"]
        if pr["state"] != "OPEN":
            return "UNKNOWN"
        if pr["autoMergeRequest"] is not None or pr["mergeQueueEntry"] is not None:
            return "SCHEDULED"
        if (pr["baseRefName"], pr["headRefOid"], pr["baseRefOid"]) != (target, head, base):
            return "CHANGED"
        return "MATCH"
    except (KeyError, TypeError):
        return "UNKNOWN"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--pr", required=True, type=int)
    parser.add_argument("--target", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--base", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repo) or args.pr < 1:
        parser.error("Use owner/repo and a positive PR number")
    if not args.target or not all(re.fullmatch("[0-9a-f]{40}", x) for x in (args.head, args.base)):
        parser.error("Use a target branch and full GitHub commit IDs")
    owner, repo = args.repo.split("/")
    command = ["gh", "api", "graphql", "-f", "query=" + QUERY, "-f", "owner=" + owner,
               "-f", "repo=" + repo, "-F", f"pr={args.pr}"]
    try:
        data = json.loads(subprocess.check_output(command, timeout=30))
        result = inspect(data, args.target, args.head, args.base)
    except (ValueError, OSError, subprocess.SubprocessError):
        result = "UNKNOWN"
    print(result)
    return 0 if result == "MATCH" else 2 if result == "UNKNOWN" else 1


if __name__ == "__main__":
    sys.exit(main())
