---
name: readme-maintain
description: Create, revise or review a project README using its purpose, operating cycle, reader choices and public actions. Use internally during specialization, public skill changes, verification or a direct README request.
---

# Maintain the project README

## Workflow

1. **Confirm scope.** Use the recorded component choice. Create or Update authorizes the selected work. Preserve Keep and leave Skip absent. Record a new choice in `PROJECT.md` when a direct edit request changes it. A review leaves the README untouched.
2. **Identify reader goals.** Read the target’s purpose, settings and shared decisions in its root `PROJECT.md`, owning skill requirements, public catalog, relevant skill instructions and existing README. Identify who will use the project, what they want to accomplish and what they can check afterward. Group related actions by reader goal. For each path, confirm the setup, what the reader supplies or decides, what the agent does and what it returns.
3. **Write or revise.** Apply the format and voice below. For a focused edit, preserve unrelated wording. When a capability changes, check the tagline, overview, affected paths and action list for outdated claims. Revise only what changed. Preserve valid local setup instructions.
4. **Review.** Use the [component checks](#component-choices-and-checks) for both edits and assessments. Return the changed sections or review findings and any unresolved decisions.

For a creation or update, finish by walking the reader’s first path using the actual instructions. Point to where they start, what result they should see and which steps were exercised or only read. For review-only work, report where a first-time reader would get stuck.

## Default README structure

Use this format and writing style for new and revised READMEs unless the user or target project specifies otherwise. The [Field Notes example](docs/readme-example.md) shows how to apply the pattern to another project. Replace the text in angle quotes with project facts. Repeat the steps, paths and actions as needed. Omit unused optional elements.

````markdown
<h1 align="center">«Project»</h1>

<p align="center">A «type of project» to «outcome it supports».</p>

«Selected infographic and any verified badges»

## Overview

«Project» provides «capability and how it works».

Our vision is «what people can achieve and how the agent helps».

**«First step» → «Next step» → «Last step»**

### Why do we need this?

There is a growing need for «capability» when working with «systems or tasks». In this context, this project delivers three benefits.

- **«Benefit».** «How the project delivers it.»

## Getting Started

You can use «project» **(1) as a «first use»** to «first outcome», or **(2) as a «second use»** to «second outcome».

### Initializing «primary use»

«Explain when this path helps and introduce setup.»

```sh
git clone «verified URL» «folder»
cd «folder»
```

Then, open `«folder»` in your AI coding agent. «Introduce the task.»

1. `Show status` — This process helps you see what is already available. When you open the project without a task, the agent summarizes indexed topics, reports and skills.
2. `«Request»` — This process helps you «do or decide something specific». «What you supply or choose.» «What the agent does and how you can use or check the result.»

### «Task heading for the second use»

«Give this path its own setup and numbered requests.»

## Available Actions

- `Show status` summarizes the knowledge index and skills catalog.
- `«Public request»` «verb and result».

### Core Maintenance

- `«Maintenance request»` «verb and result».
````

### Writing style

- Use plain text for references in README body prose. Set filenames and paths in backticks. Keep the header image, badges and runnable setup commands in their existing formats.
- Derive the centered tagline from the purpose and vision. Name what the project is and the work it makes possible in one short sentence. Use “A … to …” or “An … to …” where natural. Save implementation details for the overview.
- Start with the reader’s situation. Explain when the project is useful and what the reader wants to accomplish before describing the steps. Use “our” for the shared vision and “you” for the reader’s choices and actions.
- Let the opening sentence carry the idea. “Our vision is…” introduces the intention. “There are cases where you want to…” introduces a reason to specialize. Use these turns of phrase where they fit the project.
- When a choice needs illustration, pair two related examples in one sentence. Name each project or role and the work its skills would perform. Use examples from the target’s field.
- Connect the examples to the procedure with a short transition such as “In either case, start by…” Follow the command block with “Then, open…” and name the working folder. Keep the instructions useful across applications.
- In each numbered Getting Started walkthrough, begin the explanation after the request with “This process helps you…”, “This process lets you…” or “This process gives you…”. Name a concrete benefit in the first sentence. Use “process” in reader-facing explanations. Keep internal terms such as “workflow” in technical instructions.
- Keep each request to one short paragraph. Describe the reader’s choices and the agent’s main steps in order. End with what the reader can use, check or decide. Mention record fields only when they help the reader find or verify something. For verification, say what the checks establish and what still needs human judgment.
- When revising, preserve the author’s phrasing, order of ideas and transitions. Resolve inline editorial notes and correct spelling, grammar and Markdown. When a note asks to restore an earlier passage, compare the drafts and recover its wording before polishing it.

### Overview

Explain the project’s purpose and vision in prose. Before the benefits subsection, present the operating cycle once as a bold arrow sequence. A short caption may identify it. Reserve setup and instructions for Getting Started.

### Benefits

Close Overview with its level-three subsection `### Why do we need this?`. Explain the need in the reader’s context and give three concrete benefits. Start each bullet with a short bold phrase and explain how the project delivers that benefit. For Knowledge Studio, cover traceability, review as work progresses and retrieval by topic.

### Getting Started

Open with a single short paragraph without commands. Make the alternatives explicit. Bold each number together with its use and give each option a distinct outcome.

Use parallel wording that fits the project. Continue the numbering for additional options. For a single use, introduce it directly without numbering.

Give each setup path a descriptive, task-oriented level-three heading and follow the order of the opening choices. Introduce the reader to the work through setup and numbered requests in each walkthrough. Explain each procedure once, where the reader performs it. The next path begins after the preceding walkthrough.

- State the relevant situation when helpful. Give each path its own verified `git clone` and matching `cd` in a shell block when cloning applies. Use distinct folder names. For a local project, explain how to open the working folder. Include GitHub instructions only where applicable.
- Introduce the default `Show status` in the first walkthrough. Use the target’s catalog and cover the both-empty question and missing-path response. Specific requests go directly to their owners.
- Follow setup with a short transition, then a numbered list starting at 1. Start each item with the agent request in backticks and an em dash. Use a supported form that fits this path. For example, a walkthrough about one topic can use `Show knowledge {topic}` even when the full request also accepts `ALL`.
- For Knowledge Studio, use “Initializing a Knowledge Base” and “Instantiating a Specialized Project” in that order. Use a single `###` prefix for each heading. For the tree experiment, select the tree-knowledge-benchmark branch in both clone examples. Name the JSON index, demonstrate parent IDs, distinguish single-node learning from subtree retrieval and explain how source records support citations. Introduce specialization with the Research Assistant and Code Assistant examples. Other projects supply their own paths, examples and actions. Omit separate saving and update sections.

### Available Actions

List primary actions directly under the heading. Use the exact public request in backticks, including its required and optional parameters. Follow it with a present-tense verb and its result in one sentence. Reserve “This process…” for Getting Started. Use catalog order. Group maintenance actions under `### Core Maintenance` when present unless the project specifies another heading. List `Show status` as the default start in base and specialized projects. Knowledge Studio lists it before its five knowledge requests followed by four actions under `### Core Development`. Omit introductory text, placeholder instructions, loop numbers and internal routines.

## Component choices and checks

When working-topic learning is installed, list both public requests and demonstrate implicit learning and a one-request override.

Use the verified clone URL and project destination in setup examples. If AGENTS.md is absent, name the skills catalog or give its path in backticks. Embed the selected infographic with a project-relative link and meaningful alt text when both components are selected for composition. Omit captions about which skill owns an illustrated output unless the user requests one. A README can stand alone. Preserve a kept README and report a proposed embed change for a later update.

Check the author’s wording, inline notes and any explicit format exceptions. Report findings in chat and keep reusable README evidence in this skill’s docs/validation.md.

- Read the tagline and overview together. Confirm that the tagline names the project’s capability and intended outcome. Compare the purpose, vision, cycle labels and three benefits with the target’s purpose, shared decisions and selected visual.
- Check that the main sections are Overview, Getting Started and Available Actions, in that order. Under Overview, check the level-three heading “Why do we need this?” and its three benefits. Locate the arrow sequence between the vision and the benefits in Overview. Trace practical directions to the numbered Getting Started walkthroughs. Flag missing or misplaced sequences, repeated sequences, duplicate step explanations and empty operating headings. Flag malformed heading markers. Walk each path independently. Confirm its setup and request syntax. Read just the first sentence of each numbered explanation. Each should begin with “This process…” and tell the reader why the action matters. Then check that the same paragraph connects the reader’s role and the agent’s work to a usable result.
- Compare Available Actions with the public catalog in both directions. Check exact requests, order and outcomes. Exclude internal skills. Check the body prose for inline hyperlinks. Verify the target’s name, setup commands, paths, badges and images. Flag inherited details that belong to another project.
