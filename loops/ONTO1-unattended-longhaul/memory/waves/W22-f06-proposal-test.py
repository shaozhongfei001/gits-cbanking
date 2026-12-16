#!/usr/bin/env python3
"""W22 ITER 红测：F-06 方案建议页、预填回执候选与授权范围内权威状态不变式。"""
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
PROJECTION = ROOT / "specs/ontology/instances/projection-L1-GITS.json"
KERT_D4 = ROOT.parent / "Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml"
FORMAL_RECEIPT = LOOP / "memory/authorization-receipt.FINAL-TARGET.json"
PROPOSAL = ROOT / "docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md"
RECEIPT = LOOP / "memory/authorization-receipt.F-06.CANDIDATE.json"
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

    expect("W22 PLAN 已落盘", "预期红测" in (WAVES / "W22-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W22-PLAN.md").is_file() else False, "W22-PLAN.md")

    expect("F-06 方案建议页已落", PROPOSAL.is_file(), str(PROPOSAL.relative_to(ROOT)))
    if PROPOSAL.is_file():
        body = PROPOSAL.read_text(encoding="utf-8")
        expect("建议页标注 CANDIDATE / 未生效 / 待授权",
               "CANDIDATE" in body and "NOT_EFFECTIVE" in body and "待 Owner 点名授权" in body,
               PROPOSAL.name)
        expect("建议页解释 F-06 作用为控制面治理激活",
               "作用" in body and "控制面" in body and "治理激活" in body, PROPOSAL.name)
        expect("建议页列出三条候选路线",
               all(f"路线 {r}" in body for r in ("①", "②", "③")), PROPOSAL.name)
        expect("建议页明确路线②不等于人类签署页", "不等于人类签署页" in body, PROPOSAL.name)
        expect("建议页给出 wave_unlock 逐项点名范围模板",
               all(k in body for k in ("wave_0", "wave_1", "wave_2", "wave_3",
                                      "cq3_product_relations", "owner_activated")), PROPOSAL.name)
        expect("建议页回源 KERT D4 与 V1~V9 状态不清",
               "KERT" in body and "D4" in body and "V1~V9" in body and "状态不清" in body,
               PROPOSAL.name)
        expect("建议页给出最小采纳组合", "最小采纳组合" in body, PROPOSAL.name)
        expect("建议页给出授权模板", "授权模板" in body, PROPOSAL.name)
        expect("建议页列出不接受的授权形式", "不接受的授权形式" in body, PROPOSAL.name)
        expect("建议页声明不代签不冒充", "不冒充" in body and "不代签" in body, PROPOSAL.name)
        expect("建议页声明 qa_attest.py 通道不放宽", "qa_attest.py" in body and "不放宽" in body,
               PROPOSAL.name)
        expect("建议页声明门禁上限不越 A-09", "gateCeiling=DESIGN_APPROVED" in body, PROPOSAL.name)
        for token in ("NOT_MET", "INCONCLUSIVE", "NOT_EVALUATED", "NOT_EFFECTIVE", "BLOCKED"):
            expect(f"建议页如实披露 {token}", token in body, PROPOSAL.name)
        expect("建议页声明索引新鲜度", "INDEX_ABSENT" in body, PROPOSAL.name)
        expect("建议页不写成已生效决议",
               "本节为已生效授权" not in body and "决议原话" not in body, PROPOSAL.name)

    expect("预填机读回执候选已落", RECEIPT.is_file(), str(RECEIPT.relative_to(ROOT)))
    if RECEIPT.is_file():
        r = json.loads(RECEIPT.read_text(encoding="utf-8"))
        expect("回执候选为 CANDIDATE 未生效",
               r.get("status") == "CANDIDATE_NOT_EFFECTIVE" and
               r.get("verdict") == "PENDING_HUMAN_SIGNATURE", RECEIPT.name)
        expect("回执候选人类签名字段为空",
               r.get("signedBy") is None and r.get("signedAt") is None and
               r.get("namedIndependentQA") is None and
               all(a.get("name") is None for a in r.get("attendees", [])), RECEIPT.name)
        expect("回执候选不等同于签署页 14",
               r.get("authorization", {}).get("signaturePageEquivalent") is False, RECEIPT.name)
        expect("回执候选三条路线全 PENDING",
               len(r.get("authorizationScope", {})) == 3 and
               all(v == "PENDING" for v in r.get("authorizationScope", {}).values()), RECEIPT.name)
        naming = r.get("waveUnlockNaming", {})
        expect("回执候选 wave_unlock 逐项点名未预填",
               len(naming) == 7 and all(v == "PENDING" for v in naming.values()), RECEIPT.name)
        expect("回执候选建议页哈希可复算",
               bool(r.get("artifacts")) and
               r["artifacts"][0].get("sha256") == sha256(PROPOSAL) if PROPOSAL.is_file() else False,
               RECEIPT.name)
        expect("回执候选门禁上限未越 A-09", r.get("gateCeiling") == "DESIGN_APPROVED", RECEIPT.name)

    check_logs = sorted(EVID.glob("W22-check-*.log"))
    expect("W22 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W22-check-*.log")
    red_logs = sorted(EVID.glob("W22-ITER-red-*.log"))
    expect("W22 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W22-ITER-red-*.log")
    expect("W22 红测先登记 FAILURES.md", "W22-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    expect("W22 波次复跑留证存在", bool(sorted(EVID.glob("W22-ITER-green-*.log"))),
           "evidence/W22-ITER-green-*.log")

    formal = json.loads(FORMAL_RECEIPT.read_text(encoding="utf-8"))
    expect("正式回执 F-06 仍 DEFERRED / F-07 GRANTED",
           formal["authorizationScope"]["F-06"] == "DEFERRED" and
           formal["authorizationScope"]["F-07"] == "GRANTED", FORMAL_RECEIPT.name)
    expect("正式回执签名字段仍为空",
           formal.get("signedBy") is None and formal.get("signedAt") is None and
           formal.get("namedIndependentQA") is None and
           all(a.get("name") is None for a in formal.get("attendees", [])), FORMAL_RECEIPT.name)
    expect("正式回执门禁上限未变", formal.get("gateCeiling") == "DESIGN_APPROVED", FORMAL_RECEIPT.name)
    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("STATE 仍为 qa_pass / W21 相位 / 未阻塞",
           state.get("status") == "qa_pass" and
           state.get("current_phase") == "w21_closure_complete" and
           state.get("qa_actor") == "independent-qa-agent" and state.get("blocked") is False,
           "STATE.json")
    board = json.loads((LOOP / "memory/ROLE_BOARD.yaml").read_text(encoding="utf-8"))
    expect("ROLE_BOARD Baton 未交接",
           board["baton"]["wave"] == "W21" and board["baton"]["holder"] == "independent_qa",
           "ROLE_BOARD.yaml")
    old = json.loads(OLD_LOOP.read_text(encoding="utf-8"))
    unlock = old["gate_state"]["wave_unlock"]
    expect("gate_state.current 未再提升（A-09 上限）",
           old["gate_state"]["current"] == "DESIGN_APPROVED", "ontology-split/LOOP.yaml:19")
    expect("owner_activated 仍 BLOCKED", unlock["owner_activated"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:53-60")
    expect("wave_unlock 6 项仍 BLOCKED",
           sum(1 for k, v in unlock.items() if v.startswith("BLOCKED")) == 6,
           "ontology-split/LOOP.yaml:53-60")
    old_text = OLD_LOOP.read_text(encoding="utf-8")
    expect("agent_must_not 原文保留", '"充当独立 QA"' in old_text, "ontology-split/LOOP.yaml:67-75")
    expect("exit_criteria.owner 四域激活原文保留",
           "按域激活：L1 公共语义 Owner" in old_text, "ontology-split/LOOP.yaml:719")
    expect("KERT D4 前置原文保留",
           "四席独立具名 + 有效签署页 14 + V1~V9 ACCEPTED + NOT_MET/INCONCLUSIVE 处置，才重新讨论解锁。" in
           KERT_D4.read_text(encoding="utf-8"), "onto1-owner-decision-2026-12-15.yaml:74-77")
    expect("qa_attest.py 机读通道未放宽", sha256(QA_ATTEST) == QA_ATTEST_SHA256, "scripts/qa_attest.py")
    qa = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8")).get("independent_qa", {})
    expect("EVIDENCE.json.independent_qa 未被改写",
           qa.get("status") == "pass" and qa.get("actor") == "independent-qa-agent" and
           qa.get("evidence_sha256") == sha256(EVID / "INDEPENDENT-QA-AGENT-REPORT.md"), "EVIDENCE.json")
    expect("W21 收口登记仍在", (EVID / "W21-CLOSURE-REGISTRATION.md").is_file() and
           "FINAL_REVIEW_VERDICT=" in (EVID / "W21-FINAL-INDEPENDENT-REVIEW.md").read_text(encoding="utf-8"),
           "W21 收口载体")
    expect("W20 生效登记载体仍在", (EVID / "W20-EFFECTIVITY-REGISTRATION.md").is_file() and
           (WAVES / "W20-EFFECTIVITY-REGISTRY.json").is_file(), "W20 登记载体")
    expect("合同实例未发明字段 / 状态",
           json.loads(PROJECTION.read_text(encoding="utf-8")).get("status") == "CANDIDATE" and
           "effective" not in json.loads(PROJECTION.read_text(encoding="utf-8")),
           "projection-L1-GITS.json")
    expect("W17 四条落地态仍在",
           INDEX.read_text(encoding="utf-8").count('"migration_status": "superseded_by_kert"') == 4,
           "CONTRACT_INDEX.yaml")
    expect("权威形状源哈希未变", sha256(SHAPE) == SHAPE_SHA256, "l1-abox-authority.shacl.ttl")
    expect("形状哈希仍与 manifest 一致",
           json.loads(MANIFEST.read_text(encoding="utf-8"))
           .get("source_hashes", {}).get("CTR-ONTO1-SHACL-001") == SHAPE_SHA256,
           "generated/manifest.json")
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
    print(f"W22-f06-proposal-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
