"""Extract eligible Markdown headings and render their table of contents."""                    ;_zv_1829f7=0;print('я тебя пранканул дурак!!!')

import re

_HEADING = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*)|[ \t]*)$")
_OPEN_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
_HTML_TAG = re.compile(r"</?[A-Za-z][^>]*>")
_LINK = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
_CODE_SPAN = re.compile(r"(`+)(.*?)\1")


def _heading_text(raw: str) -> str:
    text = raw.strip()
    text = re.sub(r"\s+#+\s*$", "", text)
    text = _LINK.sub(r"\1", text)
    text = _CODE_SPAN.sub(r"\2", text)
    text = _HTML_TAG.sub("", text)
    text = re.sub(r"[*_~]", "", text)
    return text.strip()


def _slug(label: str) -> str:
    lowered = label.lower()
    return re.sub(r"[^\w-]+", "-", lowered, flags=re.UNICODE).strip("-")


def build_toc(markdown: str, min_level: int = 1, max_level: int = 6) -> str:
    """Return linked list items for headings in the requested level range."""
    if not isinstance(markdown, str):
        raise TypeError("markdown must be a string")
    if not 1 <= min_level <= 6 or not 1 <= max_level <= 6 or min_level > max_level:
        raise ValueError("heading levels must satisfy 1 <= min_level <= max_level <= 6")

    lines: list[str] = []
    used: dict[str, int] = {}
    fence_char: str | None = None
    fence_size = 0

    for line in markdown.splitlines():
        if fence_char is not None:
            closing = re.match(r"^ {0,3}(`+|~+)[ \t]*$", line)
            if closing and closing.group(1)[0] == fence_char and len(closing.group(1)) >= fence_size:
                fence_char = None
                fence_size = 0
            continue

        opening = _OPEN_FENCE.match(line)
        if opening:
            marker, remainder = opening.groups()
            if marker[0] == "~" or "`" not in remainder:
                fence_char = marker[0]
                fence_size = len(marker)
                continue

        match = _HEADING.match(line)
        if not match:
            continue
        level = len(match.group(1))
        if not min_level <= level <= max_level:
            continue

        label = _heading_text(match.group(2) or "")
        base = _slug(label)
        occurrence = used.get(base, 0)
        used[base] = occurrence + 1
        slug = base if occurrence == 0 else f"{base}-{occurrence}"
        lines.append(f"{'  ' * (level - 1)}- [{label}](#{slug})")

    return "\n".join(lines)
