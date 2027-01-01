---
name: agent-maintain
description: Create, update or review a project's AGENTS.md for first use, request routing and safe handling of project records. Use internally during specialization, skill changes, verification or a direct AGENTS.md request.
---

# Maintain project instructions

## Workflow

1. **Confirm scope.** Use the target’s component choice. Create or Update authorizes the selected work. Keep preserves the file byte for byte. Skip leaves it absent and the skills catalog provides discovery. Record a changed choice in `PROJECT.md` on a direct creation or update request. Review leaves the project instructions and choice untouched.
2. **Trace the work.** Read the existing instructions, including narrower rules in the affected directories. Check the target’s purpose, component choices and shared decisions in its root `PROJECT.md`, applicable skill requirements and evidence, master index, catalog and relevant `SKILL.md` files. Identify the first useful request, what a new checkout contains, what the agent may change and how it can check the result.
3. **Write or revise.** Apply the default below unless the user or target specifies another format. Rebuild inherited instructions from the target’s own facts during specialization. For a focused edit, change only affected passages. Check Start here, cycle text, dispatcher rows and handling rules for references to renamed or retired requests. Preserve unique local rules and wording. Locate the owner of a rule before removing it and flag unclear ownership.
4. **Check the result.** Use the [review checks](#review-checks) for edits and assessments. Show one request a person can try, the route the agent should take, and the output or stopping condition they can check. Return changed sections or findings with locations and any unresolved decisions.

## Default AGENTS.md structure

Use this pattern for the root file. Replace the text in angle quotes with project facts. Repeat the cycle paragraphs and dispatcher rows as needed. Keep the target’s request syntax. The default uses braces for required inputs and brackets for optional ones. Use the bundled guide paragraphs below where those checks are installed.

````markdown
# «Project name» project instructions

«What this project does.» Resolve paths from this checkout. «What works on first use and any required setup.»

## Start here

«Apply any mandatory session startup checks before routing the first request. Describe the target’s checkpoint and authorization rules when applicable.»

Match the user's intent to the [action dispatcher](#action-dispatcher) and read the linked `SKILL.md` before acting. Accept natural language as well as the listed requests.

- **Default start.** Use `Show status` when a session starts without a specific task, or when the user asks for status, says “Boot” or asks to open the project or knowledge base. Count every topic at every depth and each report once. Summarize the [knowledge index](knowledge/INDEX.json) and the [skills catalog](skills/INDEX.md). Only when both indexes are valid and have no entries, ask “Which idea, question, or paper would you like to start with?” If either index is missing, unreadable or malformed, name its path, mark affected counts unknown and summarize the available inventory.
- **A specific request.** Go straight to the requested action. «Use supplied inputs, ask for missing details and check prerequisites before a handoff.»

## Operations

### Operating cycle

**«Primary cycle label».** «Describe the work in order, link its records and identify who owns the result.»

**«Maintenance cycle label».** «Say when to change the project.» Read the [project settings and shared decisions](PROJECT.md) before maintenance or specialization. Record agreed project changes there and consult the owning skill for its requirements and evidence. «State the applicable development steps and approvals.»

### Action dispatcher

| Cycle | Subcycle | Action | Workflow | Owning skills |
| --- | --- | --- | --- | --- |
| «Cycle» | Start | Show status | Summarize both indexes and report any missing index. | [project-status](skills/project-status/SKILL.md) |
| «Cycle» | «Stage» | «User request» | «Verb, object and outcome or handoff.» | [«skill-name»](skills/«skill-name»/SKILL.md) |

## «Domain» handling

- **Read-only requests.** «Follow the actual record paths and say what to return.»
- **Evidence.** «Identify the authoritative source, how to cite it and how to report uncertainty.»
- **Requested writes.** «State authorization, preservation and conflict rules.»
- **Before returning.** «Name the checks, affected paths and unresolved issues to report.»

## Project changes and checks

- «Protect local work and explain project boundaries.»
- «Explain component choices.» Use the [skills catalog](skills/INDEX.md) for internal work and direct component requests. «Link installed component owners.»
- «Separate automated checks, human approval and permission to publish.»

Apply the [writing guide](skills/project-verify/docs/writing-style.md) to project-authored prose. Preserve supplied text and quotations. Run `python3 -B skills/project-verify/code/validate_writing.py` during validation and verification.

Follow the [project layout](skills/project-verify/docs/project-layout.md). Run `python3 -B skills/project-verify/code/validate_layout.py` from the project root during validation and verification.

«Say where to run the tests and how to report failures or skipped checks.»

```sh
«Commands used by this project's test suites»
```
````

### Writing style

- Write for an agent about to act. Open with a short factual paragraph. Use the configured name, the work it supports and the first-use conditions. Use the project’s chosen README for reader guidance and its public action list.
- Start each instruction with a concrete verb. Name the record, decision or result. Use short sentences and bold lead-ins with the period inside the bold text. Quote user requests and questions. Put literal actions, paths and commands in backticks. Link the record where the agent needs it.
- Give a concrete response for each distinct condition. For example, “Read the equipment register. Ask ‘Which item would you like to register first?’ when the register is empty. Report a missing register as a problem.” Use that distinction only when the target requires the register.
- Link shared decisions and configuration from PROJECT.md. Keep procedures, local requirements and reusable evidence with their owning skills. Preserve narrower directory rules in their own scope.

### Adapt the pattern

- **Start here.** For Knowledge Studio, preserve R2, R6, R29 and R30. Route working-topic selection and scoped learning through their catalog entries. In a new chat, treat any working topic mentioned in a checkpoint as history until the user selects it again. Resolve the JSON hierarchy by stable ID, register sources at one node and retrieve across the selected subtree. Apply R28 in `PROJECT.md` before dispatch. Preserve the separate session prompt after status when both a checkpoint and a task are absent. Avoid duplicate questions. Keep `Show status` as the default opening action for the base project and specialized projects. Use the target checkout’s indexes. Honor supplied details on a specific request. Describe the prerequisite for a combined request when one action depends on another.
- **Operating cycle.** Put routine work first. Use the target’s operating-cycle labels. In a two-loop clone, show Loop 2 before Loop 1. Retain **Define → Requirements → Implement → Validate → Index → Verify → Release** for projects using that skill lifecycle. State what to agree on before building and when code needs a test plan.
- **Action dispatcher.** Give each public request one row in cycle order. Match its trigger and owner to the catalog. Link the catalog for task-dependent selection. Explain conditional capabilities and missing owners. Keep component skills available for internal work and direct requests outside the table.
- **Handling and checks.** Use `## Knowledge handling` for a knowledge base. Adapt the heading and bold labels to the target’s work. Explain how to handle supplied material, preserve originals, detect duplicates and report partial results where applicable. Use relative links from the file’s directory. Include only installed guides and runnable checks.

## Review checks

1. Compare the opening, section order, voice and handling rules with the target’s conventions. Flag copied identities, unsupported promises, unresolved template text or lost local rules. Preserve valid request parameters.
2. Walk through first use, a populated checkout and a specific request without changing records. Check the expected response to inaccessible required data. Trace one request to its owner, the records it reads or changes and the result the user receives.
3. Compare public requests and owners in both directions against the catalog and installed skills. Check for duplicate rows, missing routes and internal skills exposed as public actions. Check any selected README against the same actions.
4. Resolve links, including the dispatcher anchor. Check commands against the target’s installed tools and CI. Use available layout and writing checks. Report skipped checks and discrepancies with the affected section and proposed correction.
