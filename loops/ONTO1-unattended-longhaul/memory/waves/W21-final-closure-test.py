#!/usr/bin/env python3
"""W21 ITER 红测：收口登记、最终独立复核、20 波全量复跑与权威状态不变式。"""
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
PROJECTION = ROOT / "specs/ontology/instances/projection-L1-GITS.json"
CLOSURE = EVID / "W21-CLOSURE-REGISTRATION.md"
REVIEW = EVID / "W21-FINAL-INDEPENDENT-REVIEW.md"
TABLE = WAVES / "W21-CLOSURE-TABLE.md"
QA_ATTEST_SHA256 = "377dc1f27398aee7b1addbbef143f861d7a83fb88956bd1d92effc4573e5e374"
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

    expect("W21 PLAN 已落盘", "预期红测" in (WAVES / "W21-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W21-PLAN.md").is_file() else False, "W21-PLAN.md")
    expect("收口登记载体已落", CLOSURE.is_file(), CLOSURE.name)
    if CLOSURE.is_file():
        body = CLOSURE.read_text(encoding="utf-8")
        expect("收口登记含 F-06 DEFERRED 与未解锁口径",
               "F-06" in body and "DEFERRED" in body and "不解锁" in body and "签署页 14" in body,
               CLOSURE.name)
        expect("收口登记含 F-07 门禁上限", "F-07" in body and "DESIGN_APPROVED" in body, CLOSURE.name)
    expect("最终独立复核已落", REVIEW.is_file(), REVIEW.name)
    if REVIEW.is_file():
        body = REVIEW.read_text(encoding="utf-8")
        expect("复核为 AGENT_ISSUED 且给出结论",
               "AGENT_ISSUED" in body and "FINAL_REVIEW_VERDICT=" in body, REVIEW.name)
        expect("复核覆盖 W16~W20", all(f"W{i}" in body for i in range(16, 21)), REVIEW.name)
        expect("复核如实披露 NO_S5_ACCEPTANCE / 生产就绪 NO",
               "NO_S5_ACCEPTANCE" in body and "生产就绪" in body, REVIEW.name)

    summaries = sorted(EVID.glob("W21-final-retest-summary-*.log"))
    expect("20 波全量复跑汇总已落", bool(summaries), "W21-final-retest-summary-*.log")
    if summaries:
        summary = summaries[-1].read_text(encoding="utf-8")
        wave_lines = [line for line in summary.splitlines() if line.startswith("W21-final-retest-") and " RC=" in line]
        expect("20 波全部 RC=0", len(wave_lines) == 20 and all(" RC=0 " in line for line in wave_lines),
               summaries[-1].name)
        expect("汇总末行 EXIT_CODE=0", "EXIT_CODE=0" in summary.splitlines()[-1], summaries[-1].name)
        per_wave = sorted(EVID.glob("W21-final-retest-*"))
        expect("20 个波次日志落盘", sum(1 for p in per_wave if p.name.endswith(".log") and
                                    "summary" not in p.name) >= 20, "W21-final-retest-*")
    check_logs = sorted(EVID.glob("W21-check-*.log"))
    expect("W21 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W21-check-*.log")
    expect("W21 载体表已落", TABLE.is_file(), TABLE.name)

    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("STATE 相位同步 W21 且仍在 qa_pass",
           state.get("current_phase") == "w21_closure_complete" and
           state.get("status") == "qa_pass" and state.get("blocked") is False, "STATE.json")
    board = json.loads((LOOP / "memory/ROLE_BOARD.yaml").read_text(encoding="utf-8"))
    expect("ROLE_BOARD Baton 同步 W21 且 holder 不变",
           board["baton"]["wave"] == "W21" and board["baton"]["holder"] == "independent_qa",
           "ROLE_BOARD.yaml")

    red_logs = sorted(EVID.glob("W21-ITER-red-*.log"))
    expect("W21 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W21-ITER-red-*.log")
    expect("W21 红测先登记 FAILURES.md", "W21-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    expect("W21 波次复跑留证存在", bool(sorted(EVID.glob("W21-ITER-green-*.log"))),
           "evidence/W21-ITER-green-*.log")

    r = json.loads(RECEIPT.read_text(encoding="utf-8"))
    expect("回执 F-06 DEFERRED / F-07 GRANTED / 上限未变",
           r["authorizationScope"]["F-06"] == "DEFERRED" and
           r["authorizationScope"]["F-07"] == "GRANTED" and
           r.get("gateCeiling") == "DESIGN_APPROVED", RECEIPT.name)
    expect("回执人类签名字段仍为空",
           r.get("signedBy") is None and r.get("signedAt") is None and
           r.get("namedIndependentQA") is None and
           all(a.get("name") is None for a in r.get("attendees", [])), RECEIPT.name)
    expect("合同实例未发明字段 / 状态",
           json.loads(PROJECTION.read_text(encoding="utf-8")).get("status") == "CANDIDATE" and
           "effective" not in json.loads(PROJECTION.read_text(encoding="utf-8")),
           "projection-L1-GITS.json")
    expect("W20 登记载体仍在", (EVID / "W20-EFFECTIVITY-REGISTRATION.md").is_file() and
           (WAVES / "W20-EFFECTIVITY-REGISTRY.json").is_file(), "W20 登记载体")
    expect("W19 独立判定仍在",
           "NO_S5_ACCEPTANCE" in (EVID / "W19-INDEPENDENT-JUDGEMENT-REPORT.md").read_text(encoding="utf-8"),
           "W19-INDEPENDENT-JUDGEMENT-REPORT.md")
    gate_logs = sorted(EVID.glob("W18-dual-pin-gate-*.log"))
    expect("W18 门禁证据未被改写", bool(gate_logs) and all("FINDINGS=[]" in p.read_text(encoding="utf-8")
                                                    for p in gate_logs), "W18-dual-pin-gate")
    expect("W17 四条落地态仍在",
           INDEX.read_text(encoding="utf-8").count('"migration_status": "superseded_by_kert"') == 4,
           "CONTRACT_INDEX.yaml")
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
    expect("wave_0 仍 BLOCKED",
           old["gate_state"]["wave_unlock"]["wave_0"].startswith("BLOCKED"),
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
    print(f"W21-final-closure-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
