# Instantiate a Knowledge Studio project from GitHub

Use this instruction in the agent that has access to the intended local folder or cloud workspace:

> Instantiate a new project from genilab/knowledge-studio in this workspace. Read `skills/project-maintain/docs/instantiate-from-github.md` in the source repository and follow it in the target checkout. Ask me for the project title, purpose, target GitHub repository and README format. Configure the target, then run Show status and Verify all.

## 1. Collect the project details

Ask for the missing answers together before writing files. Reuse values the user has already supplied for this new project. A copied template title, repository or README choice belongs to the source.

| Ask the user | How the answer is used |
| --- | --- |
| What is the project title? | Set the `project` field and use the title in the project documents. |
| What is its purpose, and who will use it? | Write the purpose below the title in `PROJECT.md` and use it to tailor the project. |
| Which GitHub repository should hold the new project? | Accept an owner/repository or URL. Confirm the target exists and is accessible. Use its URL for `project_github` and its visibility for the release profile. If the user explicitly chooses local-only, record a local profile and a null destination. |
| Which README should I create? | Offer **studio** for people starting or extending a reusable studio, **project-public** for people using this collection, or **project-private** for the owner’s linked document, topic and action index. Record the explicit choice under Components. |

Establish the target folder or selected cloud environment if the launch context leaves it unclear. If the GitHub repository still needs to be created, obtain its owner, name, visibility and authorization before creating it, or let the user supply the repository when ready.

## 2. Open the target checkout

**Local folder.** For a new folder, clone the target GitHub repository. Replace the sample owner, repository and folder with the user’s values:

```sh
git clone https://github.com/OWNER/PROJECT.git my-project
cd my-project
```

If the local folder already holds the target checkout, open it directly. For an explicitly local-only project, initialize Git in a new empty folder with `git init -b main`.

**Cloud environment.** Select the target project repository in the intended environment and start a task there. Open the mounted checkout, commonly `/workspace/PROJECT`. If the environment provides an empty workspace and permits GitHub access, clone the target there using the local commands above. The setup agent needs read access to the Knowledge Studio source as well. If a workspace contains both checkouts, use the target as the working directory.

Run `git rev-parse --show-toplevel` and `git status --short --branch`. For a GitHub project, compare both `git remote get-url origin` and `git remote get-url --push origin` with the requested destination. Resolve mismatches before continuing.

## 3. Bring in the Knowledge Studio baseline

Use the requested source branch or revision. To try a workflow on an experiment branch, use that branch as the source. The example below uses the published `main` baseline.

For a new, empty target with no commits or existing files, run these commands from its root. They stage the template’s tracked files for the target’s first commit and preserve the target’s Git remote.

```sh
git fetch https://github.com/genilab/knowledge-studio.git main
git rev-parse FETCH_HEAD
git restore --source=FETCH_HEAD --staged --worktree -- .
```

Record the printed source commit for provenance. If the target already includes the Knowledge Studio baseline, reuse it. For an existing project with other files or commits, inspect the source in a separate folder and compare paths first. Agree on additions and conflicts, including an existing README, then import only the selected files. Preserve the target’s work and history on repeat runs.

## 4. Configure the instance

Read the target checkout’s `AGENTS.md` and run `Specialize project`. Announce the chosen README format. Record the title, purpose, release profile, target repository and baseline revision in the target’s `PROJECT.md`. Record the README format under Components and apply the independent component choices. Update an inherited README or create a missing one when requested. Generate it with the target’s records and actions. Preserve an existing target’s knowledge and catalog entries.

## 5. Check the result

Run `Show status` from the target root and check that it summarizes the target’s knowledge and skills indexes. Run `Verify all`. Compare the title, purpose, destination and README format against the four answers. Check the README section order for the chosen audience and show the target path, source revision and verification results. Use `Commit version` when the user requests publication to the confirmed repository and branch.
