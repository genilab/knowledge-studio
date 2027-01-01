---
name: project-status
description: Summarize the knowledge and skills indexes on Show status or when a project opens without a specific task.
---

# Show status

Use this read-only action at startup in the base project and specialized projects. Run it directly on a status request. Route a specific task to its owning action.

1. From the checkout run `python3 -B skills/project-verify/code/tree_index.py status`. Read `knowledge/INDEX.json` for topic and report names and `skills/INDEX.md` independently for catalog rows. Count all nodes once, including non-leaves. Exclude catalog headings, separators and examples. If JSON validation fails, mark knowledge counts unknown and continue with the catalog. Never substitute a legacy index.
2. In chat, summarize the indexed topics and reports, then the available skills and what they do. Include counts for each and identify empty inventories. Count bundled and project-specific skills alike. A fresh clone with an empty knowledge index and a populated catalog receives the normal summary.
3. Name each missing, unreadable or malformed index by path. Count its affected inventory as unknown and summarize the other index if available. Ask the following question only when both indexes are valid and all three counts are zero: “Which idea, question, or paper would you like to start with?”

Leave both indexes and project records untouched.
