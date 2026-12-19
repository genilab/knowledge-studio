---
name: topic-create
description: Create one topic node and index entry when asked to create a knowledge topic; preserve existing topics.
---

# Create Topic

Read [the knowledge schema](docs/knowledge-schema.md). This skill owns the shared topic schema. Resolve the project root from the package's `skills/` tree. Use `knowledge/INDEX.md` and a project-owned `knowledge/` directory directly under the project root. Verify that topic writes resolve inside that directory. If the index or the former `assets/knowledge/` directory contains topics from the previous layout, report the migration need before writing.

## Workflow

1. Read the schema and resolve the supplied name, scope and normalized ID. Request missing scope or resolve ambiguous identity before writing.
2. Check the knowledge root and master index for ID/display-name collisions, invalid path segments, an existing destination and a compatible table. On any collision, report it without overwriting or merging. Confirm the index can be updated before creating the topic.
3. Create the topic directory under `knowledge/`, its `info.md` and empty `source/` subfolder using the schema. Summarize the confirmed topic scope and leave its Documents list empty; do not invent knowledge or create auxiliary files.
4. Add the new valid node to the master index's Knowledge topics table, with its scope and the relative link `{topic-id}/info.md`. Preserve existing rows, the Knowledge reports table and other content; stop on ambiguous or incompatible index structure.
5. Check that `info.md`, `source/` and the topic index link and scope agree and that the reports table and other entries are unchanged. Report failures and any partial changes without claiming success. Give the user the linked topic, its scope in their terms and the question it will help them investigate. Check the master-index link before returning it. If a collision prevents creation, show the existing topic and the choice to resolve. Point to the learning action when the user is ready to add their first source. Explain that an empty `source/` may not survive Git cloning and learning will recreate it when needed.

## Boundary

One complete empty node and an index entry; does not learn sources.
