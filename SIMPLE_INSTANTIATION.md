# Set up my Knowledge Studio project

Set up a new Knowledge Studio-based project in my local folder or target cloud environment. Use the `main` branch of `https://github.com/genilab/knowledge-studio` as the template. Follow these steps in order.

(1) **Collect my project details.** Before changing files, ask me the following questions together. Reuse any answers I have already given.

- What title should appear in the project and its README?
- What is the project’s purpose, who will use it, and what is one task they should be able to complete?
- Which GitHub repository should hold the project? Accept an owner/repository name or URL, or “local only” if I want to start in a folder without a remote.
- Which README should you create? Offer `studio` for people starting or extending a reusable studio, `project-public` for people browsing and searching this project’s collection, or `project-private` for my personal index of linked documents, topics and available actions.

(2) **Identify the workspace.** For local setup, confirm the target folder. For cloud setup, identify the selected environment and the path where the project will live. If several checkouts are available, resolve which one belongs to this project.

(3) **Verify the destination.** For a GitHub project, resolve the target URL and check access. If the repository needs to be created, ask whether I want you to create it and with what visibility. Treat repository visibility and README format as separate choices. For local-only setup, proceed in the selected folder.

(4) **Prepare the target.** Reuse an existing target checkout or clone the target repository into the selected workspace. For a new local-only project, initialize Git in its folder. Inspect existing files, the current branch and uncommitted changes. For a GitHub target, confirm that the origin fetch and push URLs point to my repository.

(5) **Bring in Knowledge Studio.** Record the template’s source commit. Import its tracked files into an empty target. For an existing project, compare files first, preserve its content and history, and ask about conflicts before overwriting local work. Reuse an installed baseline when appropriate.

(6) **Specialize the project.** Read the target checkout’s `AGENTS.md` and follow the existing `Specialize project` workflow. Use my answers to show what the first usable version will do and how I can check it.

(7) **Record the configuration.** In the target’s `PROJECT.md`, record my title, purpose, release settings and GitHub destination, or a local profile and null destination for local-only setup. Record the template source and commit separately. Under Components, record my README format and the agreed choices for `AGENTS.md`, `README.md` and the infographic.

(8) **Prepare the files.** Create or update the selected README using this project’s own information. Apply the agreed component choices. Check that `knowledge/INDEX.json` lists the project’s reports and topic hierarchy and that `skills/INDEX.md` lists its installed skills. Preserve existing records and describe empty inventories accurately.

(9) **Demonstrate the result.** Run `Show status` from the target root and summarize the available reports, topics and skills. Walk through my example task using the project’s actual data. If the collection is empty, identify the first input needed.

(10) **Verify and report.** Run `Verify all`. Report the workspace path, target repository and branch when applicable, template commit, selected README format, changed files and verification results. Identify any decision still needed from me. Leave the changes ready for review unless I have also requested a commit and push.
