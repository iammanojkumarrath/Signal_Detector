"""Shared text cleaning helpers."""

from __future__ import annotations

import re

_WHITESPACE_RE = re.compile(r"\s+")
_CONTROL_RE = re.compile(r"[\u0000-\u001f\u007f]")


def normalize_whitespace(text: str) -> str:
    """Collapse repeated whitespace into a single space."""
    return _WHITESPACE_RE.sub(" ", text).strip()


def clean_text(text: str) -> str:
    """Normalize text for downstream scoring."""
    text = text or ""
    text = _CONTROL_RE.sub(" ", text)
    text = text.replace("\xa0", " ")
    return normalize_whitespace(text)
