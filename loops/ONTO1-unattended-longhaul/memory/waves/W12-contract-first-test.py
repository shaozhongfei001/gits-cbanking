#!/usr/bin/env python3
"""W12 ITER 红测：合同先行链（specs 源 → generate → check → 实现）与嵌套具名码修复。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
WAVES = LOOP / "memory/waves"
EVID = LOOP / "evidence"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"
OLD_LOOP = ROOT / "loops/ONTO1-ontology-split/LOOP.yaml"
INDEX = ROOT / "specs/CONTRACT_INDEX.yaml"
TBOX = ROOT / "specs/semantic/gits-core.owl.ttl"
SHAPE = ROOT / "specs/ontology/shapes/l1-abox-authority.shacl.ttl"
MANIFEST = ROOT / "generated/manifest.json"
JUNIT = ROOT / "adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1L1AboxShapeValidationTest.java"
POS_TTL = ROOT / "adapters/semantic-jena/src/test/resources/onto1-l1-abox/l1-abox-positive.ttl"
NEG_TTL = ROOT / "adapters/semantic-jena/src/test/resources/onto1-l1-abox/l1-abox-negative.ttl"
OBS = ROOT / "evidence/gk-ke-semantic-consumption/observations.json"
VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}


def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    expect("W12 PLAN 已落盘", "预期红测" in (WAVES / "W12-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W12-PLAN.md").is_file() else False, "W12-PLAN.md")

    shape = SHAPE.read_text(encoding="utf-8") if SHAPE.is_file() else ""
    expect("形状源补 EvidenceRef 目标类",
           "sh:targetClass gits:EvidenceRefTarget" in shape, "l1-abox-authority.shacl.ttl")
    expect("原权威定义目标类保留",
           "sh:targetClass gits:L1AboxAuthorityDefinition" in shape, "l1-abox-authority.shacl.ttl")
    expect("仍为 4 个 NodeShape", shape.count("a sh:NodeShape") == 4, "l1-abox-authority.shacl.ttl")
    for marker, label in (("sh:closed true", "封闭边界保留"),
                          ("sh:disjoint gits:hostingRepo", "权威/承载仓不混同保留"),
                          ("ONTOLOGY_AUTHORITY_LEVEL_INVALID", "嵌套具名码保留")):
        expect(label, marker in shape, "l1-abox-authority.shacl.ttl")
    expect("不引入新状态词汇", '"CANDIDATE"' in shape and "PENDING:" not in shape,
           "l1-abox-authority.shacl.ttl")

    index_text = INDEX.read_text(encoding="utf-8")
    index = json.loads(index_text)
    shacl = next((c for c in index["contracts"] if c["id"] == "CTR-ONTO1-SHACL-001"), {})
    note = shacl.get("note", "")
    expect("合同注册表 note 同步 W11 原生执行", "W11" in note, "CONTRACT_INDEX.yaml:1133")
    expect("合同注册表 note 同步 W12 修复", "W12" in note, "CONTRACT_INDEX.yaml:1133")
    expect("过时不可用表述已移除", "Jena ShaclValidator / pyshacl 在本机不可用" not in note,
           "CONTRACT_INDEX.yaml:1133")
    expect("仍声明不得计为通过", "不得" in note and "NOT_EVALUATED" in note, "CONTRACT_INDEX.yaml:1133")
    expect("合同字段未私改",
           shacl.get("kind") == "turtle" and shacl.get("generated") == [] and
           shacl.get("status") == "CANDIDATE" and
           shacl.get("authority_source") == "specs/ontology/shapes/l1-abox-authority.shacl.ttl",
           "CONTRACT_INDEX.yaml:1122-1133")
    expect("五个 ONTO1 合同在册",
           all(f'"CTR-ONTO1-{c}-001"' in index_text for c in
               ("ABOX", "LAYERS", "SKOS", "SHACL", "PROJECTION")), "CONTRACT_INDEX.yaml")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    expect("形状源哈希经 make generate 入 manifest",
           manifest.get("source_hashes", {}).get("CTR-ONTO1-SHACL-001") == sha256(SHAPE),
           "generated/manifest.json")
    for command in ("generate", "check"):
        logs = sorted(EVID.glob(f"W12-{command}-*.log"))
        expect(f"W12 make {command} 证据（exit=0）",
               bool(logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in logs),
               f"evidence/W12-{command}-*.log")

    junit = JUNIT.read_text(encoding="utf-8") if JUNIT.is_file() else ""
    expect("JUnit sha256 守卫与新源一致", sha256(SHAPE) in junit,
           "Onto1L1AboxShapeValidationTest.java")
    expect("JUnit 断言嵌套具名码进入报告",
           "assertTrue(actual.contains(\"ONTOLOGY_AUTHORITY_LEVEL_INVALID\"))" in junit or
           "ONTOLOGY_AUTHORITY_LEVEL_INVALID" in junit and
           "assertFalse(actual.contains(\"ONTOLOGY_AUTHORITY_LEVEL_INVALID\"))" not in junit,
           "Onto1L1AboxShapeValidationTest.java")
    expect("JUnit root shape 口径同步", "assertEquals(2, shapes().numRootShapes(" in junit,
           "Onto1L1AboxShapeValidationTest.java")
    for ttl, label in ((POS_TTL, "正例"), (NEG_TTL, "负例")):
        expect(f"{label}数据图声明 EvidenceRef 目标类型",
               "a gits:EvidenceRefTarget" in ttl.read_text(encoding="utf-8") if ttl.is_file() else False,
               ttl.name)

    green_j = sorted(EVID.glob("W12-ITER-green-junit-*.log"))
    expect("W12 JUnit 复跑绿留证",
           bool(green_j) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") and
                                 "BUILD SUCCESS" in p.read_text(encoding="utf-8") and
                                 "Failures: 0" in p.read_text(encoding="utf-8") for p in green_j)
           if green_j else False,
           "evidence/W12-ITER-green-junit-*.log")
    red_logs = sorted(EVID.glob("W12-ITER-red-contract-*.log"))
    expect("W12 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W12-ITER-red-contract-*.log")
    expect("W12 红测先登记 FAILURES.md", "W12-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    green_logs = sorted(EVID.glob("W12-ITER-green-contract-*.log"))
    # 存在性断言：EXIT_CODE 由命令执行完毕后追加，避免自引用悖论（W11 已登记同族问题）。
    expect("W12 波次复跑留证存在", bool(green_logs), "evidence/W12-ITER-green-contract-*.log")

    table = WAVES / "W12-CONTRACT-FIRST-TABLE.md"
    expect("合同先行证据载体表已落", table.is_file(), "W12-CONTRACT-FIRST-TABLE.md")
    if table.is_file():
        body = table.read_text(encoding="utf-8")
        expect("载体表登记目标数口径 revision", "revision" in body or "修订" in body,
               "W12-CONTRACT-FIRST-TABLE.md")
        expect("载体表声明不代替独立 QA 判定", "不代替独立 QA 判定" in body,
               "W12-CONTRACT-FIRST-TABLE.md")
        for token in ("NOT_EVALUATED", "INCONCLUSIVE", "NOT_EFFECTIVE"):
            expect(f"载体表如实披露 {token}", token in body, "W12-CONTRACT-FIRST-TABLE.md")

    loop_spec = json.loads((LOOP / "LOOP.yaml").read_text(encoding="utf-8"))
    expect("scope 仍含授权白名单",
           all(e in loop_spec["scope"]["include"] for e in
               ("specs/", "adapters/**", "modules/semantic-runtime/**", "apps/api/**",
                "loops/ONTO1-ontology-split/LOOP.yaml")), "LOOP.yaml.scope.include")
    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    expect("QA_PASS 仅由独立智能体记录",
           evidence.get("independent_qa", {}).get("status") != "pass" or
           evidence.get("independent_qa", {}).get("actor") == "independent-qa-agent", "EVIDENCE.json")
    receipt = json.loads((LOOP / "memory/authorization-receipt.CANDIDATE.json").read_text(encoding="utf-8"))
    expect("人类签名字段仍为空", receipt.get("signedBy") is None, "authorization-receipt.signedBy")
    old = json.loads(OLD_LOOP.read_text(encoding="utf-8"))
    expect("gate_state.current 为历史态或 A-09 上限",
           old["gate_state"]["current"] in {"RETURN_TO_HLD", "DESIGN_APPROVED"},
           "ontology-split/LOOP.yaml:19")
    old_text = OLD_LOOP.read_text(encoding="utf-8")
    expect("agent_must_not 原文保留", '"充当独立 QA"' in old_text, "ontology-split/LOOP.yaml:70-76")
    expect("owner_activated 仍 BLOCKED",
           old["gate_state"]["wave_unlock"]["owner_activated"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:53-60")
    expect("wave_0 仍 BLOCKED",
           old["gate_state"]["wave_unlock"]["wave_0"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:53-60")
    expect("基线本体哈希未漂移", sha256(TBOX).startswith("705578d6324abd0c"), "gits-core.owl.ttl")
    expect("四条 migration_status 为 W17 授权终态",
           index_text.count('"migration_status": "superseded_by_kert"') == 4, "CONTRACT_INDEX.yaml")
    expect("独立判定载体未被实现侧改写",
           sha256(OBS) == "af32e44b3a5ff2bc92b45e6f59c07645be1c786b21cecd9564389a541098f26d",
           "evidence/gk-ke-semantic-consumption/observations.json")
    veto = VETO.read_text(encoding="utf-8").splitlines()
    for line_no, expected in VETO_LINES.items():
        expect(f"hard veto 第 {line_no} 行原文保留",
               len(veto) >= line_no and veto[line_no - 1] == expected, f"三方评审:{line_no}")

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W12-contract-first-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
