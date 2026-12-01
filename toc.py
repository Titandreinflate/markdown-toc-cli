"""Extract eligible Markdown headings and render their table of contents."""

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


