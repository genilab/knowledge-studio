"""Check the project layout from an independent project root."""
import argparse
import hashlib
from pathlib import Path
import re

from inherit_writing import FILES
import tree_index

ROOT = Path(__file__).resolve().parents[3]
GUIDE = "skills/project-verify/docs/project-layout.md"
LAYOUT = "Project layout v5"
GUIDE_DIGEST = "dd2b7f3c379427fc19a313c5a804b510f2ffa81fd8f00447601705bacb927a55"
PROJECT = "PROJECT.md"
PROJECT_SECTIONS = ["## Shared decisions", "## Components", "## Project folders"]
AGENT_SECTIONS = ["## Operations", "### Operating cycle", "### Action dispatcher"]
ROOT_DOCUMENTS = {PROJECT, "SIMPLE_INSTANTIATION.md", "AGENTS.md", "README.md", "LICENSE.md", "CONTRIBUTING.md",
                  "CODE_OF_CONDUCT.md", "SECURITY.md", "CHANGELOG.md"}
IMAGE_TYPES = {".svg", ".png", ".jpg", ".jpeg", ".webp", ".pdf"}
DISPATCH = ["Cycle", "Subcycle", "Action", "Workflow", "Owning skills"]


WORKING_TOPIC_ROUTES = {
    "Work on topic {topic}": "topic-focus",
    "Learn info about {sub-topic} [under {topic}]": "info-learn",
}


def check_working_topic_routes(routes, location, errors):
    for action, owner in WORKING_TOPIC_ROUTES.items():
        if [target for trigger, target in routes if trigger == action] != [owner]:
            errors.append(f"{location}: route {action} once to {owner}")


def check_table(body, columns, location, errors, *, allow_empty=False):
    tables = []
    current = []
    for line in body.splitlines() + [""]:
        if line.strip().startswith("|"):
            current.append([cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))])
        elif current:
            if current[0] == columns:
                tables.append(current)
            current = []
    if len(tables) != 1 or len(tables[0]) < (2 if allow_empty else 3):
        errors.append(f"{location}: expected one table with columns {columns}")
        return []
    if len(tables[0][1]) != len(columns) or not all(re.fullmatch(r":?-{3,}:?", cell) for cell in tables[0][1]):
        errors.append(f"{location}: invalid table delimiter")
    rows = tables[0][2:]
    if any(len(row) != len(columns) or not all(row) for row in rows):
        errors.append(f"{location}: incomplete table row")
        return []
    return rows


def ordered_sections(body, headings):
    lines = (line.rstrip() for line in body.splitlines())
    actual = [line for line in lines if line in headings]
    return actual == headings


def check_profile(settings, errors):
    header = re.match(r"\A---\n(.*?)\n---\n", settings, re.S)
    fields = re.findall(r"^([^\s#][^:\n]*):", header[1], re.M) if header else []
    if fields != ["project", "source_only_skills", "release_profile", "project_github"]:
        errors.append(f"{PROJECT}: invalid or unordered configuration fields")
    config = dict(re.findall(r"^(\w+):[ \t]*(.*)$", header[1], re.M)) if header else {}
    profile = config.get("release_profile", "").strip().strip("'\"")
    destination = config.get("project_github", "").strip().strip("'\"")
    if profile not in {"public", "private", "local", "local-only"} or not config.get("project", "").strip():
        errors.append(f"{PROJECT}: require project identity and a recognized release profile")
    if profile in {"public", "private"} and not re.fullmatch(
            r"(?:https://github\.com/|git@github\.com:)[\w-]+/[\w.-]+/?", destination):
        errors.append(f"{PROJECT}: require the project's GitHub destination")
    if profile in {"local", "local-only"} and destination.lower() not in {"null", "~", ""}:
        errors.append(f"{PROJECT}: local-only project must have a null destination")
    return config.get("project", "").strip().strip("'\""), profile


README_SECTIONS = {
    "studio": ["Overview", "Getting Started", "Available Actions"],
    "project-public": ["Overview", "Using This Project", "Available Actions"],
    "project-private": ["Maintained Documents", "Available Knowledge", "Available Actions"],
}


def readme_format(components, errors):
    choices = re.findall(r"^README format:(.*)$", components, re.M)
    if not choices:  # Older checkouts resolve the type during configuration.
        return None
    if len(choices) == 1:
        if choices[0].strip() == "`assistant`":
            errors.append(f"{PROJECT}: resolve the legacy assistant README format from the target audience")
            return None
        for name in README_SECTIONS:
            if choices[0].strip() == f"`{name}`":
                return name
    errors.append(f"{PROJECT}: record one README format: `studio`, `project-public` or `project-private`")
    return None


def check_readme_sections(body, name, errors):
    headings = []
    fence = ""
    for line in body.splitlines():
        if fence:
            closing = line.strip()
            if closing.startswith(fence) and closing.strip(fence[0]) == "" and not line.startswith(("    ", "\t")):
                fence = ""
            continue
        opening = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening[1]
        elif line.startswith("## "):
            headings.append(line[3:].strip())
    expected = README_SECTIONS[name]
    if headings != expected:
        errors.append(f"README.md: {name} format expects " + ", ".join(expected))


def check_components(root, settings, profile, read, errors):
    section = re.search(r"^## Components[ \t]*$([\s\S]*?)(?=^## |\Z)", settings, re.M)
    if not section:
        if profile == "public":
            read("README.md")
            if not any(p.is_file() and p.suffix.lower() in IMAGE_TYPES for p in (root / "assets/diagrams").glob("*")):
                errors.append("assets/diagrams/: missing public project infographic")
        return True

    rows = check_table(section[1], ["Component", "Choice", "Path"], PROJECT, errors)
    if sorted(row[0] for row in rows) != ["AGENTS.md", "Infographic", "README.md"]:
        errors.append(f"{PROJECT}: select each component exactly once")
    format_name = readme_format(section[1], errors)
    check_agents = False
    for name, choice, location in rows:
        if choice not in {"Create", "Update", "Keep", "Skip"}:
            errors.append(f"{name}: unknown component choice {choice}")
            continue
        if name in {"AGENTS.md", "README.md"} and location != name:
            errors.append(f"{name}: use its root filename")
            continue
        if choice == "Skip":
            if name == "Infographic" and location != "-":
                errors.append(f"{PROJECT}: use a dash for the skipped infographic path")
            if name in {"AGENTS.md", "README.md"} and (root / name).exists():
                errors.append(f"{PROJECT}: {name} is marked Skip but exists")
            continue
        if name == "AGENTS.md":
            check_agents = True
        elif name == "README.md":
            body = read(location)
            if body and format_name:
                check_readme_sections(body, format_name, errors)
        elif name == "Infographic":
            image = root / location
            diagrams = root / "assets/diagrams"
            if (Path(location).is_absolute() or not image.resolve().is_relative_to(diagrams)
                    or image.suffix.lower() not in IMAGE_TYPES or not image.is_file() or not image.stat().st_size):
                errors.append(f"{location}: selected infographic missing or invalid")
    return check_agents


def check_folders(root, settings, errors):
    folders = re.search(r"^## Project folders[ \t]*\n(.*?)(?=^## |\Z)", settings, re.M | re.S)
    section = folders[1] if folders else ""
    declared = set()
    for line in section.splitlines():
        if not line.startswith("- "):
            continue
        entry = re.fullmatch(r"- `((?:assets/)?[^/`\n]+)/`[ \t]+(\S.*)", line)
        if not entry or entry[1].split("/")[-1] in {".", ".."}:
            errors.append(f"{PROJECT}: expected a project-relative folder and its purpose in {line}")
            continue
        if entry[1] in declared:
            errors.append(f"{PROJECT}: duplicate folder declaration for {entry[1]}/")
        declared.add(entry[1])
    root_folders = {name for name in declared if "/" not in name}
    asset_groups = {name.removeprefix("assets/") for name in declared if name.startswith("assets/")}
    asset_groups.add("diagrams")
    if "knowledge" not in root_folders or "knowledge" in asset_groups:
        errors.append(f"{PROJECT}: declare knowledge/ at the project root")
    knowledge = root / "knowledge"
    if knowledge.is_symlink() or (knowledge.exists() and not knowledge.is_dir()):
        errors.append("knowledge/: use a project-owned directory at the project root")
    operational_folders = (asset_groups - {"knowledge"}) | {"reports"}
    if not folders or LAYOUT.casefold() not in section.casefold():
        errors.append(f"{PROJECT}: record {LAYOUT} and the Project folders section")
    for name in sorted(root_folders & operational_folders):
        errors.append(f"{PROJECT}: declare operational folder as assets/{name}/")
    for path in sorted(root.iterdir()):
        if path.name == "SESSION.md":
            if path.is_symlink() or not path.is_file():
                errors.append("SESSION.md: use a regular local file")
            continue
        if path.name.startswith(".") or path.name == "__pycache__":
            continue
        if path.is_dir():
            if path.name in operational_folders:
                errors.append(f"{path.name}/: move operational assets to assets/{path.name}/")
            elif path.name not in {"assets", "skills"} | root_folders:
                errors.append(f"{path.name}/: undocumented project folder")
        if path.name in {"INDEX.md", "INDEX.json"}:
            errors.append(f"{path.name}: keep the master index at knowledge/INDEX.json")
        elif path.suffix.lower() == ".md" and path.name not in ROOT_DOCUMENTS:
            errors.append(f"{path.name}: undocumented root document")

    assets = root / "assets"
    if assets.is_symlink():
        errors.append("assets/: use a project-owned asset directory")
    elif assets.is_dir():
        for path in sorted(assets.iterdir()):
            if path.name.startswith("."):
                continue
            if not path.is_dir() or not path.resolve().is_relative_to(assets):
                errors.append(f"assets/{path.name}: use a directory within assets/")
            elif path.name == "knowledge":
                errors.append("assets/knowledge/: migrate topics to knowledge/ at the project root")
            elif path.name not in asset_groups:
                errors.append(f"assets/{path.name}/: declare asset group in {PROJECT}")


def check_packages(root, read, errors):
    packages = {p.parent.name for p in root.glob("skills/*/SKILL.md")}
    for name in sorted(packages):
        package = root / "skills" / name
        for rel in ["SKILL.md", "docs/definitions.md", "docs/validation.md"]:
            read(f"skills/{name}/{rel}")
        for file in package.rglob("*.md"):
            rel = file.relative_to(package)
            if rel.as_posix() != "SKILL.md" and rel.parts[0] not in {"docs", "code"}:
                errors.append(f"{file.relative_to(root)}: place supporting Markdown in the package docs/")
        for file in package.rglob("*.py"):
            rel = file.relative_to(package)
            if rel.parts[0] != "code" or (file.name.startswith("test_") and rel.parts[:2] != ("code", "tests")):
                errors.append(f"{file.relative_to(root)}: use package code/ and code/tests/")
    for skill in root.glob("skills/**/SKILL.md"):
        if skill.relative_to(root).parts[:2] == ("skills", "legacy"):
            continue
        if len(skill.relative_to(root).parts) != 3:
            errors.append(f"{skill.relative_to(root)}: active packages must be direct children of skills/")
    catalog = check_table(read("skills/INDEX.md"),
                          ["Skill", "Trigger", "Short description", "Requirement alignment"],
                          "skills/INDEX.md", errors)
    status_entries = [row[0] for row in catalog if row[1] == "Show status"]
    if status_entries != ["[project-status](project-status/SKILL.md)"]:
        errors.append("skills/INDEX.md: route Show status once to project-status")
    entries = []
    routes = []
    for row in catalog:
        entry = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", row[0])
        if not entry or entry[2] != f"{entry[1]}/SKILL.md":
            errors.append(f"skills/INDEX.md: invalid package link {row[0]}")
            continue
        entries.append(entry[1])
        routes.append((row[1], entry[1]))
        if f"]({entry[1]}/docs/validation.md)" not in row[3]:
            errors.append(f"skills/INDEX.md: missing evidence link for {entry[1]}")
    if "topic-focus" in packages:
        check_working_topic_routes(routes, "skills/INDEX.md", errors)
    if sorted(entries) != sorted(packages):
        errors.append("skills/INDEX.md: entries must match the flat package inventory exactly")

    return packages


def check_project_title(path, body, project_name, errors):
    content = re.sub(r"\A---\n.*?\n---(?:\n|$)", "", body, count=1, flags=re.S)
    title, _, remainder = content.lstrip().partition("\n")
    title = title.strip()
    if path == PROJECT:
        introduction = re.split(r"^#{1,6}[ \t]+", remainder, maxsplit=1, flags=re.M)[0]
        introduction = re.sub(r"<!--.*?(?:-->|\Z)", "", introduction, flags=re.S)
        if not introduction.strip():
            errors.append(f"{PROJECT}: include a purpose statement after the project title")
    if not project_name or not re.match(rf"^# {re.escape(project_name)}(?:$|[\s:–—])", title, re.I):
        errors.append(f"{path}: heading must identify the configured project")


def check_dispatcher(agents, packages, errors):
    if not ordered_sections(agents, AGENT_SECTIONS):
        errors.append("AGENTS.md: missing, duplicate or unordered Operations sections")
    for target in [PROJECT, "skills/INDEX.md", GUIDE]:
        if f"]({target})" not in agents:
            errors.append(f"AGENTS.md: missing link to {target}")
    dispatcher = agents.partition("### Action dispatcher\n")[2].split("\n## ", 1)[0]
    owners = {f"skills/{name}/SKILL.md" for name in packages} | {"skills/INDEX.md"}
    status_routes = []
    routes = []
    for row in check_table(dispatcher, DISPATCH, "AGENTS.md", errors):
        targets = re.findall(r"\]\(([^)]+)\)", row[-1])
        for target in targets:
            if target in owners and target.endswith("/SKILL.md"):
                routes.append((row[2], Path(target).parent.name))
        if row[2] == "Show status":
            status_routes.append(targets)
        if not targets or any(target not in owners for target in targets):
            errors.append(f"AGENTS.md: unresolved skill owner for {row[2]}")
    if "topic-focus" in packages:
        check_working_topic_routes(routes, "AGENTS.md", errors)
    if status_routes != [["skills/project-status/SKILL.md"]]:
        errors.append("AGENTS.md: route Show status once to project-status")


def check_shared_decisions(settings, errors):
    section = re.search(r"^## Shared decisions[ \t]*\n(.*?)(?=^## |\Z)", settings, re.M | re.S)
    if not section:
        errors.append(f"{PROJECT}: missing Shared decisions")
        return
    rows = check_table(section[1], ["ID", "Agreement", "How to verify"], f"{PROJECT} Shared decisions", errors, allow_empty=True)
    ids = [row[0] for row in rows]
    if len(ids) != len(set(ids)):
        errors.append(f"{PROJECT}: shared decisions require unique IDs")


def validate(root, baseline=None):
    root = root.resolve()
    errors = []

    def read(relative):
        file = root / relative
        if not file.resolve().is_relative_to(root):
            errors.append(f"{relative}: project control resolves outside the checkout")
            return ""
        if not file.is_file() or not file.stat().st_size:
            errors.append(f"{relative}: missing or empty")
            return ""
        return file.read_text(encoding="utf-8")

    try:
        tree_index.load(root).verify()
    except (ValueError, OSError) as error:
        errors.append(f"{tree_index.INDEX}: {error}")
    guide = root / GUIDE
    if not guide.resolve().is_relative_to(root) or not guide.is_file() or hashlib.sha256(guide.read_bytes()).hexdigest() != GUIDE_DIGEST:
        errors.append(f"{GUIDE}: missing or modified {LAYOUT}")
    settings = read(PROJECT)
    if not ordered_sections(settings, PROJECT_SECTIONS):
        errors.append(f"{PROJECT}: expected Shared decisions, Components and Project folders once each, in that order")
    project_name, profile = check_profile(settings, errors)
    check_agents = check_components(root, settings, profile, read, errors)
    check_folders(root, settings, errors)
    packages = check_packages(root, read, errors)
    check_project_title(PROJECT, settings, project_name, errors)
    if check_agents:
        agents = read("AGENTS.md")
        check_project_title("AGENTS.md", agents, project_name, errors)
        check_dispatcher(agents, packages, errors)
    check_shared_decisions(settings, errors)

    if baseline:
        for rel in FILES:
            source, local = baseline / rel, root / rel
            if not source.is_file() or not local.is_file() or source.read_bytes() != local.read_bytes():
                errors.append(f"{rel}: differs from supplied baseline or file missing")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=ROOT)
    parser.add_argument("--baseline", type=Path, help="optionally compare portable files with a supplied checkout")
    args = parser.parse_args()
    problems = validate(args.project.resolve(), args.baseline)
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"{LAYOUT} passed.")
