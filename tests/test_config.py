from kcengine.config import load_yaml, validate_content_pack


def test_sample_pack_valid():
    pack = load_yaml("content_packs/entertainment.sample.yml")
    assert validate_content_pack(pack) == []
