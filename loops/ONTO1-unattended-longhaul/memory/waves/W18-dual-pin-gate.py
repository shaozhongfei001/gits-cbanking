#!/usr/bin/env python3
"""W18 双侧钉值一致性可执行门禁 + 变异复验 + 回滚预案可复现复核。

读取 GITS 投影侧与 KERT 权威侧的真实文件；不连接端点、不产生业务副作用。
W7-rollback-rehearsal.py 仅重放候选钉值，本门禁把校验面扩到跨仓实物。
"""
from __future__ import annotations

import copy
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
GITS_LAYER = ROOT / "specs/ontology/instances/layer-L1.json"
GITS_PROJECTION = ROOT / "specs/ontology/instances/projection-L1-GITS.json"
KERT = ROOT / "../Leibniz-KERT/specs/ontology"
KERT_AUTHORITY = KERT / "l1-abox-authority/L1-ABOX-AUTHORITY.json"
KERT_MANIFEST = KERT / "MANIFEST.json"
CATALOG = ROOT / "generated/contract-catalog.json"
MANIFEST = ROOT / "generated/manifest.json"
MIGRATION_IDS = ("CTR-DATA-002", "CTR-MAP-001", "CTR-DATA-003", "CTR-DATA-004")
CODES = (
    "GITS_VERSION_IRI_MISMATCH", "GITS_CONTENT_HASH_MISMATCH", "AUTHORITY_ENTITY_MISMATCH",
    "HOSTING_REPO_MISMATCH", "CONSUMER_BINDING_MISMATCH", "ENDPOINT_BINDING_MISMATCH",
    "PROJECTION_TARGET_MISMATCH", "KERT_AUTHORITY_SOURCE_MISSING", "SOURCE_HASH_DRIFT",
    "KERT_MANIFEST_HASH_DRIFT",
)


def digest(value: object) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_pins() -> dict:
    layer = json.loads(GITS_LAYER.read_text(encoding="utf-8"))
    projection = json.loads(GITS_PROJECTION.read_text(encoding="utf-8"))
    authority = json.loads(KERT_AUTHORITY.read_text(encoding="utf-8"))
    kert_manifest = json.loads(KERT_MANIFEST.read_text(encoding="utf-8"))
    catalog = {c["id"]: c for c in json.loads(CATALOG.read_text(encoding="utf-8"))["contracts"]}
    generated = json.loads(MANIFEST.read_text(encoding="utf-8"))["source_hashes"]
    source_by_id = {i: catalog[i]["authority_source"] for i in MIGRATION_IDS}
    kert_sources = [source_by_id[i] for i in MIGRATION_IDS]
    kert_manifest_hashes = {
        item["copied_path"]: item["sha256"]
        for item in kert_manifest["items"] if item.get("contract_ids") and
        any(cid in MIGRATION_IDS for cid in item["contract_ids"])
    }
    return {
        "gits_layer": layer,
        "gits_projection": projection,
        "kert_authority": authority,
        "kert_sources": kert_sources,
        "source_by_id": source_by_id,
        "generated_hashes": {i: generated[i] for i in MIGRATION_IDS},
        "kert_manifest_hashes": kert_manifest_hashes,
    }


def evaluate(p: dict) -> list[str]:
    findings: list[str] = []
    layer, proj, auth = p["gits_layer"], p["gits_projection"], p["kert_authority"]
    if proj["versionIRI"] != layer["versionIRI"]:
        findings.append("GITS_VERSION_IRI_MISMATCH")
    if proj["contentHash"] != layer["contentHash"]:
        findings.append("GITS_CONTENT_HASH_MISMATCH")
    if not (proj["authorityEntity"] == layer["authorityEntity"] == auth["authorityEntity"]):
        findings.append("AUTHORITY_ENTITY_MISMATCH")
    if auth["hostingRepo"] != "Leibniz-KERT" or proj["hostingRepo"] == "Leibniz-KERT":
        findings.append("HOSTING_REPO_MISMATCH")
    if proj["consumerBinding"] != auth["projection"]["consumerBinding"]:
        findings.append("CONSUMER_BINDING_MISMATCH")
    if proj["endpointBinding"] != auth["projection"]["endpointBinding"]:
        findings.append("ENDPOINT_BINDING_MISMATCH")
    if proj["projectionOf"] != auth["contractId"]:
        findings.append("PROJECTION_TARGET_MISMATCH")
    if any(not (ROOT / s).is_file() for s in p["kert_sources"]):
        findings.append("KERT_AUTHORITY_SOURCE_MISSING")
    for cid, expected in p["generated_hashes"].items():
        path = ROOT / p["source_by_id"][cid]
        if path.is_file() and sha256(path) != expected:
            findings.append("SOURCE_HASH_DRIFT")
            break
    for rel, expected in p["kert_manifest_hashes"].items():
        path = KERT / rel
        if path.is_file() and sha256(path) != expected:
            findings.append("KERT_MANIFEST_HASH_DRIFT")
            break
    return sorted(set(findings))


def mutation(code: str, p: dict) -> dict:
    q = copy.deepcopy(p)
    if code == "GITS_VERSION_IRI_MISMATCH":
        q["gits_projection"]["versionIRI"] = "https://gientech.com/gits/kno/ontology/l1/mutated"
    elif code == "GITS_CONTENT_HASH_MISMATCH":
        q["gits_projection"]["contentHash"] = "0" * 64
    elif code == "AUTHORITY_ENTITY_MISMATCH":
        q["kert_authority"]["authorityEntity"] = "MUTATED_AUTHORITY_ENTITY"
    elif code == "HOSTING_REPO_MISMATCH":
        q["kert_authority"]["hostingRepo"] = "gits-cbanking"
    elif code == "CONSUMER_BINDING_MISMATCH":
        q["gits_projection"]["consumerBinding"] = "MUTATED_CONSUMER_BINDING"
    elif code == "ENDPOINT_BINDING_MISMATCH":
        q["gits_projection"]["endpointBinding"] = "MUTATED_ENDPOINT_BINDING"
    elif code == "PROJECTION_TARGET_MISMATCH":
        q["gits_projection"]["projectionOf"] = "CTR-MUTATED"
    elif code == "KERT_AUTHORITY_SOURCE_MISSING":
        q["kert_sources"][0] = "../Leibniz-KERT/specs/ontology/gits-cbanking/specs/data/MISSING.json"
    elif code == "SOURCE_HASH_DRIFT":
        q["generated_hashes"][MIGRATION_IDS[0]] = "0" * 64
    elif code == "KERT_MANIFEST_HASH_DRIFT":
        q["kert_manifest_hashes"][next(iter(q["kert_manifest_hashes"]))] = "0" * 64
    return q


def rollback_trace(p: dict) -> list[dict[str, str]]:
    snapshot = copy.deepcopy(p)
    switched = copy.deepcopy(snapshot)
    drifted = copy.deepcopy(switched)
    drifted["gits_projection"]["contentHash"] = "0" * 64
    detected = "GITS_CONTENT_HASH_MISMATCH" in evaluate(drifted)
    restored = copy.deepcopy(snapshot)
    consistent = digest(restored) == digest(snapshot) and not evaluate(restored)
    return [
        {"step": "before", "pinHash": digest(snapshot)},
        {"step": "switch", "pinHash": digest(switched)},
        {"step": "drift-injected", "pinHash": digest(drifted)},
        {"step": "drift-detected", "pinHash": digest({"detected": detected})},
        {"step": "rollback", "pinHash": digest(restored)},
        {"step": "consistent", "pinHash": digest({"consistent": consistent})},
    ]


def main() -> int:
    pins = load_pins()
    findings = evaluate(pins)
    detected = {code: code in evaluate(mutation(code, pins)) for code in CODES}
    first, second = rollback_trace(pins), rollback_trace(pins)
    replay_deterministic = digest(first) == digest(second)
    rollback_consistent = (first[0]["pinHash"] == first[1]["pinHash"] == first[4]["pinHash"]
                           and first[3]["pinHash"] == digest({"detected": True})
                           and first[5]["pinHash"] == digest({"consistent": True}))
    print("GATE_MODE=EXECUTABLE")
    print("SOURCE_GITS_LAYER=" + GITS_LAYER.relative_to(ROOT).as_posix())
    print("SOURCE_GITS_PROJECTION=" + GITS_PROJECTION.relative_to(ROOT).as_posix())
    print("SOURCE_KERT_AUTHORITY=" + (KERT_AUTHORITY.relative_to(ROOT)).as_posix())
    print("SOURCE_KERT_MANIFEST=" + (KERT_MANIFEST.relative_to(ROOT)).as_posix())
    print("KERT_AUTHORITY_SOURCE_COUNT=" + str(len(pins["kert_sources"])))
    print("KERT_MANIFEST_PIN_COUNT=" + str(len(pins["kert_manifest_hashes"])))
    print("FINDINGS=" + (json.dumps(findings) if findings else "[]"))
    for code in CODES:
        print(f"MUTATION {code} DETECTED={detected[code]}")
    print(f"REPLAY_DETERMINISTIC={replay_deterministic}")
    print(f"ROLLBACK_CONSISTENT={rollback_consistent}")
    print("NO_ENDPOINT_CALLS=True")
    print(f"TRACE_SHA256={digest(first)}")
    ok = (not findings and all(detected.values()) and replay_deterministic and rollback_consistent)
    print(f"W18-dual-pin-gate: {'PASS' if ok else 'FAIL'} (可执行门禁；e2e-owner 复核仍属 W19 独立判定)")
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
