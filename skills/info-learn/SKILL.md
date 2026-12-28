---
name: info-learn
description: Register supplied documents in a topic with source links, summaries and optional useful transcriptions.
---

# Learn Information

Read [the knowledge schema](../topic-create/docs/knowledge-schema.md), owned by topic-create, and the [learning guidelines](docs/learning-guidelines.md). Resolve the project root from the package's `skills/` tree. Find the selected topic through `knowledge/INDEX.json` and resolve its path from the index directory using the schema. Require a project-owned `knowledge/` directory. Resolve paths before writing and keep each write inside the selected topic under that directory. If the selected topic uses the previous layout, report the migration need before writing. An explicitly supplied external original may be read in place when authorized. Preserve its reference and existing content.

## Workflow

1. Run the schema’s verify check. Resolve exactly one existing topic by ID or unique title. Leave ancestors and descendants untouched. Resolve each supplied document, original source and safe document ID. Do not create a topic or retrieve additional material without authorization.
2. Before writing, read the topic overview, its document entries and their information records; confirm a compatible index, valid paths and write access. Create a missing `source/` only for a valid existing topic when registration proceeds. Run the schema’s `check-source` for each candidate. Compare any returned record before writing. Check existing source references and filenames for duplicates and collisions. An identical registration is a no-op; never overwrite a different record or silently merge, and report ambiguity. If an existing record needed for the aggregate summary is unreadable or malformed, stop that registration before writing and report it.
3. For each accessible document, prepare `source/{document-id}_info.md` with valid YAML front matter containing the original `source` and a one-line `summary`, followed by source-backed Summary and Description. Retain a supplied Drive or shared-folder link exactly. Preserve a source’s stated status when it affects its meaning, such as draft or approved. If accounts disagree, attribute each account in the topic summary. Do not invent status or content.
4. Decide for each document whether a transcription would simplify processing or preserve ephemeral content. If useful and accessible, create `source/{document-id}_source.md` and link it from the information record; retain the original source link. Otherwise omit the file and report the decision. Store any authorized local copy of the original under the same `source/` folder without overwriting existing files.
5. Update topic `info.md`: add a document bullet linking to `source/{document-id}_info.md` from the topic overview whose decoded one-line summary exactly matches its front matter; refresh the topic Summary from all registered document records. Preserve other document entries and the complete JSON index. If a source is inaccessible, report the gap rather than fabricate coverage.
6. Run verify again. Check each completed registration: parse front matter, compare original source and one-line summaries, resolve the topic and optional transcription links, confirm the aggregate summary covers all readable registered records, and check preservation of unrelated content. Report any incomplete writes or failed checks honestly; do not claim success. Repeat independently for every supplied document and show what was learned and link each new record to its original. For multiple documents, distinguish registered, already present, and blocked sources. Give the reason for each transcription or gap and its effect on the topic summary. Point to a passage the reader can compare with the summary when available. Do not create `ideas.md` or `references.md`.

## Boundary

Document registration and source-backed descriptions; does not create topics, browse independently, generate reports or alter original sources.
