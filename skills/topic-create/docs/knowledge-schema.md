# Knowledge schema

## Tree and ownership

`knowledge/INDEX.json` is the only hierarchy and report registry. Use the read-only show command instead of maintaining a Markdown copy. The skills catalog remains independent. A new checkout starts with version 1 and two empty arrays. Example with records:

```json
{
  "version": 1,
  "topics": [
    {"id":"water","title":"Water","scope":"Water quality","parent":null,"path":"water"},
    {"id":"rivers","title":"Rivers","scope":"Flow","parent":"water","path":"water/rivers"}
  ],
  "reports": [
    {"title":"Flow notes","topic":"rivers","path":"assets/reports/flow.md"}
  ]
}
```

Each topic has one immutable global ID. A null parent denotes a root. Every other parent names an existing ID. Derive the directory from its parent's path plus the new ID, with forward slashes relative to `knowledge/`. Reject inconsistent paths, cycles, duplicate keys, missing files and symlinks. Parent order in the array is immaterial. Siblings follow array order. Repeat nesting to any depth the filesystem supports. Each directory owns an `info.md`, its own `source/` and any child directories. Git can omit empty source directories. Recreate one when learning into that node. Report registrations use a stable topic ID and unique checkout-relative file path under `assets/reports/`. Only the report owner updates them.

Resolve `id:rivers` by exact ID. Otherwise match a whole ID or case-insensitive whole title. Show candidate IDs and paths for multiple matches and wait for a selection. Never resolve by substring. Reserve `all` and `source` as topic IDs. Use ALL for the full inventory. Show and search visit the selected node before all descendants. Learning affects just the selected node. A parent summary describes its own sources. Avoid copying summaries between nodes.

## Working topic for learning

`Work on topic {topic}` resolves the parent globally and remembers its stable ID for this chat and checkout. `Learn info about {sub-topic} [under {topic}]` uses the explicit parent for one request or the working topic if set. Pass the parent to `resolve` and `check-source` with `--under`. Match only descendants, including grandchildren, even when the target is an exact ID. With neither parent, omit the filter for global resolution. Multiple matches require a choice from the matching IDs and paths. A missing match blocks registration.

## Read-only commands

Run from the checkout with Python 3.10 or later. The standard library suffices.

```sh
python3 -B skills/project-verify/code/tree_index.py resolve --topic Water
python3 -B skills/project-verify/code/tree_index.py resolve --topic Rivers --under id:water
python3 -B skills/project-verify/code/tree_index.py status
python3 -B skills/project-verify/code/tree_index.py show --topic id:water
python3 -B skills/project-verify/code/tree_index.py search --topic id:water --query flow
python3 -B skills/project-verify/code/tree_index.py verify
```

For a proposed child, use `python3 -B skills/project-verify/code/tree_index.py plan-topic --topic id:water --id rivers --title Rivers --scope Flow`. Omit the parent selector for a root. For a proposed registration use `python3 -B skills/project-verify/code/tree_index.py check-source --topic id:rivers --id note --source https://example.org/note`. Omit the source for inline text. A null comparison path permits further preflight. A returned path requires comparison of the full registration. Treat identical material as a no-op and report conflicts. For inline text also compare content across existing records. Both commands are read-only. The owning skill performs authorized writes.

Omit the topic filter to cover every root. Status checks the index and its targets. Show returns hierarchy metadata. Follow each selected path to the overview for the full display. Search returns literal document matches, including linked transcriptions, with record paths and original references. Inspect context separately. A failure means incomplete coverage. Verify checks all overviews, document lists and summaries. It never retrieves external sources. Review source quality, optional originals and unregistered report files separately. Before changes, verify the checkout, resolve all target paths and check collisions. Stop on errors. Compare unrelated records before and after a write.

## Migration

Never auto-convert a populated checkout. For a legacy `knowledge/INDEX.md` with the two original tables, work on a private backup of the original checkout. From the current Knowledge Studio checkout, run the checker against that copy:

```sh
python3 -B skills/project-verify/code/tree_index.py preview --root /path/to/legacy-copy
```

Preview prints candidate JSON only. It maps each flat directory ID to a root, retains order and scopes, resolves report topic names uniquely and rebases report paths. It rejects coexisting JSON, ambiguous reports, unsupported rows, invalid records and unsafe paths. Stop for manual review of escaped delimiters, nonstandard YAML, extra prose or older layouts. Preserve the full original separately. Compare every row, report, original reference and file hash. Resolve discrepancies and obtain explicit approval before conversion. In a staging copy replace the Markdown index with the reviewed JSON, leave content paths unchanged, run verify and compare status, searches, citations and report links. Promote only a verified copy. Restore the backup on any failure. Reparenting is a separate change.

## Identifiers

Use stable, collision-free topic and document IDs: trim whitespace, lowercase
ASCII letters, replace runs of spaces or punctuation with `-`, and trim leading
or trailing hyphens. IDs consist of lowercase ASCII letters, digits and internal
hyphens. If the result is empty, reserved, ambiguous, would discard meaningful
non-ASCII text, or collides with an existing ID or file, ask for a safe ID or
clarification. Do not overwrite or silently merge. Do not rename an existing ID
without an explicit request.

## Topic `info.md`

```markdown
# {topic name}

- Topic ID: `{topic-id}`
- Scope: {scope}

## Summary

{A concise summary of the topic and its registered documents.}

## Documents

- [{document title}](source/{document-id}_info.md) — {one-line document summary}
```

For an empty topic, describe its confirmed scope in Summary and leave Documents
empty. For each registration, update Summary to reflect the topic and all
registered documents, using their records as evidence. Preserve other entries.
The document bullet's one-line summary must exactly match the `summary` field in
that document's front matter after string decoding. Use identical Markdown spelling on each side. Do not invent content for unread sources. If an existing document record
needed for the aggregate summary cannot be read or parsed, report the problem
and stop that registration before writing rather than replacing the topic summary
with an incomplete one.

## Document `source/{document-id}_info.md`

```markdown
---
source: "{original URL or project-relative source path}"
summary: "{one-line document summary}"
---

# {document title}

## Summary

{Concise source-backed summary.}

## Description

{Content, context and useful classification/search terms supported by the source.}
```

Use JSON double-quoted strings in YAML front matter for both fields, except for a null source, and keep `summary` to a single line. `source` identifies the original: retain a supplied
Google Drive or shared-folder URL exactly; use a portable project-relative path
for a local source within the project, resolved from the project root. Markdown
links in records resolve from the file containing the link; a transcription link
in a document record points to its sibling `{document-id}_source.md`. Use an HTTP or HTTPS reference for an external original. For an outside local file, request a durable reference or permission to copy it into the selected source directory. Preserve its supplied provenance in the description. Reserve `_info.md` and `_source.md` suffixes for records and transcriptions. For
inline text without a durable original, use `source: null` and describe its
origin honestly; decide whether transcription is needed. Do not replace an
original link with the transcription link. Preserve supplied metadata and useful
locators when available; never infer an author, date or unseen content.

## Optional `source/{document-id}_source.md`

For each document, decide whether a transcription would simplify later processing
or preserve content that may be ephemeral. If useful and content is accessible,
create the source file with a readable transcription and state its origin and any
extraction limitations. Do not call a lossy extraction verbatim or invent missing
content. Link it from the document record while retaining the original `source`
field. If no transcription is useful, do not create a placeholder; report the
decision. If content cannot be accessed, report the gap and do not claim a
content-based summary.

## Preservation and review

Register each supplied document individually. Identify existing registrations
from their original source and existing records; avoid duplicates and never
overwrite a different document. An identical existing registration is a no-op;
if the existing record differs, report the conflict and request a separate
explicit update rather than silently rewriting it. Preflight required paths,
records, permissions and content before mutation. Preserve unrelated content,
report conflicts, and update the topic index only within the explicit requested operation. Leave the entire JSON index unchanged during learning.
