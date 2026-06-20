from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

import yaml

_ENV_RE = re.compile(r"\$\{([A-Z0-9_]+)(?::-(.*?))?\}")


def expand_env(value: Any) -> Any:
    if isinstance(value, str):
        def repl(match: re.Match[str]) -> str:
            name, default = match.group(1), match.group(2)
            return os.environ.get(name, default or "")
        return _ENV_RE.sub(repl, value)
    if isinstance(value, list):
        return [expand_env(v) for v in value]
    if isinstance(value, dict):
        return {k: expand_env(v) for k, v in value.items()}
    return value


def load_yaml(path: str | Path) -> dict[str, Any]:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError(f"YAML root must be a mapping: {path}")
    return expand_env(data)


def validate_content_pack(pack: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for key in ("name", "collectors", "generator", "publisher"):
        if key not in pack:
            errors.append(f"missing required key: {key}")
    if "collectors" in pack and not isinstance(pack["collectors"], list):
        errors.append("collectors must be a list")
    if "generator" in pack and not isinstance(pack["generator"], dict):
        errors.append("generator must be a mapping")
    if "publisher" in pack and not isinstance(pack["publisher"], dict):
        errors.append("publisher must be a mapping")
    return errors
