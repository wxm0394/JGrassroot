import json, pathlib
ROOT = pathlib.Path(__file__).parent.parent
def test_schemas_valid_json():
    for name in ["raw_items.schema.json", "coded_items.schema.json"]:
        s = json.loads((ROOT / "schema" / name).read_text())
        assert s["type"] == "object" and s["required"]
def test_no_forbidden_dirs():
    for bad in ["data", "collectors/local", "sentinel"]:
        assert not (ROOT / bad).exists(), bad
