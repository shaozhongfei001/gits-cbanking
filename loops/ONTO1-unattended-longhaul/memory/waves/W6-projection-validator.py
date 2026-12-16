#!/usr/bin/env python3
"""W6 合同测试：投影合同正例/实例必须通过、负例必须失败（负例即"门禁有牙齿"的证明）。"""
from __future__ import annotations

import json
import pathlib
import sys

from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parents[4]
SCHEMA = ROOT / "generated/ontology/l1-abox-projection.schema.json"
POSITIVE = ROOT / "specs/ontology/examples/l1-abox-projection-positive.json"
NEGATIVE = ROOT / "specs/ontology/examples/l1-abox-projection-negative.json"
INSTANCE = ROOT / "specs/ontology/instances/projection-L1-GITS.json"


def main() -> int:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    results = {}
    for label, path in (("POSITIVE", POSITIVE), ("NEGATIVE", NEGATIVE), ("INSTANCE", INSTANCE)):
        data = json.loads(path.read_text(encoding="utf-8"))
        errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
        results[label] = errors
        print(f"{label}_ERRORS={len(errors)}")
        if label == "NEGATIVE":
            for err in errors:
                print(f"NEGATIVE_VIOLATION={list(err.path)} :: {err.message[:160]}")
    ok = (not results["POSITIVE"] and not results["INSTANCE"] and bool(results["NEGATIVE"]))
    print(f"W6-projection-validator: {'PASS' if ok else 'FAIL'} (正例/实例须 0 错、负例须 >0 错)")
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
