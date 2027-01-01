---
name: readme-maintain
description: Create, refresh or review the root README as a studio guide, a public guide to an instantiated project, or a private reference, using the selection in PROJECT.md.
---

# Maintain the project README

## Default README structure

Maintain one root `README.md`. Read **Components** in the target’s `PROJECT.md` before creating, updating or reviewing it. The line `README format:` records one backticked value. Use the agreed value on subsequent work. A requested change of audience can change this setting.

| Recorded value | Reader and purpose |
| --- | --- |
| `studio` | Someone evaluating, starting or extending a reusable studio. |
| `project-public` | Someone using an existing project’s collection, services and public actions. |
| `project-private` | The project owner looking up maintained documents, knowledge and available actions. |

At initialization, announce the format before composition. Use the user’s stated audience and purpose. A newly instantiated project needs its own selection even when its template records `studio`. An older `assistant` value describes the previous index format and leaves its audience unresolved. Use known target-specific intent to select the format. When it is unclear, ask once with the component choices: “Who is this README for: people starting a studio, people using this project, or you as its maintainer?” Record the outcome under Components. Repository visibility and release settings are independent. On a read-only review, report a missing or legacy choice for resolution.

### Studio

Use the [studio writing guide](docs/studio-readme.md). Keep the centered title, tagline, selected infographic and verified badges. **Overview** explains purpose, vision, benefits and the operating cycle. **Getting Started** teaches how to start the studio, initialize a knowledge base and specialize an instance where supported. **Available Actions** gives the full public requests and results. Walk the setup paths during review.

### Project public

Use the [public project example](docs/project-public-example.md). Keep public-facing presentation, including the title, subtitle and selected media. **Overview** identifies the instantiated project, its intended readers, the data it covers and what they can learn from it. **Using This Project** shows how to access this collection, browse a real topic, search for evidence and inspect or use a result. Give a representative query and its expected result using installed capabilities. For an empty collection, describe its current coverage honestly. **Available Actions** lists the target’s public requests with full syntax and short outcomes. Keep template cloning, replication and new-project specialization tutorials in the studio guide. During review, walk a reader through one supported operation on the existing project.

### Project private

Use the [private project example](docs/readme-example.md). Start with the project title and a short subtitle. Follow immediately with these three sections. Keep the infographic as an independent component, and keep badges, onboarding prose and promotional material out of this personal reference.

1. **Maintained Documents** lists each report registered in `knowledge/INDEX.json` and other documents maintained by the project’s owning skills. Link the document title directly to its file and give a short description of what is inside. Use the registered checkout-relative report path for the link. List each maintained output once.
2. **Available Knowledge** lists each indexed topic at every depth. Link its title to `knowledge/{path}/info.md` using the indexed path and describe its scope. Use the target’s knowledge index on every refresh.
3. **Available Actions** lists the target’s user-facing requests from `skills/INDEX.md` in catalog order. Give each full request and a short result. Check the dispatcher when present.

Use Markdown links for document and topic titles in the private reference. Keep prose references plain in the two public guides and use backticks for filenames. Header badges and media may link in the public guides. Include all three private sections even for an empty collection. State a verified empty inventory directly. For an unavailable source, name the affected path, identify the unknown coverage and retain previously verified entries pending reconciliation.

## Component choices and checks

Create or Update permits composition. Keep preserves the file and Skip leaves it absent. Honor each selection independently. On an authorized edit, refresh the affected content using the recorded format and the target’s sources. On review, report findings without editing the file.

Check the header, section order and actions for the selected format. Where the catalog includes working-topic learning, list both full requests in Available Actions. Describe the chat default and one-request parent override. In a studio walkthrough or a relevant public learning example, use the same sub-topic in the implicit and explicit forms. The private reference needs only the two action entries. Compare private documents and topics in both directions with their owning records, check each description and follow each title link from the README to its intended file. For a public project, check its operating examples against the target’s data and public actions. For a studio, check the walkthroughs against the target’s actual setup. Report any part of a walkthrough that could only be inspected.
