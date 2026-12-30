---
name: readme-maintain
description: Create, refresh or review a studio’s public guide or an assistant’s working index using the format selected in PROJECT.md.
---

# Maintain the project README

## Default README structure

Maintain one root `README.md` per project. Read the format under **Components** in the target’s `PROJECT.md`. A studio introduces a platform to readers who will use or extend it. An assistant helps someone work with a particular collection of documents and knowledge. Either project type can be public, private or local.

During first configuration, use the user’s description and intended audience to identify the type. For a new specialization, reassess any format inherited from the source project. For an existing project, reuse its agreed format. If the type is unclear, resolve it in the component-choice question. Before composing, tell the user “I’ll apply the studio README” or “I’ll apply the assistant README” and explain what readers will see. Record the selected format in `PROJECT.md`. A format choice still respects Keep or Skip. Review-only work reports an unresolved choice in chat.

### Studio

Use the [studio template and writing guide](docs/studio-readme.md). Preserve the centered title, tagline, selected infographic and verified badges. Overview presents the purpose, vision, operating cycle and benefits. Getting Started teaches the actual setup paths and numbered requests. Available Actions gives the full public requests and their results. Check the cycle placement, walkthroughs, header media and public catalog during review.

### Assistant

Use the [Field Notes example](docs/readme-example.md). Keep the header short and retain selected media. Use these three level-two sections in order, even for an empty collection.

1. **Maintained Documents** lists the documents the assistant produces or updates. Include registered reports from the Knowledge reports table and other deliverables identified by the target’s owning skills and project records. Give each title and a backticked path relative to the README. Resolve master-index links from `knowledge/` first. Count each output once. Source material belongs with its knowledge topic.
2. **Available Knowledge** lists every topic from the Knowledge topics table in `knowledge/INDEX.md`, with its scope and root-relative overview path. Include this section on first creation and every refresh.
3. **Available Actions** lists public requests from `skills/INDEX.md` in catalog order, including full syntax and a short result. Identify the default start and its applicable conditions. Check the dispatcher when present.

For verified empty inventories, say “No maintained documents yet” or “No topics are indexed yet” in the corresponding section. For a missing or unreadable source, identify the path, mark coverage unknown and preserve previously verified entries until reconciled.

## Component choices and checks

Create or Update permits composition. Keep preserves the existing file. Skip leaves it absent. Respect the independent infographic choice and explicit target conventions. Use plain references and backticked paths in body text. Header media and badges may contain links.

For an assistant, compare the lists in both directions with the target’s sources and check that each path resolves. For a studio, follow the reader’s starting paths and check each action against its installed owner. On authorized updates refresh the affected sections in the recorded format. On review, report discrepancies by section without rewriting files.
