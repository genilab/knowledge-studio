# Knowledge Studio Validation

## Pending Actions

- Confirm the folder structure, project definitions and requirements, requirement alignment, skill alignment, AGENTS.md and the public README.

## Latest Automated Validation

**2026-12-18.** All 25 tests passed in the clean template and in a specialized fixture. The template writing check covered 47 Markdown files with zero warnings. All 80 relative Markdown file links resolved in the working checkout. The eight public routes resolve to installed packages. Three internal skills own the optional project components. Verification covers a standalone checkout, mixed and skipped selections, missing elected components, catalog discovery and the target-remote commit workflow. Human review of the revised template is pending.

## Validation Status

| Element | Evidence / attention required | Automated Validation | Human Validation |
| --- | --- | --- | --- |
| Folder structure | Project layout v2 checks the declared operational asset groups, project controls and 11 flat skill packages. | PASS | PENDING |
| Project definitions and requirements | The four-field configuration header and the titles of all three project controls agree. Local layout and documentation checks cover R20 and R21. | PASS | PENDING |
| Requirement alignment | [Requirements register](requirements.md). 21 PASS, 0 FAILED, 0 PENDING, 0 N/A. | PASS | PENDING |
| Skill alignment | [Skills index](../../skills/INDEX.md). 11 PASS, 0 FAILED, 0 PENDING, 0 N/A against package criteria. Human review of the new catalog is pending. | PASS | PENDING |
| Master index (INDEX.md) | Both empty tables match the baseline inventory. The migration fixture verified topic and report links in both tables. The index uses the current project name. | PASS | PENDING |
| AGENTS.md | All eight routes match the catalog and README. A disposable clone walkthrough covered empty startup, topic creation, source registration and retrieval through the index. File hashes matched before and after reading. [Evidence](../../skills/agent-maintain/docs/validation.md) | PASS | PENDING |
| README.md | The overview states the need for structured knowledge and gives three benefits. Both getting-started paths pair a clone command and matching directory with four installed agent actions. The knowledge base walkthrough links to the document schema. The specialization walkthrough introduces the two assistant examples in the author’s preferred order and phrasing. All eight public requests match the catalog in order. The diagram, guide, license and catalog links resolve. | PASS | PENDING |
| Infographics | The previously approved [three-panel image](../diagrams/knowledge-workflow.png) is unchanged. Visual inspection confirmed the four-stage cycle, human review and legible panel headings. | PASS | PASS |
