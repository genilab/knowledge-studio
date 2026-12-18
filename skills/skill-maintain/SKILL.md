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
5. **Index.** Update the single row in skills/INDEX.md with the public or internal trigger, scope, applicable requirements and link to package validation. Check catalog entries against installed packages in both directions. Call agent-maintain when a public route changes in selected agent instructions, and readme-maintain when selected public documentation changes. Keep skipped components absent. Update the Skill alignment summary.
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
