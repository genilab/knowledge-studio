# Knowledge Studio project instructions

Knowledge Studio is the base project template for GeniLab. Treat each AI-enabled solution as a knowledge management system extended with agentic capabilities. Each project owns its skills, evidence and decisions. Topics live in `assets/knowledge/` and reports in `assets/reports/`. The [master index](INDEX.md) lists reports first and topics second.

Start with the [project definitions](assets/core/definitions.md) for identity, purpose and configuration, the [requirements](assets/core/requirements.md) for acceptance criteria and the [validation record](assets/core/validation.md) for evidence and human decisions. Resolve paths from this repository. When initializing a clone, use its confirmed target name, release profile and destination, and reassess copied evidence.

## Operations

### Operating cycle

**Loop 2 — Knowledge management actions.** Use the installed skills when the request changes what the project knows or asks what its evidence supports.

1. **Create a topic** — Establish a scoped topic with `info.md` and a `source/` subfolder, and add it to the master index.
2. **Learn information** — Register each supplied document under the topic's `source/` with its original source, summary, description and an optional useful transcription; update the topic overview.
3. **Show knowledge** — Display the topic inventory or inspect one topic and its sources.
4. **Search knowledge** — Query registered records and return attributed findings and gaps in chat.

**Loop 1 — Core development.** Start here when the request changes what an agent can do. Follow the dispatcher to the applicable guide. For a skill, agree on its purpose, triggers, inputs, outputs, boundaries and acceptance checks, then follow **Define → Requirements → Implement → Validate → Index → Verify → Release**. Start with instructions in `skills/{name}/SKILL.md`. Add code when its benefit and test plan are clear. Obtain explicit approval before releasing outside the project.

Enter the cycle through the requested action. Create or change knowledge only on an explicit request. A single agent can run each workflow and return decisions to the user.

If a knowledge task exposes a missing capability, record the gap for a separate system-development request. For changes spanning the whole project, the system loop uses the project lifecycle:
**Intention → Requirements → Implementation → Validation → Documentation →
Verification → Release**. Establish the outcome and acceptance criteria,
implement and test bounded work, record and review evidence, and obtain
authorization before release. Enter either cycle through the requested action.

### Action dispatcher

Match the request to an action below and follow its owning skill. Keep workflow summaries in this table and detailed procedures in the skill package. The [skills index](skills/INDEX.md) lists the available capabilities. The [knowledge schema](skills/topic-create/docs/knowledge-schema.md) defines topic and document records.

| Cycle | Subcycle | Action | Workflow | Owning skills |
| --- | --- | --- | --- | --- |
| Loop 2 | Create a topic | Create topic {name} | Resolve schema → preflight ID, scope and index → create topic info.md and source/ → add index entry → check preservation and report. | [topic-create](skills/topic-create/SKILL.md) |
| Loop 2 | Learn information | Learn info about {topic} | For each document: preflight topic and source → create document info under source/ → decide transcription → update topic summary and list → check consistency and report. | [info-learn](skills/info-learn/SKILL.md) |
| Loop 2 | Search information | Show knowledge [ALL or topic] | Inspect topics → show source-backed information and report gaps. | [knowledge-show](skills/knowledge-show/SKILL.md) |
| Loop 2 | Search information | Search knowledge {query} [in {topic}] | Search indexed records → inspect evidence → return citations and coverage gaps. | [knowledge-search](skills/knowledge-search/SKILL.md) |
| Loop 1 | Project setup | Specialize project | Agree on target purpose and component choices, then adapt the project | [project-maintain](skills/project-maintain/SKILL.md) |
| Loop 1 | Skills | Create skill {name} | Define, implement, validate and register a capability | [skill-maintain](skills/skill-maintain/SKILL.md) |
| Loop 1 | Verification | Verify all | Verify requirements, routes, indexes, selected components and tests | [project-verify](skills/project-verify/SKILL.md) |
| Loop 1 | Version control | Commit version | Verify and commit the intended changes, push to the configured GitHub branch and return its commit link | [version-commit](skills/version-commit/SKILL.md) |

The catalog also lists three internal component skills. Invoke them for selected workflow steps or direct requests about AGENTS.md, README.md or an infographic.

## Working agreements

Apply the [writing guide](skills/project-verify/docs/writing-style.md) to project-authored prose. Preserve supplied text and quotations. Run `python3 -B skills/project-verify/code/validate_writing.py` during validation and verification.

Follow the [project layout](skills/project-verify/docs/project-layout.md). Run `python3 -B skills/project-verify/code/validate_layout.py` from the project root during validation and verification.

Put each operational asset group under `assets/`. Record its project-relative path in the project definitions and create the directory when first needed.

Implement approved work in bounded steps. Preserve source provenance, project-specific customizations and independent repository boundaries. Use configured project-relative paths and source-only capabilities only where applicable. Record human acceptance only after explicit confirmation. Obtain explicit authorization for publication to the configured destination.

Do not create directory-level README files as navigation or placeholders. Keep
knowledge navigation in the topic table of the root `INDEX.md`, the knowledge
schema in the `topic-create` skill package, and skill instructions in their
packages. The master index contains a Knowledge reports table for reports
created from knowledge, followed by a Knowledge topics table. Project control
documents are linked above, not listed as knowledge reports. Topic creation
preserves the reports table. When a project needs a report, its purpose-specific skill owns creation, revisions, citations and the report’s index entry. Route the request to that skill when installed. If it is missing, identify the capability gap. Do not create
a topic index under `assets/knowledge/`.
The component choices in project definitions govern README creation and maintenance;
create a nested README only when the user explicitly requests one.
