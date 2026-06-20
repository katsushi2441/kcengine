from __future__ import annotations

import hashlib
import re
from typing import Iterable


def stable_slug(prefix: str, value: str, length: int = 12) -> str:
    digest = hashlib.sha1(value.encode("utf-8")).hexdigest()[:length]
    clean_prefix = re.sub(r"[^a-zA-Z0-9_-]", "-", prefix).strip("-") or "item"
    return f"{clean_prefix}-{digest}"


def compact_text(value: str, limit: int = 120) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    return text if len(text) <= limit else text[:limit].rstrip() + "..."


def unique_by_url(items: Iterable):
    seen: set[str] = set()
    out = []
    for item in items:
        url = getattr(item, "url", "")
        key = url or getattr(item, "title", "")
        if key in seen:
            continue
        seen.add(key)
        out.append(item)
    return out
