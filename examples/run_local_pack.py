from __future__ import annotations

from kcengine.config import load_yaml
from kcengine.runtime.workflow import run_content_pack

pack = load_yaml("content_packs/entertainment.sample.yml")
result = run_content_pack(pack, dry_run=True, limit=1)
print(result.to_dict())
