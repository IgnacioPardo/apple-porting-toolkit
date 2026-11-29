#!/usr/bin/env python3
"""Find, record, and validate reusable Apple game-porting lessons."""

import argparse
from dataclasses import dataclass
import os
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent
LIBRARY = ROOT / "knowledge"
TEMPLATES = ROOT / "templates"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
KEYS = ("source", "target", "tags", "evidence")
LEVELS = ("measured", "observed", "proposed")
SECTIONS = ("When it applies", "What to do", "Evidence and limits")


@dataclass(frozen=True)
class Lesson:
    path: Path
    title: str
    summary: str
    sources: tuple[str, ...]
    targets: tuple[str, ...]
    tags: tuple[str, ...]
    evidence: str
    text: str


def parse_labels(value):
    if not value.startswith("[") or not value.endswith("]"):
        raise ValueError("expected a list of labels in [brackets]")
    labels = tuple(label.strip() for label in value[1:-1].split(","))
    if not all(SLUG.fullmatch(label) for label in labels):
        raise ValueError("labels must use lowercase letters, digits, or hyphens")
    if len(set(labels)) != len(labels):
        raise ValueError("duplicate labels")
    return labels


def read_lesson(path):
    if path.is_symlink() or not path.is_file() or not SLUG.fullmatch(path.stem):
        raise ValueError("expected a regular Markdown file with a lowercase slug")
    contents = path.read_text(encoding="utf-8")
    if not contents.startswith("---\n"):
        raise ValueError("missing metadata")
    raw_metadata, divider, body = contents[4:].partition("\n---\n")
    if not divider:
        raise ValueError("metadata has no closing delimiter")
    metadata = {}
    for line in raw_metadata.splitlines():
        key, _, value = line.partition(":")
        if key not in KEYS or key in metadata or not value.strip():
            raise ValueError("unknown, duplicate, or empty metadata field")
        metadata[key] = value.strip()
    if set(metadata) != set(KEYS):
        raise ValueError("required metadata fields are " + ", ".join(KEYS))

    sources, targets, tags = (parse_labels(metadata[key]) for key in KEYS[:3])
    evidence = metadata["evidence"]
    if evidence not in LEVELS:
        raise ValueError("evidence must be one of " + ", ".join(LEVELS))

    intro, *parts = re.split(r"^## (.+)\n", body.strip() + "\n", flags=re.MULTILINE)
    title, _, summary = intro.strip().partition("\n\n")
    if not title.startswith("# ") or len(title) <= 2 or "\n" in title:
        raise ValueError("expected a level-one title")
    if not summary or "\n\n" in summary:
        raise ValueError("expected one summary paragraph before the first section")
    if tuple(parts[::2]) != SECTIONS or not all(part.strip() for part in parts[1::2]):
        raise ValueError("expected nonempty sections in order: " + ", ".join(SECTIONS))
    if "<!-- PORTKIT:" in body:
        raise ValueError("draft has unfinished template fields")
    return Lesson(path, title[2:], " ".join(summary.split()), sources, targets, tags, evidence, body)


def read_library():
    lessons = []
    errors = []
    for path in sorted(LIBRARY.glob("*.md")):
        try:
            lessons.append(read_lesson(path))
        except (OSError, ValueError) as error:
            errors.append((path.name, error))
    return lessons, errors


def scoped(labels, requested):
    return requested is None or requested in labels or "any" in labels


def lesson_reference(lesson):
    return lesson.path.relative_to(ROOT).as_posix()


def display(lessons):
    if not lessons:
        print("No matching lessons.")
    for lesson in lessons:
        print(f"{lesson_reference(lesson)} [{lesson.evidence}]")
        print(f"  {lesson.title} — {lesson.summary}")


def find(args, lessons):
    terms = re.findall(r"\w+", " ".join(args.terms).casefold())
    results = []
    for lesson in lessons:
        if not scoped(lesson.sources, args.source) or not scoped(lesson.targets, args.target):
            continue
        if not set(args.tag).issubset(lesson.tags):
            continue
        if args.evidence and lesson.evidence != args.evidence:
            continue
        headline = f"{lesson.path.stem} {lesson.title} {lesson.summary}".casefold()
        searchable = " ".join((headline, *lesson.sources, *lesson.targets, *lesson.tags, lesson.text.casefold()))
        if all(term in searchable for term in terms):
            results.append((sum(term in headline for term in terms), lesson))
    results.sort(key=lambda item: (-item[0], item[1].path))
    display([lesson for _, lesson in results])


def start(args, lessons):
    eligible = [
        lesson
        for lesson in lessons
        if scoped(lesson.sources, args.source) and scoped(lesson.targets, args.target)
    ]
    eligible.sort(key=lambda lesson: (
        -len(set(args.tag).intersection(lesson.tags)),
        -(args.source in lesson.sources),
        -(args.target in lesson.targets),
        LEVELS.index(lesson.evidence),
        lesson.path,
    ))
    selected = eligible[:args.limit]
    print(f"{args.source} → {args.target}")
    display(selected)
    if args.record:
        print()
        write_record(args, selected)


def write_record(args, lessons):
    default_dir = Path.home() / ".local" / "share" / "apple-porting-toolkit" / "ports"
    records_dir = Path(os.environ.get("PORTKIT_RECORDS_DIR", default_dir)).expanduser().resolve()
    path = records_dir / f"{args.record}.md"
    if path.is_symlink():
        raise ValueError("the port record must be a regular file")
    if records_dir.is_relative_to(ROOT):
        raise ValueError("choose a records directory outside the toolkit checkout")
    records_dir.mkdir(parents=True, exist_ok=True)
    references = "\n".join(f"- `{lesson_reference(lesson)}`" for lesson in lessons)
    template = (TEMPLATES / "port-record.md").read_text(encoding="utf-8")
    record = template.format(
        id=args.record, source=args.source, target=args.target,
        references=references or "- No matching lessons at kickoff.",
    )
    try:
        with path.open("x", encoding="utf-8") as stream:
            stream.write(record)
    except FileExistsError:
        if not path.is_file():
            raise ValueError("the port record must be a regular file") from None
        print(f"Existing port record: {path}")
    else:
        print(f"Created port record: {path}")


def new(args):
    path = LIBRARY / f"{args.id}.md"
    title = args.title or args.id.replace("-", " ").capitalize()
    if "\n" in title or "\r" in title or not title.strip():
        raise ValueError("title must be a single nonempty line")
    template = (TEMPLATES / "lesson.md").read_text(encoding="utf-8")
    note = template.format(
        title=title.strip(), source=", ".join(dict.fromkeys(args.source)),
        target=", ".join(dict.fromkeys(args.target)), tags=", ".join(dict.fromkeys(args.tag)),
        evidence=args.evidence,
    )
    with path.open("x", encoding="utf-8") as stream:
        stream.write(note)
    print(path.relative_to(ROOT).as_posix())


def slug(value):
    if not SLUG.fullmatch(value):
        raise argparse.ArgumentTypeError("use lowercase letters, digits, and single hyphens")
    return value


def positive_count(value):
    try:
        count = int(value)
    except ValueError:
        count = 0
    if count < 1:
        raise argparse.ArgumentTypeError("use a positive integer")
    return count


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    search = commands.add_parser("find", help="search by text, platform, tag, or evidence")
    search.add_argument("terms", nargs="*")
    search.add_argument("--source", type=slug)
    search.add_argument("--target", type=slug)
    search.add_argument("--tag", type=slug, action="append", default=[])
    search.add_argument("--evidence", choices=LEVELS)

    kickoff = commands.add_parser("start", help="find relevant lessons and optionally create a local port record")
    kickoff.add_argument("--source", required=True, type=slug)
    kickoff.add_argument("--target", required=True, type=slug)
    kickoff.add_argument("--tag", type=slug, action="append", default=[], help="prefer these tags")
    kickoff.add_argument("--limit", type=positive_count, default=6)
    kickoff.add_argument("--record", type=slug, help="stable ID for an optional local journal")

    draft = commands.add_parser("new", help="create a lesson draft without replacing an existing note")
    draft.add_argument("id", type=slug)
    draft.add_argument("--title")
    for field in ("source", "target", "tag"):
        draft.add_argument(f"--{field}", required=True, type=slug, action="append")
    draft.add_argument("--evidence", required=True, choices=LEVELS)

    commands.add_parser("check", help="validate all checked-in and draft lessons")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        if args.command == "new":
            new(args)
            return 0

        lessons, errors = read_library()
        for name, error in errors:
            print(f"knowledge/{name}: {error}", file=sys.stderr)
        if args.command == "check":
            if not lessons or errors:
                if not lessons:
                    print("No complete lessons found.", file=sys.stderr)
                return 1
            print(f"Validated {len(lessons)} lessons.")
        elif args.command == "find":
            find(args, lessons)
        else:
            start(args, lessons)
    except (OSError, ValueError) as error:
        print(f"portkit: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
