#!/usr/bin/env python3
"""W13 ITER 红测：运行时 A-Box 加载/计数/形状验证链与红线不变式。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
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
JUNIT = ROOT / "adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1L1AboxRuntimeLoadingTest.java"
OBS = ROOT / "evidence/gk-ke-semantic-consumption/observations.json"
SHAPE_SHA256 = "071c066b215e990e328a01a3cbb74c24e9daedc34db3730c2a0a65bb9046dbab"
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

    expect("W13 PLAN 已落盘", "预期红测" in (WAVES / "W13-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W13-PLAN.md").is_file() else False, "W13-PLAN.md")

    expect("W12 权威形状源哈希未变", sha256(SHAPE) == SHAPE_SHA256,
           "l1-abox-authority.shacl.ttl")
    expect("形状哈希仍与 manifest 一致",
           json.loads(MANIFEST.read_text(encoding="utf-8"))
           .get("source_hashes", {}).get("CTR-ONTO1-SHACL-001") == SHAPE_SHA256,
           "generated/manifest.json")

    expect("运行时加载测试已落", JUNIT.is_file(), str(JUNIT.relative_to(ROOT)))
    if JUNIT.is_file():
        text = JUNIT.read_text(encoding="utf-8")
        for marker, label in (("JenaOntologyAdapter", "复用既有 OntologyPort 适配器"),
                              ("JenaSemanticRepositoryAdapter", "复用既有形状验证适配器"),
                              ("ABOX_INDIVIDUAL_COUNT", "个体计数可机读留证"),
                              ("CODE_MISSING", "fail-closed 缺失态"),
                              ("CODE_MALFORMED", "fail-closed 畸形态"),
                              ("ONTOLOGY_AUTHORITY_LEVEL_INVALID", "W12 具名码可见性联动")):
            expect(label, marker in text, "Onto1L1AboxRuntimeLoadingTest.java")

    green_j = sorted(EVID.glob("W13-ITER-green-junit-*.log"))
    expect("JUnit 复跑绿留证", bool(green_j), "evidence/W13-ITER-green-junit-*.log")
    if green_j:
        body = green_j[-1].read_text(encoding="utf-8")
        expect("JUnit 绿且 exit=0",
               "EXIT_CODE=0" in body and "BUILD SUCCESS" in body and "Failures: 0" in body,
               green_j[-1].name)
        counts = [int(n) for n in re.findall(r"ABOX_INDIVIDUAL_COUNT=(\d+)", body)]
        expect("候选数据图个体数 >0 已留证", bool(counts) and all(n > 0 for n in counts),
               green_j[-1].name)

    check_logs = sorted(EVID.glob("W13-check-*.log"))
    expect("W13 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W13-check-*.log")
    red_logs = sorted(EVID.glob("W13-ITER-red-runtime-*.log"))
    expect("W13 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W13-ITER-red-runtime-*.log")
    expect("W13 红测先登记 FAILURES.md", "W13-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    green_logs = sorted(EVID.glob("W13-ITER-green-runtime-*.log"))
    # 存在性断言：EXIT_CODE 由命令执行完毕后追加，避免自引用悖论。
    expect("W13 波次复跑留证存在", bool(green_logs), "evidence/W13-ITER-green-runtime-*.log")

    table = WAVES / "W13-RUNTIME-ABOX-TABLE.md"
    expect("运行时 A-Box 证据载体表已落", table.is_file(), "W13-RUNTIME-ABOX-TABLE.md")
    if table.is_file():
        body = table.read_text(encoding="utf-8")
        expect("载体表声明不代替独立 QA 判定", "不代替独立 QA 判定" in body,
               "W13-RUNTIME-ABOX-TABLE.md")
        expect("载体表如实披露生产运行时个体仍 0", "运行时 A-Box 个体仍为 0" in body,
               "W13-RUNTIME-ABOX-TABLE.md")
        for token in ("NOT_EVALUATED", "INCONCLUSIVE", "NOT_EFFECTIVE"):
            expect(f"载体表如实披露 {token}", token in body, "W13-RUNTIME-ABOX-TABLE.md")

    index_text = INDEX.read_text(encoding="utf-8")
    expect("五个 ONTO1 合同在册",
           all(f'"CTR-ONTO1-{c}-001"' in index_text for c in
               ("ABOX", "LAYERS", "SKOS", "SHACL", "PROJECTION")), "CONTRACT_INDEX.yaml")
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
    print(f"W13-runtime-abox-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
