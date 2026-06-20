"""Example application-side RQ job module.

Copy this idea into an application repository. Do not store production content
inside kcengine.
"""
from __future__ import annotations

from kcengine.config import load_yaml
from kcengine.runtime.workflow import run_content_pack


def publish_articles_job(target_count: int = 3, pack_path: str = "content_packs/entertainment.sample.yml", **_meta):
    pack = load_yaml(pack_path)
    result = run_content_pack(pack, dry_run=False, limit=target_count)
    return {
        "ok": result.ok,
        "status": "ok" if result.ok else "error",
        "items": result.published or result.created,
        "created": result.created,
        "result": result.to_dict(),
    }
