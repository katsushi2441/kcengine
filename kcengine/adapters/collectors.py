from __future__ import annotations

import email.utils
import html
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import timezone
from typing import Any, Protocol

from kcengine.models import SourceItem


class Collector(Protocol):
    def collect(self, spec: dict[str, Any]) -> list[SourceItem]: ...


class GoogleNewsRSSCollector:
    """Collect public Google News RSS search results.

    This adapter intentionally returns source metadata only. It does not scrape
    article bodies or bypass publisher controls.
    """

    def collect(self, spec: dict[str, Any]) -> list[SourceItem]:
        query = str(spec.get("query") or "").strip()
        if not query:
            return []
        params = urllib.parse.urlencode({
            "q": query,
            "hl": spec.get("hl", "ja"),
            "gl": spec.get("gl", "JP"),
            "ceid": spec.get("ceid", "JP:ja"),
        })
        url = "https://news.google.com/rss/search?" + params
        req = urllib.request.Request(url, headers={"User-Agent": "kcengine/0.1"})
        with urllib.request.urlopen(req, timeout=int(spec.get("timeout", 20))) as res:
            xml_bytes = res.read()
        root = ET.fromstring(xml_bytes)
        items: list[SourceItem] = []
        for node in root.findall("./channel/item"):
            title = html.unescape((node.findtext("title") or "").strip())
            link = (node.findtext("link") or "").strip()
            source_el = node.find("source")
            source_name = html.unescape((source_el.text or "").strip()) if source_el is not None else "Google News"
            published_at = node.findtext("pubDate") or ""
            if published_at:
                try:
                    published_at = email.utils.parsedate_to_datetime(published_at).astimezone(timezone.utc).isoformat()
                except Exception:
                    pass
            if title and link:
                items.append(SourceItem(title=title, url=link, source_name=source_name, published_at=published_at, metadata={"collector": "google_news_rss", "query": query}))
        return items


class StaticCollector:
    """Return sources embedded in a content pack. Useful for examples/tests."""

    def collect(self, spec: dict[str, Any]) -> list[SourceItem]:
        out = []
        for item in spec.get("items") or []:
            out.append(SourceItem(
                title=str(item.get("title") or ""),
                url=str(item.get("url") or ""),
                source_name=str(item.get("source_name") or "static"),
                summary=str(item.get("summary") or ""),
                metadata={"collector": "static"},
            ))
        return [item for item in out if item.title and item.url]


def collector_for(kind: str) -> Collector:
    if kind == "google_news_rss":
        return GoogleNewsRSSCollector()
    if kind == "static":
        return StaticCollector()
    raise ValueError(f"unknown collector type: {kind}")
