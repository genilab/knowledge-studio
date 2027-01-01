from itertools import permutations
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_layout import PROJECT, GUIDE, ROOT, validate


class LayoutTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)
        shutil.copyfile(ROOT / PROJECT, self.project / PROJECT)
        (self.project / "knowledge").mkdir()
        (self.project / "knowledge/INDEX.json").write_text('{"version":1,"topics":[],"reports":[]}')
        shutil.copytree(ROOT / "skills", self.project / "skills", dirs_exist_ok=True)
        # Exercise the same selected components even when the host project skipped them.
        settings = self.project / PROJECT
        body = settings.read_text()
        components = """## Components

| Component | Choice | Path |
| --- | --- | --- |
| AGENTS.md | Keep | AGENTS.md |
| README.md | Keep | README.md |
| Infographic | Keep | assets/diagrams/test.svg |

"""
        settings.write_text(re.sub(r"^## Components\n.*?(?=^## |\Z)", components, body, flags=re.M | re.S))
        name = re.search(r"^project: (.+)$", body, re.M)[1].strip("'\"")
        owner = "skills/project-maintain/SKILL.md"
        links = " ".join(f"[guide]({path})" for path in [PROJECT, GUIDE, "skills/INDEX.md"])
        learning_routes = ""
        if (self.project / "skills/topic-focus/SKILL.md").is_file():
            learning_routes = (
                "| Loop 2 | Organize | Work on topic {topic} | Select | [skill](skills/topic-focus/SKILL.md) |\n"
                "| Loop 2 | Learn | Learn info about {sub-topic} [under {topic}] | Learn | [skill](skills/info-learn/SKILL.md) |\n"
            )
        (self.project / "AGENTS.md").write_text(
            f"# {name} instructions\n\n{links}\n## Operations\n### Operating cycle\n### Action dispatcher\n"
            "| Cycle | Subcycle | Action | Workflow | Owning skills |\n| --- | --- | --- | --- | --- |\n"
            "| Loop 2 | Start | Show status | Summarize both indexes | [skill](skills/project-status/SKILL.md) |\n"
            f"{learning_routes}"
            f"| Loop 1 | Setup | Specialize project | Configure | [skill]({owner}) |\n"
        )
        (self.project / "README.md").write_text(f"# {name}\n")
        image = self.project / "assets/diagrams/test.svg"
        image.parent.mkdir(parents=True, exist_ok=True)
        image.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')

    def test_readme_format_selects_the_target_sections(self):
        settings = self.project / PROJECT
        original = settings.read_text()
        readme = self.project / "README.md"
        formats = {
            "studio": ["Overview", "Getting Started", "Available Actions"],
            "project-public": ["Overview", "Using This Project", "Available Actions"],
            "project-private": ["Maintained Documents", "Available Knowledge", "Available Actions"],
        }
        for name, sections in formats.items():
            settings.write_text(original.replace("## Components", f"## Components\n\nREADME format: `{name}`"))
            for actual in formats.values():
                with self.subTest(selected=name, headings=actual):
                    readme.write_text("".join(f"## {title}\n" for title in actual))
                    errors = validate(self.project)
                    if actual == sections:
                        self.assertEqual(errors, [])
                    else:
                        self.assertTrue(any(f"{name} format expects" in e for e in errors))
        readme.write_text("## Maintained Documents\n```markdown\n## Available Knowledge\n```\n## Available Actions\n")
        self.assertTrue(any("project-private format expects" in e for e in validate(self.project)))
        settings.write_text(original.replace("## Components", "## Components\nREADME format: `assistant`"))
        self.assertTrue(any("resolve the legacy assistant" in e for e in validate(self.project)))
        for marker in ["README format: `other`", "README format: `project-private`\nREADME format: `studio`"]:
            settings.write_text(original.replace("## Components", f"## Components\n{marker}"))
            self.assertTrue(any("record one README format" in e for e in validate(self.project)))

    def test_public_status_route(self):
        for file in ["AGENTS.md", "skills/INDEX.md"]:
            path = self.project / file
            body = path.read_text()
            row = next(line for line in body.splitlines() if "| Show status |" in line)
            for change in ["", row + "\n" + row, row.replace("project-status/SKILL.md", "knowledge-show/SKILL.md")]:
                with self.subTest(file=file, change=change):
                    path.write_text(body.replace(row, change))
                    self.assertIn(f"{file}: route Show status once to project-status", validate(self.project))
            path.write_text(body)

    def test_working_topic_routes_in_catalog_and_selected_dispatcher(self):
        if not (self.project / "skills/topic-focus/SKILL.md").is_file():
            self.skipTest("target does not use working topics")
        for name in ["AGENTS.md", "skills/INDEX.md"]:
            path = self.project / name
            original = path.read_text()
            for action, owner in [("Work on topic {topic}", "topic-focus"),
                                  ("Learn info about {sub-topic} [under {topic}]", "info-learn")]:
                row = next(line for line in original.splitlines() if f"| {action} |" in line)
                for replacement in [row.replace(action, "Obsolete request"), row.replace(owner, "topic-create")]:
                    with self.subTest(name=name, replacement=replacement):
                        path.write_text(original.replace(row, replacement))
                        self.assertIn(f"{name}: route {action} once to {owner}", validate(self.project))
            path.write_text(original)

    def test_optional_session_checkpoint(self):
        self.assertEqual(validate(self.project), [])
        checkpoint = self.project / "SESSION.md"
        checkpoint.write_text("Review the index.")
        self.assertEqual(validate(self.project), [])
        other = checkpoint.rename(self.project / "OTHER.md")
        self.assertIn("OTHER.md: undocumented root document", validate(self.project))
        checkpoint.symlink_to(other)
        self.assertIn("SESSION.md: use a regular local file", validate(self.project))

    def test_required_project_section_order(self):
        settings = self.project / PROJECT
        body = settings.read_text()
        headings = ["Shared decisions", "Components", "Project folders"]
        sections = [re.search(rf"^## {heading}\n.*?(?=^## |\Z)", body, re.M | re.S)[0] for heading in headings]
        prefix = body.split("## Shared decisions\n", 1)[0]
        error = f"{PROJECT}: expected Shared decisions, Components and Project folders once each, in that order"
        self.assertEqual(validate(self.project), [])
        for order in permutations(range(3)):
            if order != (0, 1, 2):
                with self.subTest(order=order):
                    settings.write_text(prefix + "\n".join(sections[i] for i in order))
                    self.assertIn(error, validate(self.project))
        for heading, section in zip(headings, sections):
            for copies in (0, 2):
                with self.subTest(heading=heading, copies=copies):
                    settings.write_text(body.replace(section, section * copies))
                    self.assertIn(error, validate(self.project))

    def test_component_choices_are_independent(self):
        settings = self.project / PROJECT
        body = settings.read_text()
        for name, path in [("AGENTS.md", "AGENTS.md"), ("README.md", "README.md"),
                           ("Infographic", "assets/diagrams/test.svg")]:
            (self.project / path).unlink()
            self.assertTrue(any(path in error for error in validate(self.project)))
            body = body.replace(f"| {name} | Keep |", f"| {name} | Skip |")
            if name == "Infographic":
                body = body.replace(f"| Infographic | Skip | {path} |", "| Infographic | Skip | - |")
            settings.write_text(body)
            self.assertEqual(validate(self.project), [])

    def test_project_purpose_must_follow_title(self):
        path = self.project / PROJECT
        body = re.sub(r"(^# [^\n]+\n).*?(?=^## )", r"\1\n<!-- purpose goes here -->\n\n",
                      path.read_text(), count=1, flags=re.M | re.S)
        path.write_text(body)
        self.assertIn(f"{PROJECT}: include a purpose statement after the project title", validate(self.project))

    def test_project_folder_entries_and_version(self):
        path = self.project / PROJECT
        body = path.read_text()
        for line, error in [("- `assets/future/`", "folder and its purpose"),
                            ("- `../` Outside", "project-relative folder"),
                            ("- `knowledge/` Second entry", "duplicate folder declaration")]:
            with self.subTest(line=line):
                path.write_text(body.replace("## Project folders\n", f"## Project folders\n\n{line}\n"))
                self.assertTrue(any(error in message for message in validate(self.project)))
        before, after = body.split("## Project folders", 1)
        path.write_text(before + "Project layout v5\n\n## Project folders" + re.sub(
            "project layout v5", "layout guide", after, flags=re.I))
        self.assertIn(f"{PROJECT}: record Project layout v5 and the Project folders section", validate(self.project))

    def test_skip_requires_consistent_component_records(self):
        path = self.project / PROJECT
        path.write_text(path.read_text().replace("| Keep |", "| Skip |"))
        errors = validate(self.project)
        for name in ["AGENTS.md", "README.md"]:
            self.assertIn(f"{PROJECT}: {name} is marked Skip but exists", errors)
        self.assertIn(f"{PROJECT}: use a dash for the skipped infographic path", errors)

    def test_github_release_needs_a_repository(self):
        path = self.project / PROJECT
        body = re.sub(r"^release_profile:.*$", "release_profile: public", path.read_text(), flags=re.M)
        for destination in ["https://github.com/", "git@github.com:owner"]:
            with self.subTest(destination=destination):
                path.write_text(re.sub(r"^project_github:.*$", f"project_github: {destination}", body, flags=re.M))
                self.assertIn(f"{PROJECT}: require the project's GitHub destination", validate(self.project))

    def test_missing_or_ambiguous_choice(self):
        path = self.project / PROJECT
        body = path.read_text()
        for replacement in ["", "| README.md | Maybe | README.md |",
                            "| AGENTS.md | Skip | AGENTS.md |"]:
            with self.subTest(replacement=replacement):
                path.write_text(body.replace("| README.md | Keep | README.md |", replacement))
                self.assertTrue(validate(self.project))

    def test_master_index_location(self):
        index = self.project / "knowledge/INDEX.json"
        old = self.project / "INDEX.md"
        shutil.copyfile(index, old)
        self.assertIn("INDEX.md: keep the master index at knowledge/INDEX.json", validate(self.project))
        old.unlink()
        index.unlink()
        self.assertIn("knowledge/INDEX.json: missing: knowledge/INDEX.json", validate(self.project))

    def test_shared_decisions_require_an_agreement_and_unique_id(self):
        settings = self.project / PROJECT
        body = settings.read_text()
        section = "## Shared decisions\n\n| ID | Agreement | How to verify |\n| --- | --- | --- |\n"
        row = "| D1 | Use the project index | Follow the link |\n"
        for rows, error in [(row + row, "unique IDs"), ("| D1 | | Follow the link |\n", "incomplete table row")]:
            settings.write_text(re.sub(r"^## Shared decisions\n.*?(?=^## |\Z)", section + rows + "\n", body, flags=re.M | re.S))
            self.assertTrue(any(error in message for message in validate(self.project)))

    def test_project_controls_and_extensions(self):
        self.assertEqual(validate(self.project), [])
        (self.project / "manuals").mkdir()
        (self.project / PROJECT).rename(self.project / "requirements.md")
        errors = "\n".join(validate(self.project))
        self.assertIn("undocumented project folder", errors)
        self.assertIn("undocumented root document", errors)
        self.assertIn("missing or empty", errors)

    def test_knowledge_uses_the_declared_project_root_folder(self):
        settings = self.project / PROJECT
        body = settings.read_text()
        if "- `knowledge/`" not in body:
            body = body.replace("## Project folders\n", "## Project folders\n\n- `knowledge/` Topic records.\n")
            settings.write_text(body)
        knowledge = self.project / "knowledge"
        (knowledge / "field-notes/source").mkdir(parents=True)
        self.assertEqual(validate(self.project), [])

        knowledge.rename(self.project / "assets/knowledge")
        settings.write_text(body.replace("- `knowledge/`", "- `assets/knowledge/`"))
        errors = validate(self.project)
        self.assertIn("assets/knowledge/: migrate topics to knowledge/ at the project root", errors)
        self.assertIn(f"{PROJECT}: declare knowledge/ at the project root", errors)

        knowledge.symlink_to(self.project / "assets/knowledge", target_is_directory=True)
        self.assertIn("knowledge/: use a project-owned directory at the project root", validate(self.project))

    def test_operational_groups_belong_under_assets(self):
        reports = self.project / "reports"
        reports.mkdir()
        report = reports / "evidence.md"
        report.write_text("# Evidence\n")
        self.assertIn("reports/: move operational assets to assets/reports/", validate(self.project))
        settings = self.project / PROJECT
        body = settings.read_text()
        if "- `assets/reports/`" not in body:
            settings.write_text(body.replace("## Project folders\n", "## Project folders\n\n- `assets/reports/` Generated reports.\n", 1))
        reports.rename(self.project / "assets/reports")
        self.assertEqual((self.project / "assets/reports/evidence.md").read_text(), "# Evidence\n")
        self.assertEqual(validate(self.project), [])

    def test_custom_asset_group_requires_a_declaration(self):
        group = "layout-test-exports"
        (self.project / "assets" / group).mkdir()
        self.assertTrue(any(f"assets/{group}/: declare asset group" in error for error in validate(self.project)))
        settings = self.project / PROJECT
        settings.write_text(settings.read_text().replace(
            "## Project folders\n", f"## Project folders\n\n- `assets/{group}/` Generated exports.\n", 1))
        self.assertEqual(validate(self.project), [])
        (self.project / "assets" / group).rename(self.project / group)
        self.assertIn(f"{group}/: move operational assets to assets/{group}/", validate(self.project))

    def test_nested_package_and_bad_owner(self):
        package = self.project / "skills/group/nested/SKILL.md"
        package.parent.mkdir(parents=True)
        package.write_text("# Nested\n")
        agents = self.project / "AGENTS.md"
        agents.write_text(agents.read_text().replace("skills/project-maintain/SKILL.md", "missing/SKILL.md"))
        errors = "\n".join(validate(self.project))
        self.assertIn("direct children", errors)
        self.assertIn("unresolved skill owner", errors)

    def test_renamed_project_updates_project_and_agent_titles(self):
        settings = self.project / PROJECT
        source = settings.read_text()
        original = re.search(r"^project:[ \t]*(.+)$", source, re.M)[1].strip().strip("'\"")
        target_name = original + " Renamed"
        config = re.sub(r"^project:.*$", lambda _: f"project: {target_name}", source, count=1, flags=re.M)
        settings.write_text(config)
        for name in ["AGENTS.md", PROJECT]:
            with self.subTest(name=name):
                self.assertIn(f"{name}: heading must identify the configured project", validate(self.project))
                path = self.project / name
                path.write_text(re.sub(r"^# .+$", lambda _: f"# {target_name} {path.stem}", path.read_text(), count=1, flags=re.M))
        self.assertEqual(validate(self.project), [])

    def test_control_must_resolve_inside_checkout(self):
        agents = self.project / "AGENTS.md"
        agents.unlink()
        agents.symlink_to(ROOT / "AGENTS.md")
        self.assertTrue(any("outside the checkout" in error for error in validate(self.project)))

    def test_parent_drift(self):
        (self.project / GUIDE).write_text("Local replacement\n")
        self.assertTrue(any(GUIDE in message for message in validate(self.project, ROOT)))
