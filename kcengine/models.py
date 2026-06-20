from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class SourceItem:
    title: str
    url: str
    source_name: str = ""
    published_at: str = ""
    summary: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class ContentItem:
    title: str
    body: list[str]
    source: SourceItem
    slug: str
    tags: list[str] = field(default_factory=list)
    summary: str = ""
    created_at: str = field(default_factory=utc_now_iso)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class WorkflowResult:
    ok: bool
    created: int = 0
    collected: int = 0
    published: int = 0
    queued: int = 0
    skipped: int = 0
    errors: list[dict[str, Any]] = field(default_factory=list)
    items: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "created": self.created,
            "collected": self.collected,
            "published": self.published,
            "queued": self.queued,
            "skipped": self.skipped,
            "errors": self.errors,
            "items": self.items,
        }
