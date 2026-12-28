# topic-create Definitions

## Purpose

Create one topic node and index entry when asked to create a knowledge topic; preserve existing topics.

## Operation

One complete empty node and an entry in the JSON topics array; does not learn sources. This package owns the shared knowledge schema used by topic creation, learning and display. Resolve roots through the owning project configuration.
Use the shared tree checker for deterministic validation.

## Requirements

- **Format:** Use name/description frontmatter, one H1 and a bounded workflow; keep definitions to Purpose, Operation and Requirements.
- **Guidelines:** Resolve configured roots, preserve source/host content and require a decision for ambiguous changes.
- **Structure:** Keep SKILL.md, docs/definitions.md and docs/validation.md; maintain one selection entry.
- **Operation:** Reject collisions, path escapes and missing scope before writes.
- **Operation:** R10. Create the topic `info.md` and empty `source/` subfolder, add the topic to the master index and check consistency while preserving knowledge-report entries and other content. R17 limits a new topic to the overview and source folder.
- **Operation:** R2 and R6. Allow nested topics with globally unique IDs and repeated titles under distinct parents. Validate parent and path before creation.
