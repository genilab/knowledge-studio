---
name: topic-create
description: Create one topic node and index entry when asked to create a knowledge topic; preserve existing topics.
---

# Create Topic

Read [the knowledge schema](docs/knowledge-schema.md). This skill owns the shared topic schema. Resolve the project root from the package's `skills/` tree. Use `knowledge/INDEX.json` and a project-owned `knowledge/` directory directly under the project root. Verify that topic writes resolve inside that directory. If the index or the former `assets/knowledge/` directory contains topics from the previous layout, report the migration need before writing.

## Workflow

1. Confirm title, scope, stable ID and optional parent. Follow the schema’s exact selector rules. Clarify a repeated title or uncertain parent. Omit the parent only for an intended root. The working topic scopes learning only. Creating a topic leaves that selection intact.
2. Run the schema’s verify check and `plan-topic`. Use only the validated row. Reject duplicate IDs, an occupied or linked destination, reserved names and missing parents. Require explicit distinct IDs for intentional repeated titles. Confirm write access and recheck the index for concurrent edits.
3. Create one directory named by ID directly under the selected parent directory or under `knowledge/` for a root. Write `info.md` with the confirmed scope as its initial summary and an empty Documents section. Create an empty `source/` directory.
4. Append one object to `topics` with the parent ID or null and canonical directory path. Preserve all existing nodes and reports. Use an atomic file replacement and stop on conflicts.
5. Run verify again. Compare the existing nodes and reports with the previous snapshot. Report partial changes on failure. Return the overview link, stable ID, parent and scope. For a child, offer to learn the first source under its actual parent using both stable IDs. For a root, resolve any conflicting working topic before handing off to learning. Git may omit an empty source directory.

## Boundary

One complete empty node and an index entry; does not learn sources.
