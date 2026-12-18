---
name: version-commit
description: Commit version saves the intended project changes to the configured GitHub repository and branch and returns the published commit.
---

# Commit version

1. Read the target identity, release profile and project_github in assets/core/definitions.md. Inspect the current branch, tracking branch, fetch and push URLs and any outgoing commits. Match the **push** destination to the configured owner/repository, including SSH and HTTPS forms. A clone can still point to its template. Resolve missing or ambiguous destination, branch, or file scope before pushing. A local-only target needs an explicitly supplied GitHub destination before publication.
2. Inspect the working and staged diffs, including untracked files, staged unrelated work and generated artifacts. Select only the intended changes. Verify the version being committed with the checks from Verify all and review its evidence. Preserve unrelated staged or unstaged work. Report blocking failures and distinguish pending human review from completed checks.
3. A request to commit this version authorizes a normal commit and push to the agreed branch. Use a descriptive commit message and inspect the exact commit and outgoing history before pushing. If the intended commit already exists, reuse it. If the remote already has it and the tree has no intended changes, return the existing commit.
4. Push to the verified destination and branch. Respect branch protections and divergent history; report any required pull request or reconciliation. After a failed push, retain the local commit for retry. Verify the remote branch contains the intended SHA, check available CI, and return the GitHub commit link and any unresolved result. Tags, releases and deployments are separate requests.
