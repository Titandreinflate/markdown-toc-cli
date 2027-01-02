# markdown-toc-cli

Create a linked table of contents from a Markdown file’s ATX headings, with headings inside fenced code blocks skipped. Handy when you need a quick TOC without adding a Markdown-processing dependency to a project. Requires Python 3.12; no third-party packages are needed.

Save this as `notes.md`:

```markdown
# Plan
## Ship
```

Run:

```sh
python entry.py --input notes.md
```

Output:

```markdown
- [Plan](#plan)
  - [Ship](#ship)
```

## Heading and output rules

The CLI reads the required `--input` path as UTF-8. It accepts ATX headings with one to six `#` characters and up to three leading spaces. Fenced blocks opened by at least three backticks or tildes are skipped; a closing fence must use the same marker and be at least as long as the opener.

`--min-level` and `--max-level` select an inclusive range and default to `1` and `6`. Each must be between 1 and 6, and the minimum cannot exceed the maximum. Output indentation follows the heading’s original level, so omitted levels leave gaps. Duplicate heading slugs receive `-1`, `-2`, and so on.

Heading labels retain link and image text but drop their destinations; inline code markers, emphasis markers, and HTML tags are removed. Slugs are lowercase, keep Unicode word characters, underscores, and hyphens, and replace runs of other characters with hyphens. The generated list is written to standard output; input and argument errors are reported to standard error.

<!-- last-checked: 2027-01-02 -->
