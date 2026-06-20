from __future__ import annotations

from typing import Any, Protocol

from kcengine.models import ContentItem, SourceItem
from kcengine.utils import compact_text, stable_slug


class Generator(Protocol):
    def generate(self, source: SourceItem, spec: dict[str, Any], pack: dict[str, Any]) -> ContentItem: ...


class TemplateGenerator:
    """Safe default generator for original short commentary."""

    def generate(self, source: SourceItem, spec: dict[str, Any], pack: dict[str, Any]) -> ContentItem:
        slug_prefix = str(pack.get("slug_prefix") or pack.get("name") or "content")
        tags = list(spec.get("tags") or pack.get("default_tags") or [])
        label = str(pack.get("label") or pack.get("name") or "Content")
        title_template = str(spec.get("title_template") or "{source_title}: {label}")
        title = title_template.format(source_title=compact_text(source.title, 60), label=label)
        summary = str(spec.get("summary_template") or "{source_title} をもとに、背景と論点を短く整理します。").format(source_title=compact_text(source.title, 80), label=label)
        body = [
            str(spec.get("lead_template") or "今回取り上げるのは「{source_title}」という話題です。").format(source_title=compact_text(source.title, 100), label=label),
            str(spec.get("context_template") or "元情報で確認できる範囲と、読者にとっての見どころを分けて扱います。"),
            str(spec.get("safety_template") or "本文は元情報の確認を前提にした紹介であり、未確認の事実を断定しません。"),
        ]
        return ContentItem(
            title=title,
            body=body,
            source=source,
            slug=stable_slug(slug_prefix, source.url or source.title),
            tags=tags,
            summary=summary,
            metadata={"generator": "template", "pack": pack.get("name")},
        )


def generator_for(kind: str) -> Generator:
    if kind == "template":
        return TemplateGenerator()
    raise ValueError(f"unknown generator type: {kind}")
