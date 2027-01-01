"""Synthetic, disposable agent writes against the production read-only checker."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tree_index import INDEX, Tree, load, preview
from validate_layout import validate


class TreeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.file = self.root / INDEX
        self.file.parent.mkdir()
        self.save(dict(version=1, topics=[], reports=[]))

    def save(self, data):
        self.file.write_text(json.dumps(data))

    def snapshot(self):
        return {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def create(self, key, title, parent=None):
        tree = load(self.root)
        row = tree.plan_topic(key, title, "Local observations", parent)
        folder = self.file.parent / row["path"]
        folder.mkdir()
        (folder / "source").mkdir()
        (folder / "info.md").write_text(
            f"# {title}\n\n- Topic ID: `{key}`\n- Scope: Local observations\n\n"
            "## Summary\n\nLocal observations\n\n## Documents\n")
        tree.data["topics"].append(row)
        self.save(tree.data)
        load(self.root).verify()
        return folder

    def learn(self, selector, key, source, summary):
        tree = load(self.root)
        existing = tree.check_source(selector, key, source)
        folder = self.file.parent / tree.nodes[tree.select(selector)]["path"]
        record = (f"---\nsource: {json.dumps(source)}\nsummary: {json.dumps(summary)}\n---\n"
                  f"# Observations\n\n## Summary\n\n{summary}\n\n## Description\n\n"
                  f"Field notes. [Transcript]({key}_source.md)\n")
        if existing:
            if (self.root / existing).read_text() != record:
                raise ValueError("different registration")
            return False
        with (folder / "source" / (key + "_info.md")).open("x") as out:
            out.write(record)
        (folder / "source" / (key + "_source.md")).write_text("Gauge 17: " + summary)
        info = folder / "info.md"
        body = info.read_text().replace("\n\n## Documents", " " + summary + "\n\n## Documents")
        info.write_text(body + f"- [Observations](source/{key}_info.md) — {summary}\n")
        load(self.root).verify()
        return True

    def report(self):
        report = self.root / "assets/reports/flow.md"
        report.parent.mkdir(parents=True)
        report.write_text("Synthetic baseline")
        tree = load(self.root)
        tree.data["reports"].append(dict(title="Flow", topic="water", path="assets/reports/flow.md"))
        self.save(tree.data)
        return report

    def test_lifecycle(self):
        self.assertEqual(list(load(self.root).walk()), [])
        water = self.create("water", "Water")
        self.learn("Water", "note", "https://example.org/w", "Flow upstream")
        before = (water / "info.md").read_bytes()
        report = self.report()
        reports = load(self.root).data["reports"]
        self.create("rivers", "Rivers", "id:water")
        self.create("east", "Stations", "Rivers")
        self.create("lakes", "Lakes", "Water")
        self.create("west", "Stations", "Lakes")
        index = self.file.read_bytes()
        ref = "https://example.org/east?a=1&b=2"
        self.learn("id:east", "note", ref, "Flow at dawn")
        self.learn("id:west", "note", "https://example.org/west", "Flow at dusk")
        self.assertEqual(index, self.file.read_bytes())
        self.assertEqual(before, (water / "info.md").read_bytes())
        self.assertEqual(report.read_text(), "Synthetic baseline")
        snapshot = self.snapshot()
        tree = load(self.root)
        self.assertEqual(tree.data["reports"], reports)
        self.assertEqual([r["id"] for r in tree.walk("Rivers")], ["rivers", "east"])
        self.assertEqual([d["topic"] for d in tree.search("flow", "Water")], ["water", "east", "west"])
        hit, = tree.search("GAUGE 17", "id:rivers")
        self.assertEqual(hit["source"], ref)
        self.assertEqual(hit["record"], "knowledge/water/rivers/east/source/note_info.md")
        self.assertEqual(tree.search("dusk", "Rivers"), [])
        self.assertEqual(tree.search("upstream", "Rivers"), [])
        for selector in ["stations", "Sta", "id:missing"]:
            with self.assertRaises(ValueError):
                tree.search("flow", selector)
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            tree.check_source("Stations", "second", ref)
        self.assertFalse(self.learn("id:east", "note", ref, "Flow at dawn"))
        for key, source in [("new", ref), ("note", "https://example.org/other")]:
            with self.assertRaises(ValueError):
                self.learn("id:east", key, source, "Changed")
        self.assertEqual(self.snapshot(), snapshot)

    def test_learning_under_working_topic_and_one_time_override(self):
        self.create("water", "Water")
        self.create("coast", "Coast")
        self.create("basin", "Basin", "Water")
        river = self.create("river-stations", "Stations", "Basin")
        shore = self.create("shore-stations", "Stations", "Coast")
        tree = load(self.root)
        working_topic = "id:" + tree.select("Water")
        index = self.file.read_bytes()

        for parent, destination, key in [(working_topic, river, "first"), ("Coast", shore, "override"),
                                         (working_topic, river, "next")]:
            target = "id:" + tree.select("Stations", under=parent)
            self.assertIsNone(tree.check_source(target, key, None, under=parent))
            self.learn(target, key, None, key)
            self.assertTrue((destination / "source" / (key + "_info.md")).is_file())
        self.assertEqual(self.file.read_bytes(), index)
        before = self.snapshot()
        for target, parent in [("id:shore-stations", working_topic), ("Water", working_topic),
                               ("Absent", "Water"), ("Stations", "Unknown")]:
            with self.subTest(target=target, parent=parent), self.assertRaises(ValueError):
                tree.check_source(target, "blocked", None, under=parent)
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            tree.select("Stations")
        self.assertEqual(tree.select("id:shore-stations"), "shore-stations")
        self.assertEqual(before, self.snapshot())
        self.create("other-stations", "Stations", "Water")
        with self.assertRaisesRegex(ValueError, "ambiguous") as error:
            load(self.root).select("Stations", working_topic)
        self.assertNotIn("shore-stations", str(error.exception))

    def test_cli_status_selection_and_preflight(self):
        script = Path(__file__).resolve().parents[1] / "tree_index.py"

        def cli(*args, success=True):
            result = subprocess.run([sys.executable, "-B", str(script), "--root", str(self.root), *args],
                                    capture_output=True, text=True)
            if success:
                self.assertEqual(result.returncode, 0, result.stderr)
                return json.loads(result.stdout)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)
            return result.stderr

        self.assertEqual(cli("status"), {"topics": 0, "reports": 0})
        self.create("water", "Water")
        self.report()
        row = cli("plan-topic", "--topic", "id:water", "--id", "rivers", "--title", "Rivers",
                  "--scope", "Local observations")
        self.create("rivers", "Rivers", "id:water")
        self.assertEqual(cli("show", "--topic", "Rivers"), [row])
        self.assertEqual(cli("resolve", "--topic", "Rivers", "--under", "Water"), row)
        self.assertIsNone(cli("check-source", "--topic", "id:rivers", "--under", "Water",
                              "--id", "note")["compare_existing"])
        self.assertIn("unknown topic", cli("resolve", "--topic", "Water", "--under", "Rivers", success=False))
        self.assertIsNone(cli("check-source", "--topic", "Rivers", "--id", "note")["compare_existing"])
        self.learn("Rivers", "note", None, "Downstream flow")
        before = self.snapshot()
        self.assertEqual(cli("status"), {"topics": 2, "reports": 1})
        self.assertEqual(cli("search", "--topic", "Water", "--query", "flow")[0]["topic"], "rivers")
        self.assertTrue(cli("verify")["verified"])
        self.assertEqual(before, self.snapshot())
        data = load(self.root).data
        data["topics"][1]["parent"] = "unknown"
        self.save(data)
        self.assertIn("dangling parent", cli("status", success=False))

    def test_deeper_than_example(self):
        folder = self.file.parent
        rows = []
        parent = None
        for i in range(40):
            key = f"level-{i}"
            folder = folder / key
            folder.mkdir()
            (folder / "info.md").write_text(
                f"""# Level
- Topic ID: `{key}`
- Scope: Depth
## Summary
Depth
## Documents
""")
            rows.append(dict(id=key, parent=parent, title="Level", scope="Depth",
                             path=folder.relative_to(self.file.parent).as_posix()))
            parent = key
        self.save(dict(version=1, topics=rows[::-1], reports=[]))
        tree = load(self.root)
        tree.verify()
        self.assertEqual(list(tree.walk("id:level-17")), rows[17:])

    def test_duplicate_ids_and_bad_plans(self):
        self.create("water", "Water")
        tree = load(self.root)
        for key in ("source", "all", "water", "../bad", "a/b", ""):
            with self.assertRaises(ValueError):
                tree.plan_topic(key, "Title", "Scope")
        with self.assertRaises(ValueError):
            tree.plan_topic("other", "Other", " ")
        with self.assertRaises(ValueError):
            tree.plan_topic("other", "Other", "OK", "id:missing")
        (self.file.parent / "other").mkdir()
        with self.assertRaises(ValueError):
            tree.plan_topic("other", "Other", "OK")
        tree.data["topics"] *= 2
        self.save(tree.data)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            load(self.root)

    def test_bad_graph_and_unsafe_paths(self):
        self.create("water", "Water")
        self.create("child", "Child", "Water")
        data = load(self.root).data
        for field, value in [("parent", "child"), ("parent", "absent"), ("parent", []),
                             ("path", "child"), ("path", "../water"), ("path", "/tmp"),
                             ("path", "water\\child"), ("scope", ""), ("title", None)]:
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                row = dict(data["topics"][0], **{field: value})
                Tree(self.root, dict(data, topics=[row, data["topics"][1]]))
        self.save(dict(data, topics=list(reversed(data["topics"]))))
        self.assertEqual([n["id"] for n in load(self.root).walk()], ["water", "child"])
        self.assertFalse(any(INDEX in err for err in validate(self.root)))
        self.file.write_text('{"version":1,"topics":[],"topics":[],"reports":[]}')
        self.assertTrue(any("duplicate JSON key" in err for err in validate(self.root)))
        for bad in ["{", "null", "[]", '{"version":true,"topics":[],"reports":[]}']:
            self.file.write_text(bad)
            with self.assertRaises(ValueError):
                load(self.root)

    def test_symlinks_and_dangling_reports(self):
        folder = self.create("water", "Water")
        report = self.report()
        data = load(self.root).data
        for field, value in [("topic", "missing"), ("path", "assets/reports/../../outside"),
                             ("path", "/etc/passwd"), ("path", "assets/reports/missing")]:
            with self.assertRaises(ValueError):
                Tree(self.root, dict(data, reports=[dict(data["reports"][0], **{field: value})]))
        report.rename(self.root / "outside")
        report.symlink_to(self.root / "outside")
        with self.assertRaisesRegex(ValueError, "symlink"):
            load(self.root)
        self.save(dict(data, reports=[]))
        folder.rename(self.root / "hidden")
        folder.symlink_to(self.root / "hidden", target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symlink"):
            load(self.root)

    def test_broken_records_never_mean_no_match(self):
        folder = self.create("water", "Water")
        self.learn("Water", "note", None, "High tide")
        doc = folder / "source/note_info.md"
        original = doc.read_text()
        for change in [original.replace("High tide", "Low tide"),
                       original.replace("(note_source.md)", "(../note_source.md)"), "invalid"]:
            doc.write_text(change)
            with self.assertRaises(ValueError):
                load(self.root).search("absent")
        doc.unlink()
        with self.assertRaises(ValueError):
            load(self.root).verify()

    def test_local_original_boundaries(self):
        folder = self.create("water", "Water")
        original = folder / "source/gauge.txt"
        original.write_text("Recorded at noon")
        self.learn("Water", "gauge", "knowledge/water/source/gauge.txt", "Noon")
        tree = load(self.root)
        for path in ["../outside", "/etc/passwd", "knowledge/../PROJECT.md", "missing"]:
            with self.assertRaises(ValueError):
                tree.check_source("Water", "next", path)
        original.unlink()
        with self.assertRaises(ValueError):
            tree.verify()

    def test_unlisted_overview_and_transcription(self):
        folder = self.create("water", "Water")
        unused = folder / "source/other_source.md"
        unused.touch()
        with self.assertRaisesRegex(ValueError, "unlinked"):
            load(self.root).verify()
        unused.unlink()
        (folder / "child").mkdir()
        (folder / "child/info.md").touch()
        with self.assertRaisesRegex(ValueError, "unindexed"):
            load(self.root).verify()

    def test_populated_flat_preview(self):
        self.create("water", "Water")
        self.create("land", "Land")
        self.learn("Water", "note", "https://example.org/note", "Large waves")
        self.report()
        expected = load(self.root).data
        old = self.file.with_suffix(".md")
        old.write_text("# Legacy\n## Knowledge reports\n| Report | Topic |\n| --- | --- |\n"
                       "| [Flow](../assets/reports/flow.md) | Water |\n"
                       "## Knowledge topics\n| Topic | Scope |\n| --- | --- |\n"
                       "| [Water](water/info.md) | Local observations |\n"
                       "| [Land](land/info.md) | Local observations |\n")
        with self.assertRaises(ValueError):
            load(self.root)
        with self.assertRaises(ValueError):
            preview(self.root)
        self.file.unlink()
        before = self.snapshot()
        self.assertEqual(preview(self.root), expected)
        self.assertEqual(self.snapshot(), before)
        old.write_text(old.read_text().replace("| Water |", "| Unknown |"))
        with self.assertRaises(ValueError):
            preview(self.root)


if __name__ == "__main__":
    unittest.main()
