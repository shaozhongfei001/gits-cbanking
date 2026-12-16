#!/usr/bin/env python3
"""W10 ITER 红测：独立智能体判定、qa_attest 回执、Baton 交接、门禁提升与红线不变式。"""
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
REPORT = EVID / "INDEPENDENT-QA-AGENT-REPORT.md"
DECISION = WAVES / "W10-INDEPENDENT-AGENT-DECISION.md"
RECEIPT = LOOP / "memory/authorization-receipt.CANDIDATE.json"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"
OLD_LOOP = ROOT / "loops/ONTO1-ontology-split/LOOP.yaml"
INDEX = ROOT / "specs/CONTRACT_INDEX.yaml"
TBOX = ROOT / "specs/semantic/gits-core.owl.ttl"
ACTOR = "independent-qa-agent"
VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}
AGENT_MUST_NOT = ["代替 Owner 或委员会签署", "批准契约激活", "单人将候选资产提升为 ACTIVE",
                  "充当独立 QA", "将建议结论登记为正式权威事实"]


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    expect("W10 PLAN 已落盘", "预期红测" in (WAVES / "W10-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W10-PLAN.md").is_file() else False, "W10-PLAN.md")

    expect("独立智能体报告存在", REPORT.is_file(), str(REPORT))
    if REPORT.is_file():
        text = REPORT.read_text(encoding="utf-8")
        for marker, label in (
            ("INDEPENDENT_QA_AGENT_VERDICT=PASS", "报告给出独立判定 PASS"),
            (f"ACTOR={ACTOR}", "报告具名独立智能体角色"),
            ("SESSION=", "报告含独立会话标识"),
            ("semantic-consumption", "报告披露语义消费缺口"),
            ("gate-injection-tests", "报告披露 INCONCLUSIVE"),
            ("NOT_EVALUATED", "报告声明未判定项"),
            ("不得计为通过", "报告声明不得计为通过"),
            ("文件:行", "报告结论回源"),
        ):
            expect(label, marker in text, "INDEPENDENT-QA-AGENT-REPORT.md")

    expect("独立智能体判定记录存在", DECISION.is_file(), str(DECISION))
    if DECISION.is_file():
        text = DECISION.read_text(encoding="utf-8")
        for marker, label in (
            ("OWNER_OVERRIDE_20261216_SCOPE_QA", "记录引用点名授权"),
            (f"ACTOR={ACTOR}", "记录具名独立智能体"),
            ("AGENT_ISSUED", "记录声明为智能体自身出具"),
            ("不冒充", "记录声明不冒充人类"),
            ("四 Owner", "记录覆盖四 Owner 事项"),
            ("gate_state.current", "记录覆盖门禁提升判定"),
            ("qa_attest.py", "记录引用机读回执通道"),
            ("NOT_EVALUATED", "记录保留未判定项"),
        ):
            expect(label, marker in text, "W10-INDEPENDENT-AGENT-DECISION.md")

    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    qa = evidence.get("independent_qa", {})
    expect("independent_qa=pass 已登记", qa.get("status") == "pass", "EVIDENCE.json.independent_qa")
    expect("回执 actor 为独立智能体", qa.get("actor") == ACTOR, "independent_qa.actor")
    expect("回执 session 非空", bool(qa.get("session")), "independent_qa.session")
    expect("回执证据文件指向独立报告",
           qa.get("evidence_file") == "loops/ONTO1-unattended-longhaul/evidence/INDEPENDENT-QA-AGENT-REPORT.md",
           "independent_qa.evidence_file")
    if REPORT.is_file():
        expect("回执证据哈希与报告一致",
               qa.get("evidence_sha256") == hashlib.sha256(REPORT.read_bytes()).hexdigest(),
               "independent_qa.evidence_sha256")
    expect("attested_at 非空", bool(qa.get("attested_at")), "independent_qa.attested_at")

    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("state=qa_pass", state.get("status") == "qa_pass", "STATE.json.status")
    expect("qa_actor 为独立智能体", state.get("qa_actor") == ACTOR, "STATE.json.qa_actor")
    expect("未阻塞", state.get("blocked") is False, "STATE.json.blocked")
    expect("qa_actor != implementation_actor",
           state.get("qa_actor") != state.get("implementation_actor"), "STATE.json")
    board = json.loads((LOOP / "memory/ROLE_BOARD.yaml").read_text(encoding="utf-8"))
    expect("Baton 交给独立角色", board["baton"].get("holder") == "independent_qa", "ROLE_BOARD.baton.holder")
    expect("独立智能体角色 active",
           board.get("roles", {}).get("independent_qa_agent", {}).get("status") == "active",
           "ROLE_BOARD.roles.independent_qa_agent")
    next_text = (LOOP / "memory/NEXT_SESSION.md").read_text(encoding="utf-8")
    match = re.search(r"\| \*\*holder\*\* \| `([^`]+)` \|", next_text)
    expect("NEXT_SESSION holder 与 Baton 一致", bool(match) and match.group(1) == "independent_qa",
           "NEXT_SESSION.md")

    attest_logs = sorted(EVID.glob("W10-qa-attest-*.log"))
    expect("qa_attest 执行留证", bool(attest_logs) and
           all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in attest_logs),
           "evidence/W10-qa-attest-*.log")
    old = json.loads(OLD_LOOP.read_text(encoding="utf-8"))
    expect("gate_state.current 按 A-09 上限提升", old["gate_state"]["current"] == "DESIGN_APPROVED",
           "ontology-split/LOOP.yaml:19")
    old_text = OLD_LOOP.read_text(encoding="utf-8")
    expect("no_premature_promotion 原文保留", "不得因自检通过" in old_text,
           "owner_final_resolution_20260921.no_premature_promotion")
    expect("owner_activated 仍 BLOCKED",
           '"owner_activated": "BLOCKED（实现 + 独立 QA + 全部必要 Owner 决议 + 激活签署）"'
           in old_text, "wave_unlock.owner_activated")
    expect("role_holders 未改为 Agent 正式持有",
           "不得改为 TL/AI/Agent 正式持有" in old_text, "owner_final_resolution_20260921.role_holders")
    for item in AGENT_MUST_NOT:
        expect(f"agent_must_not 原文保留「{item}」", f'"{item}"' in old_text,
               "ontology-split/LOOP.yaml:70-76")

    receipt = json.loads(RECEIPT.read_text(encoding="utf-8"))
    expect("人类签名字段仍为空（未代签）", receipt.get("signedBy") is None, "authorization-receipt.signedBy")
    expect("参会人姓名未伪造",
           all(a.get("name") is None for a in receipt.get("attendees", [])), "attendees[].name")
    expect("授权覆盖登记仍在", receipt.get("scope_qa_override_record", {}).get("marker")
           == "OWNER_OVERRIDE_20261216_SCOPE_QA", "scope_qa_override_record")
    veto = VETO.read_text(encoding="utf-8").splitlines()
    for line_no, expected in VETO_LINES.items():
        expect(f"hard veto 第 {line_no} 行原文保留",
               len(veto) >= line_no and veto[line_no - 1] == expected, f"三方评审:{line_no}")
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    expect("五个 ONTO1 合同仍在册",
           {c["id"] for c in index["contracts"]} >= {
               "CTR-ONTO1-ABOX-001", "CTR-ONTO1-LAYERS-001", "CTR-ONTO1-SKOS-001",
               "CTR-ONTO1-SHACL-001", "CTR-ONTO1-PROJECTION-001"}, "CONTRACT_INDEX.yaml")
    expect("四条 migration_status 为 W17 授权终态",
           INDEX.read_text(encoding="utf-8").count('"migration_status": "superseded_by_kert"') == 4,
           "CONTRACT_INDEX.yaml")
    expect("基线本体哈希未漂移",
           hashlib.sha256(TBOX.read_bytes()).hexdigest().startswith("705578d6324abd0c"), "gits-core.owl.ttl")

    check_logs = sorted(EVID.glob("W10-check-*.log"))
    expect("W10 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W10-check-*.log")
    red_logs = sorted(EVID.glob("W10-ITER-red-independent-*.log"))
    expect("W10 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W10-ITER-red-independent-*.log")
    expect("W10 红测先登记 FAILURES.md",
           "W10-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"), "FAILURES.md")

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W10-independent-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
