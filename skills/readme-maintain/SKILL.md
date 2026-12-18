---
name: readme-maintain
description: Internal component skill for creating, updating or reviewing the project README during a workflow or on direct request.
---

# Maintain the project README

Use the recorded component choice and the user's request. Create or Update authorizes the relevant edit. Keep preserves the file during specialization. A new direct request can change a previous choice; record the resulting choice in project definitions. Assessments inspect the document and record findings without rewriting it.

Read the project definitions, installed public actions and current README. Preserve useful project-specific wording and setup instructions. Introduce the project with its title and a one-line purpose. Use verified badges when applicable.

## Default README structure

Use this format for Knowledge Studio and every project that adopts this skill. Apply it to new READMEs and revisions unless the user or target project specifies another format. Adapt the subject, examples, source URL and actions to the target. Preserve its component choices.

### Writing style

- Start with the reader’s situation. Explain when the project is useful and what the reader wants to accomplish before describing the steps. Use “our” for the shared vision and “you” for the reader’s choices and actions.
- Let the opening sentence carry the idea. “Our vision is…” introduces the intention. “There are cases where you want to…” introduces a reason to specialize. Use these turns of phrase where they fit the project.
- Illustrate a general idea with a pair of related examples in one sentence. Name each project or role and the work its skills would perform. For example, “You could be creating a Research Assistant with skills to design experiments, or a Code Assistant with skills to turn requirements into test cases.”
- Connect the examples to the procedure with a short transition such as “In either case, start by…” Follow the command block with “Then, open…” and name the working folder. Keep the instructions useful across applications.
- Introduce a workflow by explaining what it accomplishes and naming its main steps in order. Then describe what the agent checks, what the reader supplies or decides and what the agent produces. Close with the result the reader can use or review.
- When revising, preserve the author’s phrasing, order of ideas and transitions. Resolve inline editorial notes and correct spelling, grammar and Markdown. When a note asks to restore an earlier passage, compare the drafts and recover its wording before polishing it.

### Overview

Explain the purpose, vision and operating principle in that order. Let the opening sentences introduce each idea without separate headings. Introduce the cycle with “The operating cycle follows the sequence below.” Show the steps in order with arrows. Repeat each step as a bold bullet label followed by one sentence explaining how it advances the project’s vision. When the project has an infographic, follow its sequence and explain how people review the agent’s work. Identify any illustrated outputs that require specialized skills.

Close the overview with **Why do we need this?** Use this pattern, replacing the placeholders with the target’s actual need and context.

> There is a growing need for {capability} when working with {systems or tasks}. In this context, this project delivers three benefits.

Give three concrete benefits. Start each bullet with a short bold phrase and explain how the project delivers that benefit. For Knowledge Studio, cover traceability, review as work progresses and retrieval by topic.

### Getting Started

Introduce the ways to use the project in a short paragraph without commands. Give each “How do I start…” subsection its own verified `git clone` and matching `cd` commands when cloning applies, followed by numbered operations and a concrete result. Use distinct example folders. Start each numbered step with the agent request and explain its purpose and result. For Knowledge Studio, explain the source record format and how it supports retrieval. Introduce specialization through the reader’s situation, pair the Research Assistant and Code Assistant examples, then lead into the local setup. Include GitHub guidance in the specialization steps. Omit separate saving and update sections.

### Available Actions

Begin immediately with the project’s user-facing operations. Omit introductory text and placeholder instructions. Use **Core Maintenance** for development and maintenance actions unless the project specifies its own heading. Knowledge Studio uses **Core Development**. Use the catalog’s public requests in order and explain the result of each. For Knowledge Studio, list the four knowledge requests followed by the four core actions. Use the target’s actual capabilities in other projects. Keep loop numbers and internal routines out of the list.

## Component choices and checks

Use the verified clone URL and project destination in setup examples. If AGENTS.md is absent, point readers to the skill catalog. Embed the selected infographic with a project-relative link and meaningful alt text when both components are selected for composition. A README can stand alone. Preserve a kept README and report a proposed embed change for a later update.

Check the revision against the author’s wording and inline notes. Verify links, identity, instructions, action names and image references against the target. Record the applicable findings in the project's validation record.
