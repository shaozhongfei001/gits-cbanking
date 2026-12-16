#!/usr/bin/env python3
"""W19 ITER 红测：独立智能体判定记录、15 项判据覆盖与权威状态不变式。"""
from __future__ import annotations

import hashlib
import json
import pathlib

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
QA_ATTEST = ROOT / "scripts/qa_attest.py"
OBS = ROOT / "evidence/gk-ke-semantic-consumption/observations.json"
RECEIPT = LOOP / "memory/authorization-receipt.FINAL-TARGET.json"
REPORT = EVID / "W19-INDEPENDENT-JUDGEMENT-REPORT.md"
DECISION = WAVES / "W19-INDEPENDENT-DECISION.md"
TABLE = WAVES / "W19-INDEPENDENT-JUDGEMENT-TABLE.md"
QA_ATTEST_SHA256 = "377dc1f27398aee7b1addbbef143f861d7a83fb88956bd1d92effc4573e5e374"
SHAPE_SHA256 = "071c066b215e990e328a01a3cbb74c24e9daedc34db3730c2a0a65bb9046dbab"
CQ_R = tuple(f"CQ{i}" for i in range(1, 7)) + tuple(f"R{i}" for i in range(1, 10))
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

    expect("W19 PLAN 已落盘", "预期红测" in (WAVES / "W19-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W19-PLAN.md").is_file() else False, "W19-PLAN.md")
    expect("独立判定报告已落", REPORT.is_file(), REPORT.name)
    expect("独立判定记录已落", DECISION.is_file(), DECISION.name)
    expect("判定载体表已落", TABLE.is_file(), TABLE.name)
    if REPORT.is_file():
        body = REPORT.read_text(encoding="utf-8")
        expect("报告为 AGENT_ISSUED 独立身份", "AGENT_ISSUED" in body and "independent-qa-agent" in body,
               REPORT.name)
        expect("报告声明不冒充人类/委员会/四 Owner",
               "不冒充" in body and "委员会" in body and "四 Owner" in body, REPORT.name)
        expect("报告覆盖 15 项判据", all(c in body for c in CQ_R), REPORT.name)
        expect("报告给出 NO_S5_ACCEPTANCE", "NO_S5_ACCEPTANCE" in body, REPORT.name)
        expect("报告按 F-08 如实披露 INCONCLUSIVE / NOT_MET",
               "INCONCLUSIVE" in body and "NOT_MET" in body and "不计入生效判据" in body, REPORT.name)
        expect("报告不把 NOT_EVALUATED 写成通过",
               "NOT_EVALUATED" in body and "不得" in body, REPORT.name)
        expect("报告登记回滚预案复核", "e2e-owner" in body and "回滚" in body, REPORT.name)
    if DECISION.is_file():
        body = DECISION.read_text(encoding="utf-8")
        expect("判定记录为 AGENT_ISSUED 且 NO_S5_ACCEPTANCE",
               "AGENT_ISSUED" in body and "NO_S5_ACCEPTANCE" in body, DECISION.name)
        expect("判定记录不记 QA_PASS", "不记 `QA_PASS`" in body or "未记 QA_PASS" in body, DECISION.name)
    if TABLE.is_file():
        body = TABLE.read_text(encoding="utf-8")
        expect("载体表逐项覆盖 15 项判据", all(c in body for c in CQ_R), TABLE.name)
        expect("载体表登记不变式与披露", "INDEX_ABSENT" in body and "INCONCLUSIVE" in body, TABLE.name)

    check_logs = sorted(EVID.glob("W19-check-*.log"))
    expect("W19 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W19-check-*.log")
    red_logs = sorted(EVID.glob("W19-ITER-red-*.log"))
    expect("W19 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W19-ITER-red-*.log")
    expect("W19 红测先登记 FAILURES.md", "W19-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    expect("W19 波次复跑留证存在", bool(sorted(EVID.glob("W19-ITER-green-*.log"))),
           "evidence/W19-ITER-green-*.log")

    r = json.loads(RECEIPT.read_text(encoding="utf-8"))
    expect("回执 F-05 / F-08 GRANTED、F-06 DEFERRED",
           r["authorizationScope"]["F-05"] == "GRANTED" and
           r["authorizationScope"]["F-08"] == "GRANTED" and
           r["authorizationScope"]["F-06"] == "DEFERRED", RECEIPT.name)
    expect("回执人类签名字段仍为空",
           r.get("signedBy") is None and r.get("namedIndependentQA") is None, RECEIPT.name)
    index_text = INDEX.read_text(encoding="utf-8")
    expect("W17 四条落地态仍在", index_text.count('"migration_status": "superseded_by_kert"') == 4,
           "CONTRACT_INDEX.yaml")
    gate_logs = sorted(EVID.glob("W18-dual-pin-gate-*.log"))
    expect("W18 门禁证据未被改写", bool(gate_logs) and all("FINDINGS=[]" in p.read_text(encoding="utf-8")
                                                    for p in gate_logs), "W18-dual-pin-gate")
    expect("qa_attest.py 机读通道未放宽", sha256(QA_ATTEST) == QA_ATTEST_SHA256, "scripts/qa_attest.py")
    qa = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8")).get("independent_qa", {})
    expect("EVIDENCE.json.independent_qa 未被改写",
           qa.get("status") == "pass" and qa.get("actor") == "independent-qa-agent" and
           qa.get("evidence_sha256") == sha256(EVID / "INDEPENDENT-QA-AGENT-REPORT.md"), "EVIDENCE.json")
    old = json.loads(OLD_LOOP.read_text(encoding="utf-8"))
    expect("gate_state.current 未再提升（A-09 上限）",
           old["gate_state"]["current"] == "DESIGN_APPROVED", "ontology-split/LOOP.yaml:19")
    expect("owner_activated 仍 BLOCKED",
           old["gate_state"]["wave_unlock"]["owner_activated"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:53-60")
    expect("agent_must_not 原文保留", '"充当独立 QA"' in OLD_LOOP.read_text(encoding="utf-8"),
           "ontology-split/LOOP.yaml:70-76")
    expect("权威形状源哈希未变", sha256(SHAPE) == SHAPE_SHA256, "l1-abox-authority.shacl.ttl")
    expect("形状哈希仍与 manifest 一致",
           json.loads(MANIFEST.read_text(encoding="utf-8"))
           .get("source_hashes", {}).get("CTR-ONTO1-SHACL-001") == SHAPE_SHA256, "generated/manifest.json")
    expect("基线本体哈希未漂移", sha256(TBOX).startswith("705578d6324abd0c"), "gits-core.owl.ttl")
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
    print(f"W19-independent-judgement-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
