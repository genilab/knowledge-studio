---
name: knowledge-show
description: Show topics and source-backed information without changing files.
---

# Show Knowledge

Read [the knowledge schema](../topic-create/docs/knowledge-schema.md). Resolve the owning checkout and use only `knowledge/INDEX.json`. Report a legacy index for migration review.

## Workflow

1. Run the schema’s show command. For a selection, include its root and every descendant, even when the root has documents. Use parent IDs and indentation to distinguish branches. Ask for an exact ID when titles are ambiguous. Report invalid paths and stop on unsafe links.
2. For ALL, present the hierarchy with IDs and scopes. For a subtree, follow each node’s `path` under `knowledge/` to `info.md`. Show that node’s summary, documents, descriptions and available original references separately. Flag incomplete records.
3. State when the requested topic or answer is absent. For a topic, lead with what the collection covers, link its overview and provide a source the reader can inspect when one exists. When a direct Show knowledge request finds an empty knowledge base, ask “What topic would you like to start with, and what question should it cover?” Report an unreadable or missing index as a lookup failure. Browsing uses the requested scope independently of the working topic. For an empty child, suggest learning by its stable ID under its actual parent ID. For an empty root, a conflicting working topic must be cleared before unqualified learning can target it. If a listed record could not be read, identify its path and what the reader cannot inspect until access is restored. Keep browsing read-only.

## Boundary

Read-only topic view with provenance; does not repair or create content.
