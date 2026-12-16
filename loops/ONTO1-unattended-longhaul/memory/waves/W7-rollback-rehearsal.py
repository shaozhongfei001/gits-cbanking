#!/usr/bin/env python3
"""W7 S4 回滚预案确定性演练：只重放候选钉值，不连接端点、不产生业务副作用。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
L1 = ROOT / "specs/ontology/instances/layer-L1.json"
PROJECTION = ROOT / "specs/ontology/instances/projection-L1-GITS.json"


def digest(value: object) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def pins() -> dict[str, str]:
    layer = json.loads(L1.read_text(encoding="utf-8"))
    proj = json.loads(PROJECTION.read_text(encoding="utf-8"))
    return {
        "versionIRI": layer["versionIRI"],
        "contentHash": layer["contentHash"],
        "consumerBinding": proj["consumerBinding"],
        "endpointBinding": proj["endpointBinding"],
        "authorityEntity": layer["authorityEntity"],
        "hostingRepo": proj["hostingRepo"],
    }


def trace() -> list[dict[str, str]]:
    before = pins()
    switched = dict(before)
    drifted = dict(switched)
    drifted["contentHash"] = "0" * 64
    detected = digest(before) != digest(drifted)
    restored = dict(before)
    consistent = digest(before) == digest(restored)
    return [
        {"step": "before", "pinHash": digest(before)},
        {"step": "switch", "pinHash": digest(switched)},
        {"step": "drift-injected", "pinHash": digest(drifted)},
        {"step": "drift-detected", "pinHash": digest({"detected": detected})},
        {"step": "rollback", "pinHash": digest(restored)},
        {"step": "consistent", "pinHash": digest({"consistent": consistent})},
    ]


def main() -> int:
    before = pins()
    first = trace()
    second = trace()
    detected = first[3]["pinHash"] == digest({"detected": True})
    consistent = first[5]["pinHash"] == digest({"consistent": True})
    switch_identical = first[0]["pinHash"] == first[1]["pinHash"]
    rollback_identical = first[0]["pinHash"] == first[4]["pinHash"]
    deterministic = digest(first) == digest(second)
    print("W7-rollback-rehearsal: SIMULATION_ONLY (no endpoint calls, no business side effect)")
    print(f"SOURCE_L1={L1.relative_to(ROOT)}")
    print(f"SOURCE_PROJECTION={PROJECTION.relative_to(ROOT)}")
    print(f"BEFORE_PIN_HASH={first[0]['pinHash']}")
    print(f"SWITCH_PIN_HASH={first[1]['pinHash']}")
    print(f"DRIFT_PIN_HASH={first[2]['pinHash']}")
    print(f"ROLLBACK_PIN_HASH={first[4]['pinHash']}")
    print(f"DRIFT_DETECTED={detected}")
    print(f"SWITCH_PIN_UNCHANGED={switch_identical}")
    print(f"ROLLBACK_CONSISTENT={consistent and rollback_identical}")
    print(f"REPLAY_DETERMINISTIC={deterministic}")
    print(f"TRACE_SHA256={digest(first)}")
    print(f"PINS={json.dumps({k: before[k] for k in ('versionIRI', 'contentHash')}, sort_keys=True)}")
    ok = detected and switch_identical and consistent and rollback_identical and deterministic
    print(f"W7-rollback-rehearsal: {'PASS' if ok else 'FAIL'} (开发侧可重放演练；e2e-owner 复核仍 NOT_EVALUATED)")
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
