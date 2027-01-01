# info-learn Validation

- Current schema [PASSED] -- The user-defined document information and optional transcription formats are recorded in the shared schema.
- Format [PASSED] -- Package frontmatter, heading and definitions criteria pass structural checks.
- Guidelines [PASSED] -- Instructions place new records inside the selected topic under the project root’s `knowledge/` directory, preserve original source references and report uncertainty.
- Structure [PASSED] -- Required files, shared schema link and catalog entry exist.
- Source and summary operation [PASSED] -- Front matter retains the original source and one-line summary; topic entries must match.
- Transcription operation [PASSED] -- The workflow decides utility for each document and creates a transcription only when useful and accessible.
- Topic summary operation [PASSED] -- Instructions preflight existing records, update and check summaries and links, and preserve unrelated content; this is a static assessment.
- Tree storage [PASSED] -- The synthetic lifecycle wrote Markdown at a parent and two leaves. A repeated registration returned the existing record. The fixture compared it, skipped identical material and rejected conflicts. The JSON snapshot remained unchanged during learning.
- Scoped learning (R30) [PASSED] -- Disposable source registrations in two branches with the same sub-topic title followed the working topic, an explicit override and the working topic again. The JSON index was unchanged. Missing and out-of-branch selectors failed preflight.
