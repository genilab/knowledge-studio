<h1 align="center">Knowledge Studio</h1>

<p align="center">A base project template for building AI-enabled solutions around knowledge and agent skills.</p>

![Example project that extends topic and source management with report output](assets/diagrams/knowledge-workflow.png)

*The report output in this example belongs to a purpose-specific project skill.*

<p align="center">
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent-Skills-teal">
  <img alt="Python 3.12 and 3.15" src="https://img.shields.io/badge/Python-3.12%20%7C%203.15-blue">
  <img alt="Skills: 11" src="https://img.shields.io/badge/Skills-11-blue">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-green"></a>
</p>

## Overview

Knowledge Studio starts from a premise shared by every project built from the template. An AI-enabled solution is a knowledge management system extended with agentic capabilities. Each project uses two loops.

**Loop 2 — Knowledge management actions.** Create topics, register sources, browse records and search for evidence. Each topic links to its documents, and each document retains its original source. Projects can add skills that create and maintain reports for a particular purpose.

**Loop 1 — Core development.** Define what the agent should do and how to check its work. Develop each skill through Define → Requirements → Implement → Validate → Index → Verify → Release.

Each action can be requested independently when its preconditions are met. A human remains responsible for decisions and review.

### Why do we need this?

- **Keep knowledge traceable.** Preserve sources and connect claims to their supporting material.
- **Review work as it progresses.** Use the summaries, evidence gaps, and citations to check findings.
- **Find records by topic.** Use each topic's summary and document list to locate source descriptions and available transcriptions.

## Getting started

Clone the template into a folder for your project. This example uses a research portfolio.

```sh
git clone https://github.com/genilab/knowledge-studio.git my-research-portfolio
cd my-research-portfolio
```

Open the folder with an AI coding agent and ask it to **Specialize project**. Describe the knowledge your project manages, its sources and what you want its agents to do. The agent shows whether AGENTS.md, README.md and an infographic exist and asks which to create, keep, update or skip. Each is optional. You can open the [skills catalog](skills/INDEX.md) directly in a project without agent instructions.

Try `Create topic {name}` and `Learn info about {topic}` with a source you want to keep. When the project is ready to save, ask for `Verify all` and `Commit version`. Set the target project’s GitHub destination during specialization so commits go to its own repository and branch.

## Available actions

These are requests to the agent, not shell commands. Detailed workflows are in the [skills catalog](skills/INDEX.md).

### Loop 2 — Knowledge management actions

- `Create topic {name}` creates a topic overview under `assets/knowledge/` and adds it to the master index.
- `Learn info about {topic}` registers each supplied document, retains its source reference, and updates the topic summary and document list.
- `Show knowledge [ALL or topic]` displays available topics or a topic’s source-backed information.
- `Search knowledge {query} [in {topic}]` finds supporting records and returns cited findings and gaps in chat.

### Loop 1 — Core development

- `Specialize project` adapts a new or existing project and records the components you select.
- `Create skill {name}` defines, builds, validates and registers an agent capability.
- `Verify all` checks requirements, skills, public routes, selected components and tests.
- `Commit version` saves the intended changes to the project’s GitHub branch and returns the commit link.
