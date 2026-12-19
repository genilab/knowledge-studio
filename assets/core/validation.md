# Knowledge Studio Validation

## Pending Actions

- Confirm the folder structure, project definitions and requirements, requirement alignment, skill alignment and AGENTS.md. Review the revised specialization walkthrough with a project owner.

## Latest Automated Validation

**Verify all rerun on the working tree based on `05066ca`.** All 28 unit tests passed. The layout v4, catalog and writing checks passed across 48 Markdown files with zero writing warnings. All eight public actions matched the README and dispatcher, and all eleven installed skills matched the catalog. Specialize project and Commit version both call Verify all. The configured GitHub destination matched the origin push destination. The linked infographic retained its approved content. Earlier evidence below covers specialization, release and human review. Remote CI and restoration in a new cloud task were outside this local run.

| Session behavior | Result | Evidence |
| --- | --- | --- |
| Keep topics and source records under `knowledge/` (R2). | PASS | In a disposable checkout, followed Create topic and Learn info to create a Library overview and register a timetable under its source directory. Show and Search resolved the original’s 09:00 opening time. File hashes matched before and after lookup. |
| Use `knowledge/INDEX.md` as the sole master index (R6). | PASS | The two actual tables were empty and matched the checkout. In the populated fixture, the index resolved the topic, report and separate skills catalog relative to its own directory. The original-source field resolved from the project root. Documentation, maintenance guidance and the six affected action workflows agreed. |
| Verify session decisions across actions, workflows, skills and instructions (R23). | PASS | Compared the registered expectations with the dispatcher, README, catalog, owners and callers. In the disposable checkout only, redirected Show knowledge to the obsolete root index. Following that instruction failed R6, even though layout, writing, catalog and all unit tests still passed there. The verifier calls for PENDING when evidence is unavailable. |

**Knowledge workflow consistency.** All eight public actions matched the dispatcher and README, and all eleven catalog entries resolved to their skills. In a temporary checkout, the empty inventory passed layout validation. A topic, source registration and report exercised links from the master index to the overview and report, from the overview to the document record, and from the record to its project-relative original. The lookup preserved file hashes. A malformed master index failed validation. Layout, writing and catalog checks passed and all 28 unit tests passed.

**Master index relocation.** Layout, writing and catalog checks passed, along with all 27 unit tests. README and AGENTS links resolved to `knowledge/INDEX.md`, and its catalog link resolved to `skills/INDEX.md`. In a temporary populated index, the topic link resolved inside `knowledge/` and the report link reached `assets/reports/`. Layout tests detected a duplicate or misplaced root index.

**Root knowledge directory.** Layout, writing and catalog checks passed, along with all 26 unit tests. A temporary fixture followed the master-index link to `knowledge/library-hours/info.md`, then to its source record and original. The layout regression accepted a top-level knowledge directory and rejected the former asset path and a symlink to it.

**2026-12-18 16:35 EST, local working tree based on `2ea241b`.** Layout, catalog and writing checks passed across 48 Markdown files with zero writing warnings. All 25 unit tests passed. The eight public requests matched the README and dispatcher in order, and all 11 catalog package links resolved. The operation review below records the new source and boundary walkthrough. GitHub main was still at `2ea241b`.

**Previous run, 16:32 EST.** Layout and catalog checks passed on Python 3.15.2. The writing check covered 48 Markdown files with zero warnings. All 25 unit tests passed. The link review found 93 local references, including seven heading anchors, across repository Markdown and the workspace instructions. Both workspace format links resolve locally. The new AGENTS.md format section and the referenced Field Notes README example are present in the working tree; the example is untracked. GitHub CI passed for the committed revision. This run also matched the eight public actions in order and by owner, reconciled both empty master-index tables with their asset directories, and traced two conflicting opening times (09:00 and 10:00) to their originals in a disposable fixture. File hashes matched after the lookup.

**Component review.** The README tagline and overview describe traceable Markdown knowledge. Both Getting Started choices lead to independent walkthroughs, and all eight benefit-first explanations lead to usable results. Available Actions matches the catalog and dispatcher in order, syntax and ownership. AGENTS.md routes empty startup to the topic question, missing-index handling to a finding, and specific requests to their owning skills. A disposable populated fixture resolved index → topic → document → original source with identical file hashes before and after reading. The README retains the approved diagram and its descriptive alt text without a separate caption. Earlier walkthroughs cover layout migration, specialization, a target-remote push, and the reusable document formats. The verification reply presents the results by check (R23). Existing human decisions are retained.

**Operation review (R24).** Reviewed all eight public actions and three internal component skills. In a disposable meeting-day topic, followed the master index through document records to their original passages. The latest draft proposed Thursday. The signed minutes approved Tuesday. The corrected requirement used the same ID before and after the change. With only the draft available, the approved day was unknown. File hashes matched before and after both reads. The specialization example places explicitly deferred weekly delivery outside first-use acceptance. An earlier walkthrough kept an essential bulletin pending because it lacked an owner. These exercises cover the cited examples. A project owner still needs to assess usability.

## Validation Status

| Element | Evidence / attention required | Automated Validation | Human Validation |
| --- | --- | --- | --- |
| Folder structure | Project layout v4 checks the root knowledge directory, declared asset groups, project controls and 11 flat skill packages. | PASS | PENDING |
| Project definitions and requirements | The four-field configuration header and the titles of all three project controls agree. Local layout and documentation checks cover R20 and R21. | PASS | PENDING |
| Requirement alignment | [Requirements register](requirements.md). 23 PASS, 0 FAILED, 0 PENDING, 0 N/A. | PASS | PENDING |
| Skill alignment | [Skills index](../../skills/INDEX.md). 11 PASS, 0 FAILED, 0 PENDING, 0 N/A against package criteria. Human review of the new catalog is pending. | PASS | PENDING |
| Master index (knowledge/INDEX.md) | Both empty tables match the baseline inventory. The migration fixture verified topic and report links in both tables. The index uses the current project name. | PASS | PENDING |
| AGENTS.md | All eight routes match the catalog and README. A disposable clone walkthrough covered empty startup, topic creation, source registration and retrieval through the index. File hashes matched before and after reading. A separate project walkthrough checked the reusable structure, writing style and a renamed action. [Evidence](../../skills/agent-maintain/docs/validation.md) | PASS | PENDING |
| README.md | The author accepted the README format and voice. Human review of the revised specialization paragraph is pending. Both choices match their walkthroughs. All eight explanations open with a reader benefit. The action list matches the catalog in order. The diagram, schema, license and catalog links resolve. [Evidence](../../skills/readme-maintain/docs/validation.md) | PASS | PENDING |
| Infographics | The previously approved [three-panel image](../diagrams/knowledge-workflow.png) is unchanged. Visual inspection confirmed the four-stage cycle, human review and legible panel headings. | PASS | PASS |
