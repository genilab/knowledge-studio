---
name: project-verify
description: Verify all project requirements, installed skills, public routes, selected components and available tests. Record evidence and outstanding human decisions.
---

# Verify all

Start at the project root. Read assets/core/definitions.md, requirements.md and validation.md, the master index and the skills catalog. Read AGENTS.md when selected. Check against the [project layout](docs/project-layout.md) and [writing guide](docs/writing-style.md).

1. Run the bundled layout and writing checks; the writing check also invokes the package/catalog validator. Run every installed test suite and the target’s domain-specific checks. Use the same commands as the project's CI. For a requested parent comparison, supply its checkout to the layout checker with `--baseline PATH`.
2. Trace each public action from the catalog to its installed package. Compare with the dispatcher and public README when selected. Keep internal component skills available to workflows and direct component requests. Check source provenance, project-relative links and the configured GitHub destination.
3. Reconcile master-index topic and report entries against their actual records in both directions. Inspect each requirement’s acceptance check. Compare skill definitions, implementation and evidence, including added project-specific skills. Record failed checks, gaps and skipped scope precisely.
4. Inspect each selected component at its recorded path. Mark a missing or inconsistent elected item FAILED. Record Skip as N/A. Review selected instructions with agent-maintain, the README with readme-maintain and the visual with infographics-maintain. Review is read-only for those components. Honor independent choices, including a README without a diagram.
5. Update individual findings in requirements.md and summarize them in validation.md under Pending Actions, Latest Automated Validation and Validation Status. Keep automated evidence and human review separate. Preserve earlier review decisions only where their evidence still applies. Return the result and outstanding findings. Commit version handles a requested push.

From the project root:

```sh
python3 -B skills/project-verify/code/validate_layout.py
python3 -B skills/project-verify/code/validate_writing.py
for suite in skills/*/code/tests; do
  python3 -B -m unittest discover -s "$suite" || exit 1
done
```
