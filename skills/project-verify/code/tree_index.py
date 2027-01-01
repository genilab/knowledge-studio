"""Read-only topic resolution, record checks and migration preview. No network I/O."""
import argparse
import json
from pathlib import Path
import re

INDEX = "knowledge/INDEX.json"
ID = r"[a-z0-9]+(?:-[a-z0-9]+)*"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key: {key}")
        result[key] = value
    return result


def text(value):
    return isinstance(value, str) and value.strip() and value.isprintable()


def fields(row, keys):
    require(isinstance(row, dict) and set(row) == set(keys.split()), f"expected fields: {keys}")


def local(root, path, directory=False):
    """Check every component before reading. Paths here are canonical POSIX paths."""
    current = root
    for part in path.split("/"):
        require(part not in ("", ".", "..") and "\\" not in part and ":" not in part,
                f"unsafe path: {path}")
        current = current / part
        require(not current.is_symlink(), f"symlink: {current}")
    require(current.is_dir() if directory else current.is_file(), f"missing: {path}")
    return current


def check_reference(root, source):
    if source is None:
        return
    require(text(source), "invalid original reference")
    if not re.fullmatch(r"https?://[^/\s]+(?:/.*)?", source, re.I):
        local(root, source)


def load(root):
    file = local(root, INDEX)
    for other in (file.with_suffix(".md"), root / "INDEX.md", root / "INDEX.json"):
        require(not other.is_symlink() and not other.exists(), f"conflicting index: {other}")
    try:
        data = json.loads(file.read_text(encoding="utf8"), object_pairs_hook=unique)
    except RecursionError as exc:
        raise ValueError("excessive JSON nesting") from exc
    return Tree(root, data)


class Tree:
    def __init__(self, root, data):
        fields(data, "version topics reports")
        require(type(data["version"]) is int and data["version"] == 1, "unsupported version")
        require(isinstance(data["topics"], list) and isinstance(data["reports"], list), "expected arrays")
        self.root, self.data = root, data
        self.nodes, self.children = {}, {None: []}
        for row in data["topics"]:
            fields(row, "id title scope parent path")
            key = row["id"]
            require(all(text(row[k]) for k in ("id", "title", "scope", "path")), "invalid topic fields")
            require(re.fullmatch(ID, key) and key not in ("source", "all") and key not in self.nodes,
                    f"invalid or duplicate ID: {key}")
            self.nodes[key] = row
            self.children[key] = []
        for key, row in self.nodes.items():
            parent = row["parent"]
            require(parent is None or (text(parent) and parent in self.nodes), f"dangling parent: {key}")
            self.children[parent].append(key)
        order = list(self.walk())
        require(len(order) == len(self.nodes), "parent cycle")
        for row in order:
            parent = row["parent"]
            prefix = self.nodes[parent]["path"] + "/" if parent else ""
            require(row["path"] == prefix + row["id"], f"noncanonical topic path: {row['id']}")
            local(root, f"knowledge/{row['path']}/info.md")
        paths = set()
        for report in data["reports"]:
            fields(report, "title topic path")
            path = report["path"]
            require(text(report["title"]) and text(report["topic"]) and report["topic"] in self.nodes,
                    "invalid report title or topic")
            require(text(path) and path.startswith("assets/reports/") and path not in paths,
                    "invalid or duplicate report path")
            local(root, path)
            paths.add(path)

    def select(self, selector, under=None):
        candidates = self.nodes
        if under is not None:
            subtree = self.walk(under)
            parent = next(subtree)
            candidates = {node["id"]: node for node in subtree}
        if selector.startswith("id:"):
            key = selector[3:]
            matches = [key] if key in candidates else []
        else:
            matches = [key for key, node in candidates.items()
                       if key == selector or node["title"].casefold() == selector.casefold()]
        if not matches:
            scope = f" under id:{parent['id']}" if under is not None else ""
            raise ValueError(f"unknown topic: {selector}{scope}")
        if len(matches) > 1:
            options = ", ".join(f"id:{k} ({self.nodes[k]['path']})" for k in matches)
            raise ValueError(f"ambiguous topic, choose {options}")
        return matches[0]

    def walk(self, selector=None):
        pending = [self.select(selector)] if selector is not None else self.children[None][::-1]
        while pending:
            key = pending.pop()
            yield self.nodes[key]
            pending.extend(reversed(self.children[key]))

    def plan_topic(self, key, title, scope, parent=None):
        """Return a proposed row without creating a directory or changing the index."""
        self.verify()
        require(text(key) and re.fullmatch(ID, key) and key not in ("all", "source")
                and key not in self.nodes, "invalid or duplicate topic ID")
        require(text(title) and text(scope), "missing title or scope")
        parent_id = self.select(parent) if parent is not None else None
        prefix = self.nodes[parent_id]["path"] + "/" if parent_id else ""
        path = prefix + key
        target = self.root / "knowledge" / path
        require(not target.is_symlink() and not target.exists(), f"occupied: {path}")
        return dict(id=key, title=title, scope=scope, parent=parent_id, path=path)

    def check_source(self, selector, key, source, under=None):
        """Identify an existing registration to compare, or validate a new destination."""
        node = self.nodes[self.select(selector, under)]
        require(text(key) and re.fullmatch(ID, key), "invalid document ID")
        check_reference(self.root, source)
        existing = list(self.records(node))
        folder = self.root / "knowledge" / node["path"] / "source"
        for doc in existing:
            if Path(doc["record"]).name == key + "_info.md":
                require(source == doc["source"], "document ID conflict")
                return doc["record"]
        for doc in existing:
            if source is not None and source == doc["source"]:
                return doc["record"]
        for suffix in ("_info.md", "_source.md"):
            file = folder / (key + suffix)
            require(not file.is_symlink() and not file.exists(), f"occupied: {file}")
        return None

    def records(self, node):
        folder = "knowledge/" + node["path"]
        info = local(self.root, folder + "/info.md")
        body = info.read_text(encoding="utf8")
        for line in ("# " + node["title"], "- Topic ID: `" + node["id"] + "`", "- Scope: " + node["scope"],
                     "## Summary", "## Documents"):
            require(body.splitlines().count(line) == 1, f"{info}: expected {line}")
        summary, docs = body.split("## Documents\n", 1) if "## Documents\n" in body else (body, "")
        require("## Summary\n" in summary and summary.split("## Summary\n", 1)[1].strip(),
                f"missing summary: {info}")
        source_dir = info.parent / "source"
        require(not source_dir.is_symlink(), f"symlink: {source_dir}")
        seen, refs, linked = set(), set(), set()
        for line in docs.splitlines():
            if not line.strip():
                continue
            match = re.fullmatch(rf"- \[(.+)\]\(source/({ID})_info\.md\) — (.+)", line)
            require(match, f"invalid document entry: {info}")
            title, key, short = match.groups()
            require(key not in seen, f"duplicate document: {key}")
            seen.add(key)
            relative = f"{folder}/source/{key}_info.md"
            record = local(self.root, relative).read_text(encoding="utf8")
            source, content = parse_record(record, short, relative)
            check_reference(self.root, source)
            require(source is None or source not in refs, f"duplicate source: {relative}")
            refs.add(source)
            transcript = ""
            links = re.findall(r"\]\(([^)]*_source\.md)\)", content)
            if links:
                require(set(links) == {key + "_source.md"}, f"invalid transcript: {relative}")
                linked.add(links[0])
                transcript = local(self.root, folder + "/source/" + links[0]).read_text(encoding="utf8")
            yield {"topic": node["id"], "record": relative, "source": source,
                   "text": "\n".join([title, short, content, transcript])}
        if source_dir.exists():
            require(source_dir.is_dir(), f"invalid directory: {source_dir}")
            require({p.name for p in source_dir.glob("*_source.md")} == linked,
                    f"unlinked transcription: {source_dir}")
            actual = {p.name for p in source_dir.glob("*_info.md")}
            require(actual == {k + "_info.md" for k in seen}, f"unlisted document: {source_dir}")

    def verify(self):
        for node in self.walk():
            for _ in self.records(node):
                pass
        expected = {n["path"] + "/info.md" for n in self.nodes.values()}
        base = local(self.root, "knowledge", directory=True)
        actual = set()
        pending = [base]
        while pending:
            for item in pending.pop().iterdir():
                require(not item.is_symlink(), f"symlink: {item}")
                if item.is_dir() and item.name != "source":
                    pending.append(item)
                elif item.name == "info.md":
                    actual.add(item.relative_to(base).as_posix())
        require(actual == expected, "unindexed topic overview")

    def search(self, query, selector=None):
        require(query.strip(), "empty query")
        return [doc for node in self.walk(selector) for doc in self.records(node)
                if query.casefold() in doc["text"].casefold()]


def parse_record(record, short, path):
    lines = record.splitlines()
    require(lines and lines[0] == "---" and "---" in lines[1:], f"missing front matter: {path}")
    end = lines.index("---", 1)
    metadata = {}
    for line in lines[1:end]:
        key, sep, value = line.partition(":")
        if key in ("source", "summary"):
            require(sep and key not in metadata, f"invalid metadata: {path}")
            metadata[key] = json.loads(value.strip())
    fields(metadata, "source summary")
    source = metadata["source"]
    require(source is None or text(source), f"invalid source: {path}")
    require(metadata["summary"] == short, f"summary mismatch: {path}")
    content = "\n".join(lines[end + 1:])
    prefix, heading, rest = content.partition("\n## Summary\n")
    summary, description, detail = rest.partition("\n## Description\n")
    require(prefix.strip().startswith("# ") and heading and summary.strip() and description and detail.strip(),
            f"incomplete record: {path}")
    return source, content


def preview(root):
    """Accept only the original flat two-table format. Produce a candidate in memory."""
    old = local(root, "knowledge/INDEX.md")
    target = old.with_suffix(".json")
    require(not target.exists() and not target.is_symlink(), "JSON index already exists")
    lines = old.read_text(encoding="utf8").splitlines()
    headings = ["## Knowledge reports", "## Knowledge topics"]
    require([s for s in lines if s.startswith("## ")] == headings, "unexpected legacy sections")
    split = lines.index(headings[1])
    data = {"version": 1, "topics": [], "reports": []}

    def rows(section, header):
        lines = [s.strip() for s in section if s.strip()]
        require(header in lines, f"missing {header}")
        start = lines.index(header)
        require(not any("|" in s for s in lines[:start]) and lines[start+1:start+2] == ["| --- | --- |"],
                "unexpected legacy table")
        for line in lines[start+2:]:
            match = re.fullmatch(r"\| \[([^\]|]+)\]\(([^)|]+)\) \| ([^|]+) \|", line)
            require(match, "unsupported legacy row, review manually")
            yield match.groups()

    for title, link, scope in rows(lines[split+1:], "| Topic | Scope |"):
        require(re.fullmatch(rf"{ID}/info\.md", link), "invalid flat topic link")
        key = link.split("/")[0]
        data["topics"].append(dict(id=key, title=title, scope=scope, parent=None, path=key))
    for title, link, name in rows(lines[lines.index(headings[0])+1:split], "| Report | Topic |"):
        matches = [n["id"] for n in data["topics"] if name in (n["title"], n["id"])]
        require(len(matches) == 1 and link.startswith("../assets/reports/"), "unresolved legacy report")
        data["reports"].append(dict(title=title, topic=matches[0], path=link[3:]))
    Tree(root, data).verify()
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["verify", "status", "show", "search", "preview",
                                           "plan-topic", "check-source", "resolve"])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--topic", help="exact title or id:stable-id")
    parser.add_argument("--under", help="limit learning to descendants of this topic")
    parser.add_argument("--query")
    parser.add_argument("--id")
    parser.add_argument("--title")
    parser.add_argument("--scope")
    parser.add_argument("--source", help="original reference, omit for inline text")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        require(args.topic is None or args.action in ("show", "search", "plan-topic", "check-source", "resolve"), "unexpected topic filter")
        require(args.under is None or args.action in ("resolve", "check-source"), "unexpected parent filter")
        if args.action == "preview":
            result = preview(root)
        else:
            tree = load(root)
            if args.action == "plan-topic":
                result = tree.plan_topic(args.id, args.title, args.scope, args.topic)
            elif args.action == "resolve":
                require(args.topic, "select a single topic")
                result = tree.nodes[tree.select(args.topic, args.under)]
            elif args.action == "check-source":
                require(args.topic, "select a single topic")
                result = {"compare_existing": tree.check_source(args.topic, args.id, args.source, args.under)}
            elif args.action == "verify":
                tree.verify()
                result = {"verified": True}
            elif args.action == "status":
                result = {"topics": len(tree.nodes), "reports": len(tree.data["reports"])}
            elif args.action == "show":
                result = list(tree.walk(args.topic))
            else:
                result = tree.search(args.query or "", args.topic)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
