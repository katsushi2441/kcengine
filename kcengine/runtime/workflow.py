from __future__ import annotations

from kcengine.adapters.collectors import collector_for
from kcengine.adapters.generators import generator_for
from kcengine.adapters.publishers import publisher_for
from kcengine.models import ContentItem, WorkflowResult
from kcengine.utils import unique_by_url


def run_content_pack(pack: dict, dry_run: bool = False, limit: int | None = None) -> WorkflowResult:
    errors: list[dict] = []
    sources = []
    for collector_spec in pack.get("collectors") or []:
        try:
            collector = collector_for(str(collector_spec.get("type") or ""))
            sources.extend(collector.collect(collector_spec))
        except Exception as exc:
            errors.append({"stage": "collect", "collector": collector_spec.get("type"), "error": str(exc)})
    sources = unique_by_url(sources)
    if limit is not None:
        sources = sources[: max(0, limit)]

    gen_spec = pack.get("generator") or {"type": "template"}
    generated: list[ContentItem] = []
    try:
        generator = generator_for(str(gen_spec.get("type") or "template"))
        for source in sources:
            generated.append(generator.generate(source, gen_spec, pack))
    except Exception as exc:
        errors.append({"stage": "generate", "error": str(exc)})

    published = 0
    if generated:
        pub_spec = pack.get("publisher") or {}
        try:
            publisher = publisher_for(str(pub_spec.get("type") or "json_file"))
            pub_result = publisher.publish(generated, pub_spec, dry_run=dry_run)
            published = int(pub_result.get("published") or 0)
        except Exception as exc:
            errors.append({"stage": "publish", "error": str(exc)})

    return WorkflowResult(
        ok=not errors,
        collected=len(sources),
        created=len(generated),
        published=published,
        skipped=max(0, len(sources) - len(generated)),
        errors=errors,
        items=[{"slug": item.slug, "title": item.title, "source_url": item.source.url} for item in generated],
    )
