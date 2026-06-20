from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Protocol

import requests

from kcengine.models import ContentItem


class Publisher(Protocol):
    def publish(self, items: list[ContentItem], spec: dict[str, Any], dry_run: bool = False) -> dict[str, Any]: ...


def content_to_record(item: ContentItem, public_base_url: str = "") -> dict[str, Any]:
    url = f"{public_base_url.rstrip('/')}/{item.slug}" if public_base_url else ""
    return {
        "slug": item.slug,
        "title": item.title,
        "summary": item.summary,
        "body": item.body,
        "tags": item.tags,
        "source_title": item.source.title,
        "source_url": item.source.url,
        "source_name": item.source.source_name,
        "source_published_at": item.source.published_at,
        "created_at": item.created_at,
        "url": url,
        "metadata": item.metadata,
    }


class JSONFilePublisher:
    def publish(self, items: list[ContentItem], spec: dict[str, Any], dry_run: bool = False) -> dict[str, Any]:
        path = Path(str(spec.get("path") or "output/content.json"))
        public_base_url = str(spec.get("public_base_url") or "")
        records = [content_to_record(item, public_base_url) for item in items]
        if dry_run:
            return {"published": 0, "path": str(path), "records": records}
        path.parent.mkdir(parents=True, exist_ok=True)
        existing = []
        if path.exists():
            try:
                loaded = json.loads(path.read_text(encoding="utf-8"))
                existing = loaded if isinstance(loaded, list) else []
            except Exception:
                existing = []
        known = {row.get("source_url") for row in existing} | {row.get("slug") for row in existing}
        new_records = [row for row in records if row.get("source_url") not in known and row.get("slug") not in known]
        path.write_text(json.dumps(new_records + existing, ensure_ascii=False, indent=2), encoding="utf-8")
        return {"published": len(new_records), "path": str(path)}


class WebhookPublisher:
    def publish(self, items: list[ContentItem], spec: dict[str, Any], dry_run: bool = False) -> dict[str, Any]:
        url = str(spec.get("url") or "")
        if not url:
            raise ValueError("webhook publisher requires url")
        payload = {"items": [content_to_record(item, str(spec.get("public_base_url") or "")) for item in items]}
        if dry_run:
            return {"published": 0, "url": url, "payload": payload}
        res = requests.post(url, json=payload, timeout=int(spec.get("timeout", 20)))
        res.raise_for_status()
        return {"published": len(items), "url": url, "status_code": res.status_code}


def publisher_for(kind: str) -> Publisher:
    if kind == "json_file":
        return JSONFilePublisher()
    if kind == "webhook":
        return WebhookPublisher()
    raise ValueError(f"unknown publisher type: {kind}")
