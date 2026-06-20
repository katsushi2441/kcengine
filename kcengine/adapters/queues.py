from __future__ import annotations

from typing import Any

import requests


def enqueue_rqdb4ai(api_url: str, token: str, function_name: str, kwargs: dict[str, Any], meta: dict[str, Any] | None = None, queue: str = "auto", timeout: int = 20) -> dict[str, Any]:
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    payload = {"queue": queue, "function": function_name, "kwargs": kwargs, "meta": meta or {}}
    res = requests.post(api_url.rstrip("/") + "/api/enqueue", json=payload, headers=headers, timeout=timeout)
    res.raise_for_status()
    return res.json()
