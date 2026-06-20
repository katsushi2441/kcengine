from __future__ import annotations

from typing import Any


def goal_from_content_pack(pack: dict[str, Any], function_name: str, queue: str = "auto") -> dict[str, Any]:
    name = str(pack.get("name") or "content-pack")
    target = int(pack.get("daily_target") or 10)
    per_run = int(pack.get("per_run_target") or min(target, 5))
    return {
        "goal_name": f"{name}-daily-publish",
        "worker_name": f"{name}-worker-enqueue",
        "description": f"Publish {pack.get('label') or name} content until the daily target is met.",
        "function_name": function_name,
        "queue": queue,
        "resource": pack.get("resource", "default"),
        "daily_target": target,
        "per_run_target": per_run,
        "max_runs_per_day": int(pack.get("max_runs_per_day") or target),
        "cooldown_seconds": int(pack.get("cooldown_seconds") or 900),
        "priority": int(pack.get("priority") or 100),
        "enabled": 1,
        "payload": {
            "kwargs": {"target_count": per_run, "source": "worker_auto"},
            "meta": {"source": "worker_auto", "worker_name": f"{name}-worker-enqueue"},
            "evaluation": {"item_count_keys": ["items", "created", "published"]},
            "timeout": int(pack.get("timeout") or 1800),
            "result_ttl": int(pack.get("result_ttl") or 86400),
            "failure_ttl": int(pack.get("failure_ttl") or 604800),
        },
    }
