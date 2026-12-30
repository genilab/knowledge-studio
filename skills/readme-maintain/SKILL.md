---
name: readme-maintain
description: Create, refresh or review the project README as an index of maintained reports, requested knowledge topics and public actions.
---

# Maintain the project README

## Workflow

1. Read the target’s root `PROJECT.md`, its existing README and the user’s request. Honor the README and infographic component choices independently. Create or Update permits composition. Preserve Keep and leave Skip absent. Record an agreed change of choice in `PROJECT.md`. A review reports findings in chat.
2. Read the **Knowledge reports** and **Knowledge topics** tables in `knowledge/INDEX.md` and the public requests in `skills/INDEX.md`. Check action names against the dispatcher when present. Use the target’s own entries, even for a newly specialized project.
3. Refresh the selected sections from those sources. Record a standing request to include or remove the knowledge section in the target’s shared decisions for future updates. Preserve explicit project conventions and unrelated wording on focused edits. Return the changed sections and any gaps.

## Default README structure

Use a centered project title, a short subtitle when it adds context, the selected infographic with meaningful alt text, and any applicable verified badges. The [Field Notes example](docs/readme-example.md) shows a specialized project with a requested topic index.

```markdown
<h1 align="center">«Project name»</h1>

<p align="center">«Optional subtitle»</p>

«Selected infographic and badges, when applicable»

## Reports

- «Report title» (`«path from project root»`)

## Available Knowledge

- «Indexed topic» — «scope» (`knowledge/«topic-id»/info.md`)

## Available Actions

- `Show status` summarizes the knowledge index and skills catalog at startup.
- `«Public request»` «result».
```

- **Reports** comes first. Give each registered report one entry in index order. Use the exact title and resolve the index-relative destination from `knowledge/` before writing a path relative to the README. Include the topic when it helps distinguish reports. For a verified empty table, write “No reports are indexed yet.”
- **Available Knowledge** appears only on request, between Reports and Available Actions. List each indexed topic with its scope and overview path. For a requested, verified empty table, write “No topics are indexed yet.” Omit the whole section by default.
- **Available Actions** comes last. List public requests in catalog order with their full syntax and a one-sentence result. Identify `Show status` as the default start. Group maintenance actions under the project’s heading when applicable. Internal component skills stay in the catalog.
- Use plain references and backticked paths throughout the body. Keep images and linked badges in the header. The default body consists of the index sections above. Keep setup instructions and operating procedures in the owning skills.

## Component choices and checks

Compare the README entries in both directions with the target’s indexes. Check titles, report destinations, requested topic scopes and paths, public action syntax and outcomes. Check header media, section order and hyperlink-free body text. Check the root-relative paths against actual files. Flag missing outputs, stale entries, unrequested topic listings and inherited examples.

A missing or malformed source table makes its inventory unknown. Name the affected source in the findings, retain any existing entries until verified and avoid an empty-inventory claim. Continue checking the available sources. The master index in `knowledge/INDEX.md` remains authoritative. Refresh the README on authorized updates when a report, requested topic or public action is added, renamed or removed. For Keep or a review, report any discrepancy without editing the README.
