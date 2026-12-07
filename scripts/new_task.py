#!/usr/bin/env python3
"""Generate a task brief or session handoff from the templates in this repo.

Usage:
    python3 scripts/new_task.py brief "Research competitor pricing"
    python3 scripts/new_task.py handoff "End of day, pricing research"
    python3 scripts/new_task.py brief "Title" --owner specialist --out tasks/

The generated file is a filled-in skeleton: title, date, and owner are set,
the rest is yours (or your coordinator agent's) to complete. Standard library
only, no dependencies.
"""

import argparse
import datetime
import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATES = {
    "brief": REPO_ROOT / "templates" / "task-brief.md",
    "handoff": REPO_ROOT / "templates" / "handoff.md",
}


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled"


def render(kind: str, title: str, owner: str) -> str:
    template = TEMPLATES[kind].read_text(encoding="utf-8")
    today = datetime.date.today().isoformat()
    header = f"<!-- Generated {today} with scripts/new_task.py -->\n\n"
    body = template.replace("# Task Brief", f"# Task Brief: {title}", 1)
    body = body.replace("# Session Handoff", f"# Session Handoff: {title}", 1)
    body = body.replace("- **Title:**", f"- **Title:** {title}", 1)
    body = body.replace(
        "- **Owner role:** (coordinator / department lead / specialist)",
        f"- **Owner role:** {owner}",
        1,
    )
    return header + body


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=sorted(TEMPLATES), help="document type")
    parser.add_argument("title", help="task or session title")
    parser.add_argument(
        "--owner",
        default="specialist",
        choices=["coordinator", "department lead", "specialist"],
        help="owning role (briefs only)",
    )
    parser.add_argument(
        "--out",
        default=".",
        help="output directory (default: current directory)",
    )
    args = parser.parse_args()

    today = datetime.date.today().isoformat()
    filename = f"{today}-{args.kind}-{slugify(args.title)}.md"
    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / filename
    if out_path.exists():
        print(f"Refusing to overwrite existing file: {out_path}", file=sys.stderr)
        return 1
    out_path.write_text(render(args.kind, args.title, args.owner), encoding="utf-8")
    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
