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

You can use Knowledge Studio **(1) as a knowledge base** to organize sources and answer questions, or **(2) as the foundation for a specialized project** with agent skills tailored to your work.

For either path, start Codex in the checkout so it can discover `AGENTS.md`. If a Cloud task starts above the checkout or your agent lacks automatic discovery, include “Read and follow the checkout’s root `AGENTS.md` before starting” and name the checkout in your launch instructions.

Ask “Save this session” to create or refresh a local `SESSION.md`. The next session uses it to resume work. Without a checkpoint or a specific task, the agent shows status and asks what you want to do. Git ignores the checkpoint, so a fresh Cloud checkout needs a private copy to resume from it.

### Initializing a Knowledge Base

Clone Knowledge Studio into a local folder:

```sh
git clone https://github.com/genilab/knowledge-studio.git my-knowledge-base
cd my-knowledge-base
```

Then, open `my-knowledge-base` in your AI coding agent. Use these requests to build and explore your knowledge base.

1. `Show status` — This process helps you see what knowledge and actions are available when you open a project. The agent summarizes topics and reports from `knowledge/INDEX.md` and skills from `skills/INDEX.md`. A fresh clone lists the bundled skills. If both indexes are valid and empty, the agent asks which idea, question, or paper you would like to start with. If an index is missing or unreadable, it names the path and summarizes the other index when available.
2. `Create topic {name}` — This process lets you organize related sources around a question you want to explore. Describe what the topic should cover. The agent creates `knowledge/{topic-id}/info.md` in the project root and adds it to the project index so you can return to it as you gather more material.
3. `Learn info about {topic}` — This process helps you find and reuse what you’ve read. Attach a document, paste text or share a link. The agent updates the topic overview and creates a searchable Markdown record. You can scan the one-line `summary`, read the **Summary** and **Description** for details or use the `source` reference to revisit the original.
4. `Show knowledge {topic}` — This process lets you see at a glance what you’ve collected on a topic. The agent shows the topic summary and lists the documents. You can follow the source links to check each description against the original.
5. `Search knowledge {query} in {topic}` — This process helps you judge how well your sources answer a question. When you ask a question, the agent searches the topic’s records, cites the relevant evidence and flags gaps or conflicting accounts. You can follow the citations to check the answer and decide what to investigate next

### Instantiating a Specialized Project

There are cases where you want to use Knowledge Studio as the base for a specialized project. For example, you could be creating a **Research Assistant** with the skills required to compare competing explanations and design experiments, or a **Code Assistant** with specialized skills for translating requirements into software designs and test cases.

To create the project through a chat session:

- Create the target GitHub repository or a local project folder.
- Open a new agent chat in that folder or in a cloud environment with access to the target repository.
- Open `DEFAULT_INSTANTIATION.md` at the root of the Knowledge Studio repository. Copy the entire file, paste it into the chat and send it.
- Supply the project title, purpose, target repository (or “local only”) and README choice: `studio`, `project-public` or `project-private`.
- Review the generated README, the `Show status` summary and the `Verify all` results. Request a commit and push when you are ready to publish.

For manual setup, start by cloning Knowledge Studio into a local working folder.

```sh
git clone https://github.com/genilab/knowledge-studio.git my-specialized-project
cd my-specialized-project
```

Then, open `my-specialized-project` in your AI coding agent and use the following core development skills to specialize the project.

1. `Specialize project` — This process helps you tailor Knowledge Studio to the way you work. Bring one task you want to finish and an example of the result you need. Before changing files, the agent shows what it proposes to build, which skills already cover your needs and how you can check each requirement. For `AGENTS.md`, `README.md` and the infographic, you choose whether to **Create** or **Skip** each missing component and **Keep** or **Update** each existing one. You can correct the expected result or say what can wait. The agent records the agreed project purpose, settings and component choices in `PROJECT.md` and updates the check to match your correction. After the build, it tries your example and shows which first-use needs passed, where to inspect the evidence and which still need work.
2. `Create skill {name}` — This process lets you teach the agent a recurring task so you don’t have to explain it each time. You describe when to use the skill, what it needs, what you expect it to produce and how you’ll check the result. The agent builds and validates the skill, then adds it to the skills catalog for reuse.
3. `Verify all` — This process helps you build confidence that your project works as intended. The agent reads shared project decisions and each skill’s own requirements and evidence, then checks that your project implements the behaviors agreed in the session and that its actions, workflows, skills and instructions agree. It checks the format and content of `PROJECT.md` against the checkout, reviews selected components and runs the available tests. You can see what passed, what failed and what still needs your judgment.
4. `Commit version` — This process gives you a saved version of your project you can return to later. You choose which changes to include. The agent checks the GitHub repository and branch, verifies your changes, then commits and pushes them. You get a link to review the saved version.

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
