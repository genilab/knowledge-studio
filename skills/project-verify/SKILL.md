---
name: project-verify
description: Verify project requirements and agreed session behaviors across actions, workflows, skills, instructions and tests. Record evidence and outstanding human decisions.
---

# Verify all

Start at the project root. Read assets/core/definitions.md, requirements.md and validation.md, the master index at `knowledge/INDEX.md` and the skills catalog. Read AGENTS.md when selected. Check against the [project layout](docs/project-layout.md) and [writing guide](docs/writing-style.md).

1. Identify the behaviors agreed in the available session before inspecting the implementation. Include explicit requests, accepted decisions and the latest correction to each. Separate proposals, examples and deferred work. Give each behavior an observable expected result and match it to an existing requirement ID where possible. Carry an agreed behavior missing from the register into the verification and record it under a new ID if needed. If earlier context is unavailable, verify the recorded decisions and identify the missing scope. If the session introduced no behaviors, record that and continue the usual checks.
2. Run the bundled layout and writing checks; the writing check also invokes the package/catalog validator. Run every installed test suite and the target’s domain-specific checks. Use the same commands as the project's CI. For a requested parent comparison, supply its checkout to the layout checker with `--baseline PATH`.
3. Trace each public action from the catalog to its installed package. Compare with the dispatcher and public README when selected. Keep internal component skills available to workflows and direct component requests. Check source provenance, project-relative links and the configured GitHub destination.
4. For each agreed behavior, trace every affected route from the public action or internal caller through the workflow, owning and consuming skills, and applicable project instructions. Compare the actual steps and outputs with the expected result. Inspect schemas, examples, templates, code and tests wherever they define or reproduce that behavior. Check what a fresh user would read and what a later maintenance run would generate. Search for superseded wording or values and distinguish active directions from intentional migration guidance, historical evidence and negative tests.
5. Exercise a representative request for each distinct behavior when feasible. Use a disposable fixture for writes. For instruction-only actions, walk the documented steps and inspect the result. A contradictory instruction or observed wrong result is FAILED even when tests pass. An unexercised outcome or an inaccessible affected route is PENDING unless a failure is already known. Record the scope of static review and identify the additional evidence needed.
6. Reconcile master-index topic and report entries against their actual records in both directions. Resolve links from the index directory. Each new topic link is `{topic-id}/info.md`. Follow each report link to its declared output. Inspect each requirement’s acceptance check. Compare skill definitions, implementation and evidence, including added project-specific skills. Record failed checks, gaps and skipped scope precisely.
7. Inspect each selected component at its recorded path. Mark a missing or inconsistent elected item FAILED. Record Skip as N/A. Review all selected components without editing them. Use infographics-maintain for the visual.
   - Apply the [AGENTS.md review checks](../agent-maintain/SKILL.md#review-checks). Walk through startup and a specific request. Check the structure, voice, records, write boundaries and commands against the target’s conventions and installed skills. Record findings by section even when automated checks pass.
   - Apply the [README checks](../readme-maintain/SKILL.md#component-choices-and-checks) to a selected README, including one without a diagram. Review the tagline and voice as well as the structure. Match each starting choice to its walkthrough. Check that each opening sentence explains the reader’s benefit and each paragraph gives a usable result. Compare the concise action list with the full public catalog. Respect explicit project conventions and record mismatches by section. Layout and writing checks alone cannot establish these findings.
8. Update individual findings in requirements.md and summarize them in validation.md under Pending Actions, Latest Automated Validation and Validation Status. Keep automated evidence and human review separate. Preserve earlier review decisions only where their evidence still applies. Present the findings to the user using the format below. Commit version handles a requested push.

## Report to the user

Include each agreed session behavior in the verification table and the project validation record. Name the expected outcome or requirement ID, the affected routes and files inspected, the observed result and any gap. A PASS requires evidence for both implementation and consistency across the applicable routes. For a mismatch, identify the conflicting location and the expected correction. Keep earlier evidence identifiable when a later session reuses it.

Start with the overall outcome and the scope examined (working tree or commit). When the user has identified essential first-use needs, say which are demonstrated and which still block first use. For a corrected requirement, compare the observed result with the latest agreed check under the same ID. Surface any failure or important gap before the passing results. Keep work the user explicitly deferred outside the acceptance totals and explain where to revisit it. In the reply itself, give a table with **Verification point**, **Result**, and **Evidence**. Use short descriptive labels such as “Project structure and configuration” or “Source traceability.” In the Evidence column, name what you inspected or ran and the result you observed. Include a row for every verification area, each selected component, and each failed or incomplete check. Group related passing requirements when they share evidence; link their detailed register.

Use PASS for a check supported by evidence, FAILED for an observed mismatch, PENDING for missing evidence, and N/A for a documented exclusion. Say what was compared or exercised and what was observed. For a failure or gap, identify its effect and the next action. When the project has an agreed specialization preview, use its requirement IDs and expected outcomes. For each material need, explain what the observed result lets the user rely on, including how a gap affects their task. Label evidence carried forward from a prior run and identify the revision covered by CI when it differs from the working tree. Close with the human decisions still open. A passing test or a status copied from a register cannot establish human acceptance. Provide the results in chat even when the validation record already contains a table.

From the project root:

```sh
python3 -B skills/project-verify/code/validate_layout.py
python3 -B skills/project-verify/code/validate_writing.py
for suite in skills/*/code/tests; do
  python3 -B -m unittest discover -s "$suite" || exit 1
done
```
