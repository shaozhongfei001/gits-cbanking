#!/usr/bin/env python3
"""W5 合同测试：正例必须通过、负例必须失败（负例即"门禁有牙齿"的证明）。"""
from __future__ import annotations

import json
import pathlib
import sys

from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parents[4]
SCHEMA = ROOT / "generated/ontology/l1-abox-authority.schema.json"
POSITIVE = ROOT / "specs/ontology/examples/l1-abox-positive.json"
NEGATIVE = ROOT / "specs/ontology/examples/l1-abox-negative.json"


def main() -> int:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    positive = json.loads(POSITIVE.read_text(encoding="utf-8"))
    negative = json.loads(NEGATIVE.read_text(encoding="utf-8"))
    pos_errors = sorted(validator.iter_errors(positive), key=lambda e: list(e.path))
    neg_errors = sorted(validator.iter_errors(negative), key=lambda e: list(e.path))
    print(f"SCHEMA={SCHEMA.relative_to(ROOT)}")
    print(f"POSITIVE_ERRORS={len(pos_errors)}")
    print(f"NEGATIVE_ERRORS={len(neg_errors)}")
    for err in neg_errors:
        print(f"NEGATIVE_VIOLATION={list(err.path)} :: {err.message[:160]}")
    ok = not pos_errors and bool(neg_errors)
    print(f"W5-fixture-validator: {'PASS' if ok else 'FAIL'} (正例须 0 错、负例须 >0 错)")
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
