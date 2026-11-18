"""Command-line interface for generating a Markdown table of contents."""

import argparse
import sys
from pathlib import Path

from toc import build_toc


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate a linked table of contents from Markdown headings.")
    parser.add_argument("--input", required=True, metavar="PATH", help="UTF-8 Markdown file to read")
    parser.add_argument("--min-level", type=int, default=1, metavar="N", help="lowest heading level to include (1-6)")
    parser.add_argument("--max-level", type=int, default=6, metavar="N", help="highest heading level to include (1-6)")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)

    if not 1 <= args.min_level <= 6:
        parser.error("--min-level must be between 1 and 6")
    if not 1 <= args.max_level <= 6:
        parser.error("--max-level must be between 1 and 6")
    if args.min_level > args.max_level:
        parser.error("--min-level can't be greater than --max-level")

    try:
        markdown = Path(args.input).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"entry.py: can't read {args.input!r}: {exc}", file=sys.stderr)
        return 2

    result = build_toc(markdown, args.min_level, args.max_level)
    if result:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
