<h1 align="center">Knowledge Studio</h1>

<p align="center">A base project template for building AI-enabled solutions around knowledge and agent skills.</p>

![Example project that extends topic and source management with report output](assets/diagrams/knowledge-workflow.png)

*The report output in this example belongs to a purpose-specific project skill.*

<p align="center">
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent-Skills-teal">
  <img alt="Python 3.12 and 3.15" src="https://img.shields.io/badge/Python-3.12%20%7C%203.15-blue">
  <img alt="Skills: 13" src="https://img.shields.io/badge/Skills-13-blue">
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

Open the folder with an AI coding agent that can read [AGENTS.md](AGENTS.md) and edit local files. Ask it to `Initialize project`. Describe what the project needs to know, which sources it can use and what its agents should do. Together you’ll decide how to organize your areas of interest. You can revise the agent’s proposed topics before choosing where to begin.

When you’re ready, ask the agent to `Create topic {name}`. Then attach a document, paste text, or share a source link and ask it to `Learn info about {topic}`. Review the summary together and check that it points back to the original source.

### Saving your copy

Saving a copy on GitHub is optional and gives you a backup of your committed work. Create an empty repository on GitHub, or use the GitHub CLI command below. Choose `--private` to limit access or `--public` to share your research. Replace `YOUR-ACCOUNT` with your GitHub username.

```sh
gh repo create YOUR-ACCOUNT/my-research-portfolio --private
```

From your portfolio folder, connect your repository once. The `portfolio` remote is your destination for saving work. The original `origin` remote remains available for skill updates.

```sh
git remote add portfolio https://github.com/YOUR-ACCOUNT/my-research-portfolio.git
git remote -v
```

To save changes, list the files and stage the ones you want to share. Replace `PATH-TO-FILE` with a file from the status output and repeat the add command for each file.

```sh
git status --short
git add -- "PATH-TO-FILE"
git diff --cached
```

After reviewing the staged changes, commit and push. If your work is already committed, just run the push command.

```sh
git commit -m "Save research portfolio"
git push -u portfolio HEAD
```

### Keeping it up to date

Ask the agent to `Refresh project skills` to review updates from Knowledge Studio and choose which to apply. Your topics, documents, and reports stay in place.

## Available actions

These are requests to the agent, not shell commands. Detailed workflows are in the [skills catalog](skills/INDEX.md).

### Loop 2 — Knowledge management actions

- `Create topic {name}` creates a topic overview under `assets/knowledge/` and adds it to the master index.
- `Learn info about {topic}` registers each supplied document, retains its source reference, and updates the topic summary and document list.
- `Show knowledge [ALL or topic]` displays available topics or a topic’s source-backed information.
- `Search knowledge {query} [in {topic}]` finds supporting records and returns cited findings and gaps in chat.

### Loop 1 — Core development

- `Create skill {name}` defines a capability and its acceptance checks.
