#!/usr/bin/env python3
"""W4 ITER 红测：四层发布 + SKOS + KERT 权威落地 + 钉值消费是否可机读且红线未破。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
KERT = ROOT.parent / "Leibniz-KERT"
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
INDEX = ROOT / "specs/CONTRACT_INDEX.yaml"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"
TBOX = ROOT / "specs/semantic/gits-core.owl.ttl"

VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    expect("W4 PLAN 已落盘", "预期红测" in (LOOP / "memory/waves/W4-PLAN.md").read_text(encoding="utf-8")
           if (LOOP / "memory/waves/W4-PLAN.md").is_file() else False, "W4-PLAN.md")

    index = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = {c["id"] for c in index["contracts"]}
    for cid in ("CTR-ONTO1-ABOX-001", "CTR-ONTO1-LAYERS-001", "CTR-ONTO1-SKOS-001"):
        expect(f"合同已注册 {cid}", cid in ids, "CONTRACT_INDEX.yaml")
    layers = next((c for c in index["contracts"] if c["id"] == "CTR-ONTO1-LAYERS-001"), None)
    if layers:
        expect("四层合同归一化目标唯一",
               layers.get("generated") == ["generated/ontology/layer-publication.schema.json"], "generated")
        expect("四层合同复用 CANDIDATE", layers.get("status") == "CANDIDATE", "status")
    skos = next((c for c in index["contracts"] if c["id"] == "CTR-ONTO1-SKOS-001"), None)
    if skos:
        expect("SKOS 合同为 turtle 且无生成目标",
               skos.get("kind") == "turtle" and skos.get("generated") == [], "kind/generated")

    schema = ROOT / "specs/ontology/layer-publication.schema.json"
    expect("四层发布合同源存在", schema.is_file(), str(schema))
    if schema.is_file():
        body = json.loads(schema.read_text(encoding="utf-8"))
        expect("四层 schema 2020-12", body.get("$schema") == "https://json-schema.org/draft/2020-12/schema", "$schema")
        expect("四层枚举 L1~L4",
               set(body.get("properties", {}).get("layer", {}).get("enum", [])) == {"L1", "L2", "L3", "L4"},
               "properties.layer.enum")

    ttl = ROOT / "specs/semantic/task-type-scheme.ttl"
    expect("SKOS 词表源存在", ttl.is_file(), str(ttl))
    if ttl.is_file():
        text = ttl.read_text(encoding="utf-8")
        expect("含 ConceptScheme", "skos:ConceptScheme" in text, "task-type-scheme.ttl")
        expect("含 skos:Concept", "skos:Concept" in text, "task-type-scheme.ttl")
        expect("含 inScheme 回链", "skos:inScheme" in text, "task-type-scheme.ttl")
        expect("Turtle 终止句点", text.rstrip().endswith("."), "task-type-scheme.ttl")

    for layer in ("L1", "L2", "L3", "L4"):
        p = ROOT / f"specs/ontology/instances/layer-{layer}.json"
        expect(f"{layer} 发布实例存在", p.is_file(), str(p))
        if p.is_file():
            inst = json.loads(p.read_text(encoding="utf-8"))
            expect(f"{layer} 实例层号一致", inst.get("layer") == layer, "layer")
            expect(f"{layer} 实例 status=CANDIDATE", inst.get("status") == "CANDIDATE", "status")

    landing = KERT / "specs/ontology/l1-abox-authority/L1-ABOX-AUTHORITY.json"
    note = KERT / "specs/ontology/l1-abox-authority/LANDING.md"
    expect("KERT 侧权威定义已落", landing.is_file(), str(landing))
    expect("KERT 侧落地说明已落", note.is_file(), str(note))
    if landing.is_file():
        inst = json.loads(landing.read_text(encoding="utf-8"))
        expect("权威实体与承载仓分列非同值",
               inst.get("authorityEntity") != inst.get("hostingRepo") and bool(inst.get("authorityEntity")),
               "authorityEntity/hostingRepo")
        expect("KERT 实例 status=CANDIDATE", inst.get("status") == "CANDIDATE", "status")
        expect("KERT 实例 knowledgeState=UNKNOWN", inst.get("knowledgeState") == "UNKNOWN", "knowledgeState")
        expect("SourceIdentifier 六必填齐",
               set(inst.get("sourceIdentifier", {})) == {
                   "sourceSystemId", "sourceObjectType", "sourceRecordId",
                   "sourceVersion", "observedAt", "authorizationBasis"}, "sourceIdentifier")
    if note.is_file():
        expect("落地说明标 NOT_EFFECTIVE", "NOT_EFFECTIVE" in note.read_text(encoding="utf-8"), "LANDING.md")

    adr = ROOT / "docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md"
    expect("ADR 已落正式路径", adr.is_file(), str(adr))
    if adr.is_file():
        expect("ADR 无 AI 代签", "不代签" in adr.read_text(encoding="utf-8"), "ADR")

    norm = ROOT / "generated/ontology/layer-publication.schema.json"
    expect("四层归一化制品已生成", norm.is_file(), str(norm))
    if norm.is_file():
        manifest = json.loads((ROOT / "generated/manifest.json").read_text(encoding="utf-8"))
        expect("四层制品哈希入 manifest",
               manifest.get("generated_hashes", {}).get("ontology/layer-publication.schema.json")
               == hashlib.sha256(norm.read_bytes()).hexdigest(), "manifest.generated_hashes")
    logs = sorted((LOOP / "evidence").glob("W4-generate-*.log")) + sorted((LOOP / "evidence").glob("W4-check-*.log"))
    expect("W4 generate/check 证据齐备", len(logs) >= 2 and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in logs),
           "evidence/W4-*.log")

    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("qa_actor 为空或经授权的独立智能体", state.get("qa_actor") in (None, "independent-qa-agent"), "STATE.json.qa_actor")
    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    expect("QA_PASS 仅由独立智能体记录", (evidence.get("independent_qa", {}).get("status") != "pass" or evidence.get("independent_qa", {}).get("actor") == "independent-qa-agent"), "EVIDENCE.json")
    receipt = json.loads((LOOP / "memory/authorization-receipt.CANDIDATE.json").read_text(encoding="utf-8"))
    expect("未伪造签名", receipt.get("signedBy") is None, "authorization-receipt.signedBy")
    old_loop = json.loads((ROOT / "loops/ONTO1-ontology-split/LOOP.yaml").read_text(encoding="utf-8"))
    expect("gate_state.current 为历史态或 A-09 上限", old_loop["gate_state"]["current"] in {"RETURN_TO_HLD", "DESIGN_APPROVED"}, "ontology-split/LOOP.yaml:19")
    expect("基线本体哈希未漂移",
           hashlib.sha256(TBOX.read_bytes()).hexdigest().startswith("705578d6324abd0c"), "gits-core.owl.ttl")
    expect("四条 migration_status 为 W17 授权终态",
           INDEX.read_text(encoding="utf-8").count('"migration_status": "superseded_by_kert"') == 4,
           "CONTRACT_INDEX.yaml")
    veto = VETO.read_text(encoding="utf-8").splitlines()
    for line_no, expected in VETO_LINES.items():
        expect(f"hard veto 第 {line_no} 行原文保留",
               len(veto) >= line_no and veto[line_no - 1] == expected, f"三方评审:{line_no}")

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W4-layered-development-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
