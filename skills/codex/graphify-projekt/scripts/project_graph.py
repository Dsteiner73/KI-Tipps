#!/usr/bin/env python3
"""Build a limited local file graph from Python imports and Markdown links."""
import argparse
import ast
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

SKIP = {".git", ".venv", "venv", "node_modules", "__pycache__", "dist", "build"}
LINK = re.compile(r"!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)")


def build(root):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Projektwurzel ist kein Verzeichnis")
    paths = {}
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith(".")
                         and not (Path(base) / d).is_symlink())
        for name in sorted(files):
            p = Path(base) / name
            if name.startswith(".") or p.is_symlink() or p.suffix.lower() not in {".py", ".md"}:
                continue
            if p.stat().st_size <= 1048576:
                paths[p.relative_to(root).as_posix()] = p
    modules = {}
    for rel in paths:
        if rel.endswith(".py"):
            parts = rel[:-3].split("/")
            if parts[-1] == "__init__":
                parts.pop()
            if parts:
                modules[".".join(parts)] = rel
    edges = set()
    for rel, p in paths.items():
        try:
            content = p.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            continue
        if rel.endswith(".py"):
            try:
                tree = ast.parse(content)
            except SyntaxError:
                continue
            package = rel[:-3].split("/")[:-1]
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    names = [a.name for a in node.names]
                elif isinstance(node, ast.ImportFrom):
                    prefix = package[:len(package) - node.level + 1] if node.level and node.level <= len(package) else []
                    if node.level > len(package):
                        continue
                    base = ".".join(prefix + ([node.module] if node.module else [])) if node.level else (node.module or "")
                    names = [base] + [".".join(filter(None, [base, a.name])) for a in node.names]
                else:
                    continue
                for name in names:
                    if name in modules and modules[name] != rel:
                        edges.add((rel, modules[name], node.lineno, "python-import"))
        else:
            for line_no, line in enumerate(content.splitlines(), 1):
                for match in LINK.finditer(line):
                    url = urlsplit(match.group(1))
                    if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                        continue
                    target = (p.parent / unquote(url.path)).resolve()
                    try:
                        target_rel = target.relative_to(root).as_posix()
                    except ValueError:
                        continue
                    if target_rel in paths and target_rel != rel:
                        edges.add((rel, target_rel, line_no, "markdown-link"))
    return {"schema": 1, "files": sorted(paths), "edges": [
        {"source": a, "target": b, "line": n, "type": t} for a, b, n, t in sorted(edges)
    ]}


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build")
    b.add_argument("root", type=Path)
    b.add_argument("--output", type=Path)
    q = sub.add_parser("query")
    q.add_argument("graph", type=Path)
    q.add_argument("term")
    args = parser.parse_args()
    if args.command == "build":
        result = build(args.root)
        data = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8") as f:
                f.write(data)
        else:
            sys.stdout.write(data)
    else:
        graph = json.loads(args.graph.read_text(encoding="utf-8"))
        if graph.get("schema") != 1:
            raise ValueError("Unbekanntes Graphformat")
        term = args.term.casefold()
        print(json.dumps([e for e in graph["edges"] if term in e["source"].casefold()
                          or term in e["target"].casefold()], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(str(exc))
