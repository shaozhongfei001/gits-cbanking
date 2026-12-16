#!/usr/bin/env python3
"""W20 生效登记机读核验：钉值重钉、schema 未发明字段、双侧门禁清洁、登记载体一致。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
WAVES = LOOP / "memory/waves"
EVID = LOOP / "evidence"
REGISTRY = WAVES / "W20-EFFECTIVITY-REGISTRY.json"
LAYER = ROOT / "specs/ontology/instances/layer-L1.json"
PROJECTION = ROOT / "specs/ontology/instances/projection-L1-GITS.json"
SCHEMA = ROOT / "specs/ontology/l1-abox-projection.schema.json"
KERT_AUTH = ROOT / "../Leibniz-KERT/specs/ontology/l1-abox-authority/L1-ABOX-AUTHORITY.json"
KERT_LANDING = ROOT / "../Leibniz-KERT/specs/ontology/l1-abox-authority/LANDING.md"
REGISTRATION = EVID / "W20-EFFECTIVITY-REGISTRATION.md"
GATE = WAVES / "W18-dual-pin-gate.py"


def digest(value: object) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def main() -> int:
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    layer = json.loads(LAYER.read_text(encoding="utf-8"))
    proj = json.loads(PROJECTION.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    auth = json.loads(KERT_AUTH.read_text(encoding="utf-8"))
    pins = registry["consumerPinRebinding"]["pins"]
    pin_ok = (
        pins["versionIRI"] == layer["versionIRI"] == proj["versionIRI"] and
        pins["contentHash"] == layer["contentHash"] == proj["contentHash"] and
        pins["endpointBinding"] == proj["endpointBinding"] == auth["projection"]["endpointBinding"] and
        pins["consumerBinding"] == proj["consumerBinding"] == auth["projection"]["consumerBinding"] and
        registry["consumerPinRebinding"]["pinSha256"] == digest(pins)
    )
    schema_ok = (set(proj.keys()) == set(schema["properties"].keys()) and
                 proj["status"] == "CANDIDATE" and auth["status"] == "CANDIDATE" and
                 "effective" not in proj and "effective" not in auth and
                 schema["additionalProperties"] is False)
    proc = subprocess.run([sys.executable, str(GATE)], cwd=ROOT, capture_output=True, text=True)
    gate_clean = proc.returncode == 0 and "FINDINGS=[]" in proc.stdout
    registration_ok = ("EFFECTIVE_WITHIN_AUTHORIZED_SCOPE" in REGISTRATION.read_text(encoding="utf-8")
                       and "W20 生效登记" in KERT_LANDING.read_text(encoding="utf-8")
                       and registry["effectivity"] == "EFFECTIVE_WITHIN_AUTHORIZED_SCOPE"
                       and registry["gateCeiling"] == "DESIGN_APPROVED")
    disclosure = registry["disclosure"]
    disclosure_ok = (disclosure["semantic-consumption"] == "NOT_MET" and
                     disclosure["gate-injection-tests"] == "INCONCLUSIVE" and
                     disclosure["CQ_R_15"] == "NOT_EVALUATED" and
                     disclosure["owner_activated"] == "BLOCKED" and
                     disclosure["production_ready"] == "NO")
    print(f"PIN_SHA256={registry['consumerPinRebinding']['pinSha256']}")
    print(f"PINS_CONSISTENT={pin_ok}")
    print(f"SCHEMA_UNINVENTED_FIELDS={schema_ok}")
    print(f"DUAL_PIN_GATE_CLEAN={gate_clean}")
    print(f"REGISTRATION_CONSISTENT={registration_ok}")
    print(f"DISCLOSURE_UNCHANGED={disclosure_ok}")
    ok = pin_ok and schema_ok and gate_clean and registration_ok and disclosure_ok
    print(f"EFFECTIVITY_VERIFY={'PASS' if ok else 'FAIL'}")
    print(f"W20-effectivity-verify: {'PASS' if ok else 'FAIL'} (授权范围内登记；不代签、不解锁 owner_activated、不宣称生产就绪)")
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
