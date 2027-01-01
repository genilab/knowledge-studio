<h1 align="center">Knowledge Studio</h1>

<p align="center">A graph-based knowledge base to support evidence-based AI systems.</p>

![Example project that extends topic and source management with report output](assets/diagrams/knowledge-workflow.png)

<p align="center">
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent-Skills-teal">
  <img alt="Python 3.12 and 3.15" src="https://img.shields.io/badge/Python-3.12%20%7C%203.15-blue">
  <img alt="Skills: 12" src="https://img.shields.io/badge/Skills-12-blue">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-green"></a>
</p>

## Overview

Knowledge Studio provides a framework for maintaining a graph-based knowledge base in Markdown. The graph links topics to document records and each record to its original source. People and AI agents can follow those links to check the evidence behind a finding.

Our vision is to make knowledge management the starting point for building AI-centric information systems. People define what the system needs to know, which sources to trust and when a decision calls for human judgment. Agent skills use that knowledge to perform specific tasks and flag cases that need review.

The operating cycle follows the sequence below.

**Create a topic → Learn from sources → Search the knowledge base → Apply the findings**


### Why do we need this?

There is a growing need for a well-structured core of knowledge when working with AI-centric information systems. In this context, this project delivers three benefits.

- **Keep knowledge traceable.** Link each finding to the document and, when available, the passage that supports it. Anyone reviewing an agent’s answer can check the original evidence.
- **Review work as it progresses.** Check summaries against their sources and flag gaps or conflicting accounts before an agent uses a finding in the next step.
- **Find records by topic.** Use the topic overview and document list to locate relevant sources, descriptions and available transcriptions. Different skills can reuse those records across tasks.


## Getting Started

Choose one method below. See **Available Actions** for the full list of requests.

### (Method 1) Create a knowledge base

Clone Knowledge Studio to start collecting sources locally.

```sh
git clone https://github.com/genilab/knowledge-studio.git my-knowledge-base
cd my-knowledge-base
```

Open the folder in your coding agent and use these setup requests:

- `Show status` lists the topics, reports and skills already available.
- `Create topic {name}` creates the first topic in your knowledge base.
- `Learn info about {topic}` adds a source you provide to that topic.

### (Method 2) Create a specialized project from GitHub

From the directory where you want the project folder, use the signed-in GitHub CLI to fork and clone Knowledge Studio. Add `--org YOUR-ORG` to create the fork in an organization.

```sh
gh repo fork genilab/knowledge-studio --clone
cd knowledge-studio
```

Open the cloned folder in your coding agent:

- `Specialize project` configures your fork. Supply the project title, purpose and fork URL.
- `Verify all` checks the configured project and reports anything that needs attention.

### (Method 3) Create a specialized project in chat

Open a ChatGPT or Claude agent session with access to your target folder or cloud workspace. Run this GitHub CLI command in a terminal, then copy the prompt it prints and paste it into the chat.

```sh
gh api -H 'Accept: application/vnd.github.raw+json' \
  'repos/genilab/knowledge-studio/contents/DEFAULT_INSTANTIATION.md?ref=experiment/readme-formats'
```

The agent asks for:

- **Title** — the name to use in the project and README.
- **Purpose** — who will use the project and one task it should support.
- **Destination** — the target GitHub repository, or “local only.”
- **README format** — `studio`, `project-public` or `project-private`.

Review the generated README and verification results in the chat.

## Available Actions

- `Show status` opens a session with a summary of the knowledge index and skills catalog.
- `Create topic {name}` creates a topic overview under `knowledge/` and adds it to `knowledge/INDEX.md`.
- `Learn info about {topic}` registers each supplied document, retains its source reference, and updates the topic summary and document list.
- `Show knowledge [ALL or topic]` displays available topics or a topic’s source-backed information.
- `Search knowledge {query} [in {topic}]` finds supporting records and returns cited findings and gaps in chat.

### Core Development

- `Specialize project` adapts a new or existing project and records its agreed settings and component choices in `PROJECT.md`.
- `Create skill {name}` defines, builds, validates and registers an agent capability.
- `Verify all` checks recorded requirements, traces agreed session behaviors through implementation and instructions, reviews selected components and runs the available tests.
- `Commit version` saves the intended changes to the project’s GitHub branch and returns the commit link.
