<h1 align="center">Knowledge Studio</h1>

<p align="center">A graph-based knowledge base to support evidence-based AI systems.</p>

![Example project that extends topic and source management with report output](assets/diagrams/knowledge-workflow.png)

<p align="center">
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent-Skills-teal">
  <img alt="Python 3.12 and 3.15" src="https://img.shields.io/badge/Python-3.12%20%7C%203.15-blue">
  <img alt="Skills: 12" src="https://img.shields.io/badge/Skills-12-blue">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-green"></a>
</p>

## Reports

No reports are indexed yet.

## Available Actions

Open the checkout in your agent so it reads the root `AGENTS.md`. If you start elsewhere, name the checkout and ask your agent to read that file. Ask “Save this session” to save progress in the local, Git-ignored `SESSION.md`. A fresh checkout needs a private copy to resume that session.

- `Show status` summarizes the knowledge index and skills catalog. It runs by default when you open the project without a task or a usable checkpoint.
- `Create topic {name}` creates a topic overview under `knowledge/` and adds it to `knowledge/INDEX.md`.
- `Learn info about {topic}` registers each supplied document, retains its source reference, and updates the topic summary and document list.
- `Show knowledge [ALL or topic]` displays available topics or a topic’s source-backed information.
- `Search knowledge {query} [in {topic}]` finds supporting records and returns cited findings and gaps in chat.

### Core Development

- `Specialize project` adapts a new or existing project and records its agreed settings and component choices in `PROJECT.md`.
- `Create skill {name}` defines, builds, validates and registers an agent capability.
- `Verify all` checks recorded requirements, traces agreed session behaviors through implementation and instructions, reviews selected components and runs the available tests.
- `Commit version` saves the intended changes to the project’s GitHub branch and returns the commit link.
