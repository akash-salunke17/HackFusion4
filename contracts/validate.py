"""Validate every fixture against its schema. Run: python contracts/validate.py"""
import json, pathlib, sys
from jsonschema import Draft7Validator, RefResolver

root = pathlib.Path(__file__).parent
store = {}
for p in (root / "schemas").glob("*.json"):
    s = json.loads(p.read_text(encoding="utf-8"))
    store[s["$id"]] = s

bad = 0
for p in sorted((root / "fixtures").glob("*.json")):
    name = p.stem.split(".")[0]
    schema = store[f"{name}.schema.json"]
    resolver = RefResolver.from_schema(schema, store=store)
    errs = list(Draft7Validator(schema, resolver=resolver).iter_errors(json.loads(p.read_text(encoding="utf-8"))))
    print(("OK   " if not errs else "FAIL ") + p.name)
    for e in errs:
        print("   ", e.message)
    bad += bool(errs)
sys.exit(1 if bad else 0)
