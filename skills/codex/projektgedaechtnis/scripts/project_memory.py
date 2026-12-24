#!/usr/bin/env python3
"""Store and retrieve explicit project notes in a local JSONL file."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
import uuid

SECRET = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b|\b(?:password|passwort|api[_ -]?key|token)\s*[:=]\s*\S+", re.I)


def location(root):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Projektwurzel ist kein Verzeichnis")
    folder = root / ".project-memory"
    file = folder / "entries.jsonl"
    if folder.is_symlink() or file.is_symlink():
        raise ValueError("Symbolische Links sind für das Gedächtnis nicht erlaubt")
    return folder, file


def read_entries(file):
    if not file.exists():
        raise ValueError("Projektgedächtnis fehlt; zuerst init ausführen")
    with file.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init")
    add = sub.add_parser("add")
    add.add_argument("kind", choices=["decision", "open", "status"])
    add.add_argument("--source", required=True)
    add.add_argument("--text")
    search = sub.add_parser("search")
    search.add_argument("term")
    recent = sub.add_parser("recent")
    recent.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    folder, file = location(args.root)
    if args.command == "init":
        folder.mkdir(mode=0o700, exist_ok=True)
        fd = os.open(file, os.O_WRONLY | os.O_CREAT | os.O_APPEND | getattr(os, "O_NOFOLLOW", 0), 0o600)
        os.close(fd)
        print(file)
    elif args.command == "add":
        if not file.is_file():
            raise ValueError("Projektgedächtnis fehlt; zuerst init ausführen")
        text = (args.text if args.text is not None else sys.stdin.read()).strip()
        source = args.source.strip()
        if not text or not source or len(text) > 4000 or len(source) > 500:
            raise ValueError("Text und Quelle müssen vorhanden und kurz sein")
        if SECRET.search(text) or SECRET.search(source):
            raise ValueError("Mögliches Geheimnis erkannt; Eintrag abgelehnt")
        entry = {"id": str(uuid.uuid4()), "date": datetime.now(timezone.utc).isoformat(),
                 "kind": args.kind, "text": text, "source": source}
        data = (json.dumps(entry, ensure_ascii=False) + "\n").encode("utf-8")
        fd = os.open(file, os.O_WRONLY | os.O_APPEND | getattr(os, "O_NOFOLLOW", 0))
        try:
            if os.write(fd, data) != len(data):
                raise OSError("Eintrag unvollständig geschrieben")
        finally:
            os.close(fd)
        print(json.dumps(entry, ensure_ascii=False))
    else:
        entries = read_entries(file)
        if args.command == "search":
            term = args.term.casefold()
            entries = [e for e in entries if term in json.dumps(e, ensure_ascii=False).casefold()]
        else:
            if args.limit < 1:
                raise ValueError("limit muss positiv sein")
            entries = entries[-args.limit:]
        print(json.dumps(entries, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError) as exc:
        sys.exit(str(exc))
