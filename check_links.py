"""Check local Markdown links in a documentation tree (Python 3.9+)."""

import argparse
import fnmatch
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


LINK = re.compile(r"(?<!!)\[[^\]]+\]\((<[^>]+>|[^\s)]+)(?:\s+['\"][^'\"]*['\"])?\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")


def headings(path):
    """Return GitHub-style heading slugs, including duplicate suffixes."""
    found, counts, fenced = set(), {}, False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if fenced:
            continue
        match = HEADING.match(line)
        if match:
            label = re.sub(r"<[^>]*>", "", match.group(1)).lower()
            label = re.sub(r"[^\w\- ]", "", label, flags=re.UNICODE).replace(" ", "-")
            suffix = counts.get(label, 0)
            counts[label] = suffix + 1
            found.add(label if suffix == 0 else f"{label}-{suffix}")
    return found


def check(root, exclude=()):
    root = root.resolve()
    problems = []
    files = [root] if root.is_file() else sorted(root.rglob("*.md"))
    files = [p for p in files if not any(fnmatch.fnmatch(p.relative_to(root if root.is_dir() else root.parent).as_posix(), pattern) for pattern in exclude)]
    for source in files:
        fenced = False
        for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
                continue
            if fenced:
                continue
            for match in LINK.finditer(line):
                raw = match.group(1).strip("<>")
                parts = urlsplit(raw)
                if parts.scheme or parts.netloc or raw.startswith(("mailto:", "//")):
                    continue
                target = (source.parent / unquote(parts.path)).resolve() if parts.path else source
                if not target.exists():
                    problems.append(f"{source}:{number}: missing file: {raw}")
                elif parts.fragment and target.suffix.lower() == ".md":
                    anchor = unquote(parts.fragment).lower()
                    if anchor not in headings(target):
                        problems.append(f"{source}:{number}: missing heading: {raw}")
    return problems, len(files)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=".", type=Path)
    parser.add_argument("--exclude", action="append", default=[], metavar="GLOB", help="Skip Markdown files matching a path relative to the checked directory; repeatable")
    args = parser.parse_args(argv)
    if not args.path.exists():
        parser.error(f"path does not exist: {args.path}")
    problems, count = check(args.path, args.exclude)
    for problem in problems:
        print(problem)
    print(f"Checked {count} Markdown file(s); found {len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
