# info-learn Definitions

## Purpose

Register each supplied document in an existing topic with source links, summaries and an optional transcription.

## Operation

Create document information records, decide transcription utility, and update the topic summary and document list. Preserve original references; do not create topics or retrieve unrelated material. Resolve roots and schema through the owning project configuration.
Use the shared tree checker for deterministic validation.

## Requirements

- **Format:** Use name/description frontmatter, one H1 and a bounded workflow; keep definitions to Purpose, Operation and Requirements.
- **Guidelines:** Resolve configured roots, preserve source/host content and require a decision for ambiguous changes.
- **Structure:** Keep SKILL.md, docs/definitions.md and docs/validation.md; maintain one selection entry.
- **Operation:** R14. Write each document record as `source/{document-id}_info.md` with Summary and Description sections. Store the original source reference and one-line summary in each document record's front matter; keep the topic list synchronized.
- **Operation:** R16. Decide whether a transcription is useful for each document and create it only when appropriate.
- **Operation:** R11. Update the topic summary from registered documents, verify links and summary consistency, preserve existing records and do not invent unread content.
- **Operation:** R2. Register only in the selected node. Verify original references and reject conflicting registrations without changing siblings or descendants.
- **Operation:** R30. An explicit parent takes precedence over the working topic for one request. Resolve only within that branch when scoped and globally otherwise. A failed lookup blocks registration.
