---
project: Knowledge Studio
source_only_skills: []
release_profile: public
project_github: https://github.com/genilab/knowledge-studio.git
---

# Knowledge Studio Definitions

## Definitions

**Intention:** Provide GeniLab’s base project template. Every AI-enabled solution is a knowledge management system extended with agentic capabilities. A project defines the knowledge it maintains, the actions its agents can take and the decisions that require human review.

Knowledge Studio succeeds TeamK as the starting point for new projects. Each project owns its status, decisions, blockers and approvals and can run independently. Keep channel adapters and specialized research or software workflows in the projects that use them.

**Purposes:**

- Organize knowledge in scoped topics with an overview and a list of registered
  documents and their short summaries.
- Register each document with its original source reference, summary,
  description and an optional useful transcription.
- Help people and agents retrieve attributed findings from registered sources.
- Provide reusable actions and skills with clear human-review boundaries.
- Let a target project start from a portable clone of the project baseline.

## Knowledge model

The knowledge base lives under `knowledge/{topic}/`. The [knowledge schema](../../skills/topic-create/docs/knowledge-schema.md)
defines one topic `info.md` and a `source/` subfolder containing one
`{document}_info.md` per registered document, with an optional
`{document}_source.md` transcription. The master
`knowledge/INDEX.md` lists reports created from knowledge and knowledge
topics in separate tables; project control documents are not knowledge reports.
The knowledge graph is represented by links from findings to document records and from those records to original sources. Cite a passage or locator when available and identify disagreement and uncertainty. Connecting related topics is
not a supported feature.

## Operating cycle overview

This project is a reusable baseline: a target project can start by cloning its
repository and running `Specialize project` in the clone. Instructions and
skills resolve paths from the clone's root, independent of machine, parent
folder or hosting environment. Initialization adapts target identity and
configuration while preserving source provenance and existing work. A clone's
inherited remote identifies the source until a target destination is confirmed;
it does not authorize publication there.

The public README uses the user-approved [three-panel knowledge-work infographic](../diagrams/knowledge-workflow.png)
as the visual standard. Its connectors and agents are a conceptual illustration,
not proof of topic-linking functionality, a graph database implementation or a
required multi-agent runtime.

The knowledge loop has four public actions. Create a topic establishes its scope. Learn information registers each document with its original source and an optional transcription. Show knowledge displays the inventory or a topic’s records. Search knowledge returns attributed findings and gaps in chat. A project that needs a report supplies a skill for that report’s purpose. The skill owns creation, ongoing maintenance and the report’s entry in the project index.

The project-development lifecycle is **intention → requirements →
implementation → validation → documentation → verification → release**.
Intention and requirements establish the outcome and acceptance criteria;
implementation delivers bounded work; validation checks it; documentation
keeps evidence current; verification reviews the project as a whole; and
release delivers only to an authorized destination. For a skill, the system loop follows **Define → Requirements → Implement → Validate → Index → Verify → Release**. Routine knowledge work uses the installed skills. When evidence reveals a capability gap, record it for review before starting a separate system change. Human review and source provenance apply throughout.

The included skill-package validator supports Python 3.12 and 3.15; the knowledge
workflows are instruction-based. The project is distributed under the MIT
license in [LICENSE](../../LICENSE).

## Components

| Component | Choice | Path |
| --- | --- | --- |
| AGENTS.md | Update | AGENTS.md |
| README.md | Update | README.md |
| Infographic | Keep | assets/diagrams/knowledge-workflow.png |

## Specialization boundary

The public core actions are Specialize project, Create skill, Verify all and Commit version. Specialization starts from a task the user wants to finish. The user sees the proposed behavior and acceptance checks before edits, chooses each optional component independently, and receives the observed result for each agreed requirement. Its internal skill also handles later direct maintenance requests. Verify all checks recorded requirements and traces the behaviors agreed during the session across their implementations and the instructions that use them. Commit version saves to the confirmed target repository and branch.

Specialize each clone from its own definitions, installed skills and configured release profile. Give the project controls the confirmed target name and assess each requirement against that checkout. Record the target’s validation results and human decisions before release.

## Project folders

The project root holds the knowledge directory. The `assets/` directory holds project controls, diagrams and reports. A clone uses its own project identity and the bundled [project layout v4](../../skills/project-verify/docs/project-layout.md). Create additional asset groups under `assets/` when a workflow needs them.

- `assets/core/` Project definitions, requirements and validation evidence.
- `assets/diagrams/` Project diagrams and briefs.
- `knowledge/` Master index, topic overviews and their registered source records.
- `assets/reports/` Cited reports created and maintained by purpose-specific skills and listed in the master index.
