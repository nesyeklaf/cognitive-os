# Work from the issue

Use **Story** when creating an issue. Keep one current status label. The issue stays open until Done. The label timeline records each transition. Keep the latest evidence in the body and link the exact revision or run. Add a native parent for contribution and a separate blocking dependency for a true prerequisite.

1. **Open** records the user's outcome, scope, example, counterexample, protected behavior and a falsifiable check. Rank executable stories by value, uncertainty and cost.
2. **In Progress** means actual work has begun. Start one executable story at a time. Parent epics summarize their children. On restart check the files, revision and test names before relying on old evidence.
3. **Verification** means a result exists. Exercise the boundary and the protected behavior. A passing count alone is insufficient. An inconclusive experiment is valid when its question was tested and the uncertainty is explicit.
4. **Review** compares evidence with the original goal. Certify the criteria only after inspection. Return to In Progress if the result fails. Manual review remains necessary.
5. **Done** closes the issue with evidence. Reopen to Open if it goes stale. **Blocked** records the failed prerequisite, who can remove it and what can proceed meanwhile. Resume at In Progress or return to Open.

Use the GitHub CLI with repository access from a trusted checkout. Inspect the latest body and avoid concurrent edits. Each move writes the body, labels and native state together and validates the response. The helper is an explicit command, not a server-side policy. Direct edits can bypass it.

```sh
python -B .github/issue_flow.py test
python -B .github/issue_flow.py show OWNER/REPO NUMBER
python -B .github/issue_flow.py move OWNER/REPO NUMBER --to "In Progress" --evidence "Observed baseline and revision" --next "Reproduce the boundary failure"
```

Replace the example evidence and step with observations. Use `--verified` at Review only after checking every criterion. Otherwise mark individual boxes on GitHub. Include the verified results again in the final transition. Labels describe type, area and measurement. Use `type:epic` for parents and `type:story` for children. Add `type:experiment` for controlled comparisons. Do not copy private study data to public tickets.
