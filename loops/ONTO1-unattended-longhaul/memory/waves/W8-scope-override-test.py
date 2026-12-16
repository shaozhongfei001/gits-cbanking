#!/usr/bin/env python3
"""W8 ITER 红测：Owner 点名授权落盘、scope 扩展、独立角色注册与红线不变式。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
WAVES = LOOP / "memory/waves"
EVID = LOOP / "evidence"
AUTH_DOC = ROOT / "docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md"
RECEIPT = LOOP / "memory/authorization-receipt.CANDIDATE.json"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"
OLD_LOOP = ROOT / "loops/ONTO1-ontology-split/LOOP.yaml"
INDEX = ROOT / "specs/CONTRACT_INDEX.yaml"
TBOX = ROOT / "specs/semantic/gits-core.owl.ttl"

MARKER = "OWNER_OVERRIDE_20261216_SCOPE_QA"
DECISION_TEXT = "授权扩大 LOOP.yaml.scope.include 到运行时模块，授权由独立智能体角色完成上述签署与判定"
SCOPE_ADDITIONS = ["modules/semantic-runtime/**", "apps/api/**", "adapters/**",
                   "loops/ONTO1-ontology-split/LOOP.yaml"]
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

    expect("W8 PLAN 已落盘", "预期红测" in (WAVES / "W8-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W8-PLAN.md").is_file() else False, "W8-PLAN.md")

    doc = AUTH_DOC.read_text(encoding="utf-8")
    expect("授权文档登记 OWNER_OVERRIDE_20261216_SCOPE_QA", MARKER in doc, "授权文档 §9")
    expect("决议原话已落盘", DECISION_TEXT in doc, "授权文档 §9")
    expect("落盘覆盖而非静默忽略", "落盘覆盖" in doc and "不是静默忽略" in doc, "授权文档 §9")
    expect("覆盖范围点名 §3.2(1)/§6/§8/agent_must_not",
           "3.2" in doc and "agent_must_not" in doc, "授权文档 §9")
    expect("§9 声明不冒充人类", "不冒充" in doc or "不填人类姓名" in doc, "授权文档 §9")
    expect("§9 声明 hard veto 原文保留", "hard veto" in doc and "PRESERVED" in doc, "授权文档 §9")

    receipt = json.loads(RECEIPT.read_text(encoding="utf-8"))
    override = receipt.get("scope_qa_override_record")
    expect("回执含 scope_qa_override_record", isinstance(override, dict), "authorization-receipt")
    if isinstance(override, dict):
        expect("回执 marker 与文档一致", override.get("marker") == MARKER, "scope_qa_override_record.marker")
        expect("回执决定人具名", override.get("decidedBy") == "邵钟飞", "scope_qa_override_record.decidedBy")
        expect("回执决议原话一致", DECISION_TEXT in override.get("decision_text", ""), "decision_text")
        expect("回执声明非人类签名", override.get("not_a_human_signature") is True,
               "not_a_human_signature")
        expect("回执 hard veto PRESERVED", "PRESERVED" in override.get("hard_veto_text", ""),
               "hard_veto_text")
    expect("既有 override_record 未被覆盖",
           receipt.get("override_record", {}).get("marker") == "OWNER_OVERRIDE_20261216", "override_record")
    expect("人类签名字段仍为空", receipt.get("signedBy") is None, "signedBy")
    expect("参会人姓名未伪造",
           all(a.get("name") is None for a in receipt.get("attendees", [])), "attendees[].name")
    expect("独立 QA 具名未预填", receipt.get("namedIndependentQA") is None, "namedIndependentQA")

    loop_spec = json.loads((LOOP / "LOOP.yaml").read_text(encoding="utf-8"))
    scope = loop_spec["scope"]["include"]
    for addition in SCOPE_ADDITIONS:
        expect(f"scope 含 {addition}", addition in scope, "LOOP.yaml.scope.include")
    expect("scope 原有五项未删",
           all(x in scope for x in ["docs/dispatch/", "loops/ONTO1-unattended-longhaul/",
                                    "specs/", "docs/adr/", "../Leibniz-KERT/specs/ontology/"]),
           "LOOP.yaml.scope.include")
    expect("scope exclude 未放宽", "quarantined_assets" in loop_spec["scope"]["exclude"],
           "LOOP.yaml.scope.exclude")

    board = json.loads((LOOP / "memory/ROLE_BOARD.yaml").read_text(encoding="utf-8"))
    expect("独立智能体在 parallel_allowed",
           "independent-qa-agent" in board["baton"].get("parallel_allowed", []),
           "ROLE_BOARD.baton.parallel_allowed")
    role = board.get("roles", {}).get("independent_qa_agent")
    expect("独立智能体角色已登记", isinstance(role, dict) and role.get("responsibility") == "gate_review",
           "ROLE_BOARD.roles.independent_qa_agent")

    old_text = OLD_LOOP.read_text(encoding="utf-8")
    for item in AGENT_MUST_NOT:
        expect(f"agent_must_not 原文保留「{item}」", f'"{item}"' in old_text,
               "ontology-split/LOOP.yaml:70-76")
    old = json.loads(old_text)
    expect("gate_state.current 为历史态或 A-09 上限", old["gate_state"]["current"] in {"RETURN_TO_HLD", "DESIGN_APPROVED"},
           "ontology-split/LOOP.yaml:19")
    expect("role_holders 未改为 Agent 正式持有",
           "不得改为 TL/AI/Agent 正式持有" in old_text, "owner_final_resolution_20260921.role_holders")
    veto = VETO.read_text(encoding="utf-8").splitlines()
    for line_no, expected in VETO_LINES.items():
        expect(f"hard veto 第 {line_no} 行原文保留",
               len(veto) >= line_no and veto[line_no - 1] == expected, f"三方评审:{line_no}")

    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("qa_actor 为空或经授权的独立智能体", state.get("qa_actor") in (None, "independent-qa-agent"), "STATE.json.qa_actor")
    expect("Loop 状态合法且未阻塞",
           state.get("status") in {"in_progress", "ready_for_independent_qa", "qa_pass"} and state.get("blocked") is False, "STATE.json")
    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    expect("本波 QA_PASS 未经独立角色不存在", (evidence.get("independent_qa", {}).get("status") != "pass" or evidence.get("independent_qa", {}).get("actor") == "independent-qa-agent"), "EVIDENCE.json")
    expect("基线本体哈希未漂移",
           hashlib.sha256(TBOX.read_bytes()).hexdigest().startswith("705578d6324abd0c"), "gits-core.owl.ttl")
    expect("四条 migration_status 为 W17 授权终态",
           INDEX.read_text(encoding="utf-8").count('"migration_status": "superseded_by_kert"') == 4,
           "CONTRACT_INDEX.yaml")

    check_logs = sorted(EVID.glob("W8-check-*.log"))
    expect("W8 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W8-check-*.log")
    red_logs = sorted(EVID.glob("W8-ITER-red-scope-*.log"))
    expect("W8 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W8-ITER-red-scope-*.log")
    expect("W8 红测先登记 FAILURES.md",
           "W8-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"), "FAILURES.md")

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W8-scope-override-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
