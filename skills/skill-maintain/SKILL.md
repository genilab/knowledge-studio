---
name: skill-maintain
description: Create, revise, keep consistent, validate and verify skills against their requirements. Own package evidence and refresh skill discovery; assessment-only requests do not rewrite the implementation or authorize sharing.
---

# Maintain Skill

Use for `Create skill {name}`. Create or revise the package directly under
`skills/{name}/`; use the same lifecycle for revisions.

## Build Workflow

1. **Define.** Begin a HITL interaction with the human to define the skill's purpose, trigger,
   users, inputs, outputs, boundary, target result, and scope.
   Work through a representative request with the user. Show the expected output, how they would recognize success, and a case the skill must hand back to them. Reuse examples and decisions already supplied. Resolve disagreements about the result before implementation.
2. **Requirements.** Write only the requirements needed for the defined result.
   Use four inspectable criteria: Format, Guidelines, Structure and Operation. Verify the current instructions, required files, catalog links and available code checks. Operational approvals and artifact checks apply when the skill is used; they are separate from package alignment.
3. **Implement.** Create or revise the package. Default to an instruction-only
   skill. Add Python only after documenting its deterministic benefit,
   maintenance cost, and unit-test approach.
   Derive generated headings, instructions, filenames and CI labels from the target’s configuration or use project-neutral wording. Bundle the guides and checks required to run the skill.
   Give the frontmatter description a concrete task trigger and capability.
   Define the expected result and boundary relative to neighboring skills so
   the catalog can distinguish when to select this skill.
4. **Validate.** Run the Verification Workflow below. Assess every requirement
   against instructions, code and supporting files; this skill creates or
   updates docs/validation.md with evidence and remaining gaps.
5. **Index.** Reconcile the catalog entry with the installed package. Check the catalog
   lists a single Skills table, with the maintained package's
   scope, trigger, result and boundary. Do not add a summary or extra sections.
6. **Verify.** Review the definition, implementation, validation evidence, and
   index entry
   as one human-readable decision package. Correct unresolved findings.
   For a new or revised skill, try the agreed example when feasible. If a plausible input could produce a convincing but wrong result, exercise that boundary case too and show what the user should expect there. Return the request, expected result, observed result and evidence the user can inspect. Name anything evaluated only by instruction review or awaiting a real input.
7. **Release.** Request HITL approval before sharing a skill outside its project.

## Required Package

```text
skills/{skill-name}/
├── SKILL.md
├── code/                 # only when justified
└── docs/
    ├── definitions.md
    └── validation.md
```

## Required Formats

- `SKILL.md` follows the Agent Skills standard: YAML front matter has only a
  package-matching lowercase hyphenated `name` and a trigger-aware
  `description`; the body begins with one H1 instruction title and has a
  bounded workflow.
- `definitions.md` contains only Purpose, Operation, and Requirements.
- Requirements are simple bullets in this order: Format, Guidelines,
  Structure, then Operations.
- Every validation entry uses:

```text
- Check name [PASSED|FAILED|PENDING] -- evidence or required next action.
```

## Constraints

- Keep the skill and its evidence minimal; do not add separate activity logs.
- Use repository-relative paths and configured project identities/destinations.
  Do not embed workstation directories, personal accounts or neighboring project
  assumptions in instructions. Project-specific changes remain in the project copy.
- Do not distribute an unapproved skill.
- Treat Python code as an exception that requires a clear benefit and tests.

## Verification Workflow


1. **Inspect.** Resolve the named skill, then read its complete package: `SKILL.md`,
   `docs/definitions.md`, `docs/validation.md`, and any code or supporting
   files.
2. **Check requirements.** Assess every requirement against the file or code
   that implements it. Confirm the definition and validation records use the
   required formats.
   Assess instruction-only packages from their instructions, supporting files,
   scope and catalog evidence; do not require scenarios, target-specific
   evidence or live execution for skill alignment. Identify missing package
   details and real defects independently. A static pass does not establish
   operational behavior, target readiness or human approval.
   Assess whether the frontmatter description and index entry describe a
   concrete trigger, capability, expected result, and boundary consistent with
   the implemented workflow. Compare the catalog trigger and scope with neighboring entries to identify ambiguous routing.
3. **Check code.** When Python exists, confirm that its justification and test
   approach are documented, source compiles, and unit tests pass. Mark code
   evidence `N/A` for an instruction-only skill.
4. **Record findings.** Create or update `docs/validation.md`. Write one
   readable validation entry for each assessed requirement, using its status
   and direct evidence or the required correction. This process owns the
   validation record for every skill.
5. **Index.** Check the single catalog row and its links to the skill’s definitions and validation. Edit it when the trigger, scope or links change. Check catalog entries against installed packages in both directions. A Knowledge Studio skill that reads topics or writes report entries follows the [shared knowledge schema](../topic-create/docs/knowledge-schema.md) and resolves master-index links from `knowledge/`. Keep a skill-local revision and its evidence in the package. Update `PROJECT.md` only when the revision changes a shared decision or project setting.
   - During a build, use [agent-maintain](../agent-maintain/SKILL.md) for authorized AGENTS.md edits when a change affects startup, a public route, shared handling rules or checks. Reconcile the affected passages and dispatcher rows in the project’s voice. Trace the changed request to its owner. When a skill supplies a topic to info-learn, pass the resolved ID and applicable parent through preflight. Exercise the handoff with duplicate titles in different branches. Keep internal skills outside the dispatcher.
   - For an authorized README edit, use [readme-maintain](../readme-maintain/SKILL.md) for both the wording and the format. Explain the reader’s benefit and decisions in affected walkthroughs. Update the Overview sequence if a skill changes the cycle. Update the relevant Getting Started request if the procedure changes. Give the full request and result in Available Actions. Describe records and catalogs in plain text when updating a walkthrough. Change the opening choices only when the ways to start change. Keep internal skills out of public lists.
   - Preserve kept files and leave skipped components absent. During assessment, report inconsistencies without editing the components.
6. **Verify.** Present the complete definition, implementation evidence, and
   findings for human review. Validation does not release or share a skill.

## Verification Rules

- Validate active packages; exclude migration-only legacy packages.
- Check instructions, definitions, validation evidence and supporting files for
  hard-coded home/workstation paths, personal accounts and unrelated projects.
  Require relative paths or configured roots; distinguish intentional project
  configuration from reusable instructions. Check generated output and installer templates for copied reference-project names.
- Treat an unimplemented, unsupported, or failed requirement as `FAILED`.
- Treat missing evidence for an applicable package criterion as `PENDING`.
- Use this record format for every finding:

```text
- Check name [PASSED|FAILED|PENDING] -- evidence or required next action.
```

## Package Check Utility

Run `python3 skills/skill-maintain/code/validate_skill_catalog.py --project {root}`
to check package structure, catalog membership in both directions and package evidence links. Run the unit tests after code changes. These
checks do not prove instruction behavior or approve skill distribution.
