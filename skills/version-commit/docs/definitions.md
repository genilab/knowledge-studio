# version-commit Definitions

## Purpose

Save intended project changes to the configured GitHub repository.

## Operation

Resolve the destination, verify the intended version, commit selected changes, push the correct branch and confirm the remote revision. Reuse an existing local commit when retrying.

## Requirements

- **Format:** Return the verified commit link and CI outcome.
- **Guidelines:** Check the actual push destination against project configuration.
- **Structure:** Use the owning checkout and branch.
- **Operation:** Preserve unrelated work and avoid empty or duplicate commits.
