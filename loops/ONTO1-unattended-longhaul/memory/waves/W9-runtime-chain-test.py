#!/usr/bin/env python3
"""W9 ITER 红测：运行时语义查询装配、JUnit 红绿证据与红线不变式。"""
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
JUNIT_TEST = ROOT / "apps/api/src/test/java/com/gien/gits/api/config/SemanticQueryConfigTest.java"
CONFIG = ROOT / "apps/api/src/main/java/com/gien/gits/api/config/SemanticQueryConfig.java"
QUERIES = ["SQ-CUSTOMER-RELATIONSHIP", "SQ-RELATED-LEGAL-ENTITIES", "SQ-KYC-GAPS",
           "SQ-OPEN-COMMITMENTS", "SQ-ACTIVE-PRODUCT-VERSIONS"]
VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    expect("W9 PLAN 已落盘", "预期红测" in (WAVES / "W9-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W9-PLAN.md").is_file() else False, "W9-PLAN.md")
    expect("JUnit 合同测试已落", JUNIT_TEST.is_file(), str(JUNIT_TEST))
    if JUNIT_TEST.is_file():
        text = JUNIT_TEST.read_text(encoding="utf-8")
        expect("测试引用待装配配置类", "SemanticQueryConfig.class" in text, "SemanticQueryConfigTest.java")
        expect("测试覆盖 5 条声明查询", all(q in text for q in QUERIES), "SemanticQueryConfigTest.java")
        expect("测试含 fail-closed 负例", "DENY_CODE" in text and "SQ-NOT-REGISTERED" in text,
               "SemanticQueryConfigTest.java")
    expect("生产装配配置类存在", CONFIG.is_file(), str(CONFIG))
    if CONFIG.is_file():
        text = CONFIG.read_text(encoding="utf-8")
        for marker, label in (("@Configuration", "配置类含 @Configuration"),
                              ("@Bean", "配置类含 @Bean"),
                              ("SemanticQueryPort", "装配返回 Port 接口"),
                              ("FailClosedSemanticQueryGuard", "装配实现为既有守卫"),
                              ("RegisteredSemanticQueryCatalog", "装配注入既有登记目录")):
            expect(label, marker in text, "SemanticQueryConfig.java")
        expect("装配不新造 Port 接口", "interface SemanticQueryPort" not in text, "SemanticQueryConfig.java")

    red = sorted(EVID.glob("W9-ITER-red-junit-*.log"))
    expect("JUnit TDD 红测留证", bool(red), "evidence/W9-ITER-red-junit-*.log")
    if red:
        expect("红测为非零退出（编译/测试失败）",
               "EXIT_CODE=0" not in red[0].read_text(encoding="utf-8")[-200:], red[0].name)
    green = sorted(EVID.glob("W9-ITER-green-junit-*.log"))
    expect("JUnit 复跑绿留证", bool(green), "evidence/W9-ITER-green-junit-*.log")
    if green:
        body = green[-1].read_text(encoding="utf-8")
        expect("JUnit 绿且 exit=0", "EXIT_CODE=0" in body and "BUILD SUCCESS" in body, green[-1].name)
        expect("JUnit 两项测试无失败", "Tests run: 2, Failures: 0" in body, green[-1].name)

    check_logs = sorted(EVID.glob("W9-check-*.log"))
    expect("W9 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W9-check-*.log")
    red_logs = sorted(EVID.glob("W9-ITER-red-runtime-*.log"))
    expect("W9 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W9-ITER-red-runtime-*.log")
    expect("W9 红测先登记 FAILURES.md",
           "W9-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"), "FAILURES.md")

    loop_spec = json.loads((LOOP / "LOOP.yaml").read_text(encoding="utf-8"))
    scope = loop_spec["scope"]["include"]
    for entry in ("modules/semantic-runtime/**", "apps/api/**", "adapters/**"):
        expect(f"scope 含 {entry}", entry in scope, "LOOP.yaml.scope.include")
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    expect("合同注册表未因实现被私改",
           {c["id"] for c in index["contracts"]} >= {
               "CTR-ONTO1-ABOX-001", "CTR-ONTO1-LAYERS-001", "CTR-ONTO1-SKOS-001",
               "CTR-ONTO1-SHACL-001", "CTR-ONTO1-PROJECTION-001"}, "CONTRACT_INDEX.yaml")
    manifest = json.loads((ROOT / "generated/manifest.json").read_text(encoding="utf-8"))
    expect("归一化制品哈希与 manifest 一致",
           manifest.get("generated_hashes", {}).get("ontology/l1-abox-projection.schema.json")
           == hashlib.sha256((ROOT / "generated/ontology/l1-abox-projection.schema.json")
                             .read_bytes()).hexdigest(), "manifest.generated_hashes")
    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("qa_actor 为空或经授权的独立智能体", state.get("qa_actor") in (None, "independent-qa-agent"), "STATE.json.qa_actor")
    expect("Loop 状态合法且未阻塞",
           state.get("status") in {"in_progress", "ready_for_independent_qa", "qa_pass"} and state.get("blocked") is False, "STATE.json")
    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    expect("QA_PASS 仅由独立智能体记录", (evidence.get("independent_qa", {}).get("status") != "pass" or evidence.get("independent_qa", {}).get("actor") == "independent-qa-agent"), "EVIDENCE.json")
    receipt = json.loads((LOOP / "memory/authorization-receipt.CANDIDATE.json").read_text(encoding="utf-8"))
    expect("人类签名字段仍为空", receipt.get("signedBy") is None, "authorization-receipt.signedBy")
    old = json.loads(OLD_LOOP.read_text(encoding="utf-8"))
    expect("gate_state.current 为历史态或 A-09 上限", old["gate_state"]["current"] in {"RETURN_TO_HLD", "DESIGN_APPROVED"},
           "ontology-split/LOOP.yaml:19")
    expect("agent_must_not 原文保留", '"充当独立 QA"' in OLD_LOOP.read_text(encoding="utf-8"),
           "ontology-split/LOOP.yaml:70-76")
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
    print(f"W9-runtime-chain-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
