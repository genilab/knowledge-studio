---
project: Knowledge Studio
source_only_skills: []
release_profile: public
project_github: https://github.com/genilab/knowledge-studio.git
---

# Knowledge Studio project settings

Knowledge Studio is a Markdown knowledge base and GeniLab’s template for AI-enabled projects.

## Shared decisions

Keep the ID when correcting an agreement. Record a decision here when it applies across skills. Each skill owns its own requirements and validation evidence.

| ID | Agreement | How to verify |
| --- | --- | --- |
| R1 | A change owned by one skill can be specified, implemented and validated in that package. Shared settings and decisions change only when the agreement or configuration changes. | Verify a skill-local change without editing a central record. In a fresh checkout, use a shared decision to identify a conflicting workflow. |
| R2 | Store topics in `knowledge/{topic-id}/` and document records in its `source/` directory. | Follow creation, registration and retrieval from a new topic to its original source using the [knowledge schema](skills/topic-create/docs/knowledge-schema.md). |
| R3 | Read and search within the authorized scope. Preserve original records and report conflicts before writing. | Follow a collision through create and learn, then confirm browsing and searching leave the files unchanged. |
| R6 | Use `knowledge/INDEX.md` as the sole master index for topics and reports. Resolve its links from `knowledge/`. The skill catalog is `skills/INDEX.md`. | Trace create, learn, show and search from the master index. Follow a topic, report and catalog link. Check specialization and public instructions against the same paths. |
| R13 | Search returns cited findings in chat. A purpose-specific skill owns creation and maintenance of each report and its index entry. | Trace a lookup and check its files before and after reading. Follow a registered report link to the owning output. |
| R15 | Keep the original source reference and use the same one-line summary in the document record and topic list. | Follow a retrieved citation from the topic to its record and original. Compare the summaries. |
| R18 | Honor the component choices below independently in specialization, maintenance and verification. | Trace Keep, Skip and Update through their owners and check the selected paths. |
| R22 | Start with the read-only `Show status` action in base and specialized projects when no task is given. Route it, four knowledge actions and four core development actions through the public dispatcher. Component skills are available to their callers and on direct request. | Compare README actions, AGENTS.md routes, catalog entries and installed packages. Check topic, report and skill counts from the two indexes. Expect the status action’s idea question only when both indexes are valid and empty. An unavailable index yields its path and unknown counts. A specific request goes directly to its owner. |
| R23 | Verify all compares agreed behavior with implementation and instructions across affected routes, including when it runs before release. | Review the shared decisions, applicable skill requirements and latest user corrections. Exercise a representative request and report contradictory instructions as FAILED even if automated tests pass. |
| R24 | Carry corrected first-use criteria from specialization to verification under the same ID. Distinguish deferred work from specific decisions needed to verify an agreed requirement. | Compare the latest agreed outcome with the observed result and report remaining decisions. |
| R25 | Describe Knowledge Studio by its current purpose. Omit retired project names and claims that Knowledge Studio succeeded another project. | Review project instructions, action descriptions, workflows and skill packages, including examples and templates, for retired names and succession claims. |
| R26 | Keep the root `PROJECT.md` as the authoritative record of project information during maintenance and specialization, for every component choice. Keep its Shared decisions, Components and Project folders sections in that order. | Verify all reports on format and content. Check the settings, purpose, agreements, component choices and folder declarations against project evidence. Reject missing, duplicate or reordered sections. Trace a project change from the recorded settings through the affected components. Repeat with AGENTS.md kept or skipped and confirm Verify all can read the updated project information. |
| R27 | Maintain one root README in the [format](skills/readme-maintain/SKILL.md#default-readme-structure) recorded under Components: `studio`, `project-public` or `project-private`. At initialization ask which format to create unless the user already supplied it for this target, then announce and record the choice. Reuse the target’s selection during maintenance. | Trace setup, README maintenance and Verify all. Check studio setup walkthroughs, public project operations or the private reference with linked, described documents and topics plus actions. |
| R28 | At every new session, check the optional root `SESSION.md` before routing requests. Use it only as context. Save it locally only on explicit request. | Start with and without a checkpoint, with and without a specific task. Check that current instructions prevail, Boot still shows both indexes and Git ignores the saved file. |

## Components

README format: `studio`

| Component | Choice | Path |
| --- | --- | --- |
| AGENTS.md | Update | AGENTS.md |
| README.md | Update | README.md |
| Infographic | Keep | assets/diagrams/knowledge-workflow.png |

## Project folders

Follow [project layout v5](skills/project-verify/docs/project-layout.md).

- `knowledge/` Master index, topics and source records.
- `assets/diagrams/` Project diagrams and briefs.
- `assets/reports/` Reports maintained by their purpose-specific skills.

The existing infographic retains its approval.
