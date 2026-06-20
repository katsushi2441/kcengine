from kcengine.config import load_yaml
from kcengine.runtime.workflow import run_content_pack


def test_static_workflow_dry_run():
    pack = load_yaml("content_packs/entertainment.sample.yml")
    pack["collectors"] = [pack["collectors"][0]]
    result = run_content_pack(pack, dry_run=True, limit=1)
    assert result.ok
    assert result.collected == 1
    assert result.created == 1
