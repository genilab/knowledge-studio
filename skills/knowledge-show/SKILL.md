---
name: knowledge-show
description: Show topics and source-backed information without changing files.
---

# Show Knowledge

Read [the knowledge schema](../topic-create/docs/knowledge-schema.md), owned by topic-create. Resolve the project root from the package's `skills/` tree. Use `knowledge/INDEX.md` to locate topics, which normally live under `knowledge/`. Read valid indexed records from earlier layouts in place and report that they need migration. Reject path escapes and symlinks outside the root.

## Workflow

1. Read the Knowledge topics table in `knowledge/INDEX.md` and follow its relative links to topic records; identify missing or malformed records without repairing them.
2. For ALL, present topics and their recorded scopes. For one topic, resolve its identity and show its Summary and Documents list, document descriptions and original source links where available. Report missing or inconsistent records.
3. State when the requested topic or answer is absent. For a topic, lead with what the collection covers, link its overview and provide a source the reader can inspect when one exists. When a direct Show knowledge request finds an empty knowledge base, ask “What topic would you like to start with, and what question should it cover?” Report an unreadable or missing index as a lookup failure. For an existing topic with no documents, offer a learning request using its name. If a listed record could not be read, identify its path and what the reader cannot inspect until access is restored. Keep browsing read-only.

## Boundary

Read-only topic view with provenance; does not repair or create content.
