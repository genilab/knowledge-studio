# Project layout v5

Resolve paths from the project's own root. A fresh clone
must contain its instructions, acceptance criteria and validation procedures.

| Location | Required contents and ownership |
| --- | --- |
| `AGENTS.md` | When selected, project purpose, links to PROJECT.md and the skills catalog, operating cycle and action dispatcher. Each action routes to a cataloged skill or to the catalog for task-dependent selection. |
| `knowledge/INDEX.json` | Sole hierarchy and report registry. Resolve topic directory paths from `knowledge/` and report paths from the checkout. Initialize version 1 with empty `topics` and `reports` arrays. |
| `knowledge/{path}/` | Each node has `info.md`, optional child directories named by ID and its own `source/` for documents. |
| `assets/` | Groups of files the project maintains or generates during operations. Give each group its own directory. |
| `PROJECT.md` | Project identity, release settings, component choices, declared folders and shared decisions. Each decision has a stable ID, agreement and observable check. |
| `skills/INDEX.md` | One entry per active package with links to its instructions and validation evidence. |
| `skills/{name}/` | Each active package owns its SKILL.md, docs/definitions.md and docs/validation.md. Put supporting Markdown guides in docs/, executable checks in code/ and their tests in code/tests/. |
| `assets/diagrams/` | Project diagrams, their sources and supporting briefs. The component choices in PROJECT.md govern the README and infographic independently for every release profile. |

## PROJECT.md format

Start with the configuration header in this order: `project`, `source_only_skills`, `release_profile`, `project_github`. Follow it with the project title and a short purpose statement. During maintenance and specialization, keep each of these level-two sections once, in order:

1. **Shared decisions** uses the columns ID, Agreement and How to verify. Keep the ID when correcting an agreement.
2. **Components** records each component, choice and path in the table described below.
3. **Project folders** identifies the layout version and lists declared paths with their purposes.

## Extensions

Keep skill requirements and evidence in the owning skill’s docs/definitions.md and docs/validation.md. Verify all reports each run in chat.
Declare `knowledge/` under **Project folders** and include its master index when initializing a project.
Keep operational assets under `assets/{group}/`, including reports under `assets/reports/`. List each additional asset group under **Project folders** in
PROJECT.md. Use one bullet per group, beginning with its project-relative path
in backticks and a trailing slash. Create the directory on first use. An empty
group needs no placeholder.

An optional root `SESSION.md` holds local session context. Keep it untracked and outside project prose checks. Use a regular file and exclude links.

The root holds AGENTS.md, an applicable README.md and repository-wide
license, contributor, conduct, security or change records. The optional root
`SIMPLE_INSTANTIATION.md` contains a reusable project setup prompt for chat. Declare any additional
root directories needed for implementation or tooling in **Project folders**
using the same path format. Each skill keeps its supporting documents under
`skills/{name}/docs/`. Runtime metadata and hidden tool configuration need no
entries. Place navigation in the master index, the catalog or the records named
in PROJECT.md. Keep a single authoritative copy of each project control.

## Initializing and checking a project

Initialize the clone using its bundled guides, skills, tests and CI configuration. Retain the project-status package and its public `Show status` trigger in the catalog. A selected AGENTS.md routes startup to that package. With AGENTS.md skipped, the catalog provides the same opening action.
Use the configured project name in the titles of AGENTS.md and PROJECT.md. Use the package name in each skill’s definitions and validation records. Adapt the cycle and routes
to the installed skills. Record the layout version and asset groups in
PROJECT.md and check them against the requirements. Preserve local
customizations, data and history. Source references in knowledge records retain
their original attribution.

When upgrading a previous checkout, preserve its configuration and component choices in PROJECT.md. Move skill-specific rules and evidence to their owners. Carry shared decisions forward under their original IDs, including unresolved exceptions and human decisions that still apply. Verify against the previous records before removing them.

For legacy Markdown indexes, follow the [migration preview](../../topic-create/docs/knowledge-schema.md#migration). Require separate approval before converting records. Keep the Markdown skills catalog independent.

For an authorized layout migration, map topics from the previous layout to
`knowledge/` and asset groups to their declared destinations under `assets/`. Check for path conflicts and inventory index
entries, citations and other local references before moving files. Stop on a
conflict and preserve both copies. Keep IDs, contents and provenance. Recalculate
affected links from their containing files and update project-relative source
paths only for originals that moved. Verify the destination inventory and links
before treating the move as complete.

Run `python3 -B skills/project-verify/code/validate_layout.py` and the writing
and catalog checks. For an explicitly requested comparison with another checkout, the layout
checker accepts an optional `--baseline PATH`. Run the
project's domain checks and inspect the master index against its records.
During maintenance, correct failures and rerun the checks. During verification, report findings in chat and link to the relevant package evidence or shared decision. A successful
automated run supplies evidence for human review.

## Component choices

During first configuration, record the announced project type under Components as a separate line, for example:

README format: `studio`

Use `studio` for a reusable studio, `project-public` for a guide to operating an instantiated project, or `project-private` for its owner’s linked reference. Reuse the target’s saved choice. At initialization, resolve a missing choice or the legacy `assistant` value from the intended audience. Ask when unclear. The release profile governs publication independently.

Record component choices in PROJECT.md using the table below. Set each choice independently to Create or Skip for a missing component, or Keep or Update for an existing component. Preserve the selected path on repeat runs. The infographic path names the actual rendered file under assets/diagrams/. A skipped infographic uses a dash for its path. If a selected component is missing, verification fails until it is supplied or the user changes the choice. Skip is N/A. The catalog is always required and provides discovery when the user skips AGENTS.md.

| Component | Choice | Path |
| --- | --- | --- |
| AGENTS.md | Keep | AGENTS.md |
| README.md | Keep | README.md |
| Infographic | Skip | - |

For an older project missing Components, Verify all reports the format failure. During maintenance or specialization, confirm any missing choices and insert the table between Shared decisions and Project folders.
