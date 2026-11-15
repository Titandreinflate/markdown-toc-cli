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


