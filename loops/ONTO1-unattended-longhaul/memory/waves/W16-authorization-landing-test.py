#!/usr/bin/env python3
"""W16 ITER 红测：Owner 点名授权落盘覆盖登记、正式回执与权威状态不变式。"""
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
QA_ATTEST = ROOT / "scripts/qa_attest.py"
OBS = ROOT / "evidence/gk-ke-semantic-consumption/observations.json"
AUTH_DOC = ROOT / "docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md"
PROPOSAL = ROOT / "docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md"
ADR = ROOT / "docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md"
RECEIPT = LOOP / "memory/authorization-receipt.FINAL-TARGET.json"
CANDIDATE = LOOP / "memory/authorization-receipt.FINAL-TARGET.CANDIDATE.json"
KERT_LANDING = ROOT / "../Leibniz-KERT/specs/ontology/OWNER-AUTHORIZATION-LANDING.md"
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

    expect("W16 PLAN 已落盘", "预期红测" in (WAVES / "W16-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W16-PLAN.md").is_file() else False, "W16-PLAN.md")

    doc = AUTH_DOC.read_text(encoding="utf-8")
    expect("授权文档 §10 决议段已落", "## 10. Owner 点名决议" in doc, AUTH_DOC.name)
    expect("决议段含授权 marker", "OWNER_OVERRIDE_20261216_FINAL" in doc, AUTH_DOC.name)
    expect("决议段含 Owner 原话", "我同意授权，完成生效侧的全部内容" in doc, AUTH_DOC.name)
    expect("决议段为落盘覆盖且原文保留", "落盘覆盖" in doc and "PRESERVED" in doc, AUTH_DOC.name)
    expect("决议段给出点名授权范围", "F-01" in doc and "F-08" in doc and "最小采纳组合" in doc, AUTH_DOC.name)
    expect("决议段声明不代签", "不代签" in doc and "不冒充" in doc, AUTH_DOC.name)
    expect("既有 §6/§9 覆盖段仍保留", "OWNER_OVERRIDE_20261216`" in doc or "OWNER_OVERRIDE_20261216 " in doc,
           AUTH_DOC.name)

    expect("正式授权回执已落", RECEIPT.is_file(), str(RECEIPT.relative_to(ROOT)))
    if RECEIPT.is_file():
        r = json.loads(RECEIPT.read_text(encoding="utf-8"))
        expect("回执 verdict=APPROVED", r.get("verdict") == "APPROVED", RECEIPT.name)
        expect("回执状态为 Owner 授权态", r.get("status") == "OWNER_AUTHORIZED", RECEIPT.name)
        scope = r.get("authorizationScope", {})
        expect("七个授权项 GRANTED",
               all(scope.get(f"F-0{i}") == "GRANTED" for i in (1, 2, 3, 4, 5, 7, 8)), RECEIPT.name)
        expect("F-06 保持 DEFERRED", scope.get("F-06") == "DEFERRED", RECEIPT.name)
        expect("回执不代填人类签名字段",
               r.get("signedBy") is None and r.get("signedAt") is None and
               r.get("namedIndependentQA") is None and
               all(a.get("name") is None for a in r.get("attendees", [])), RECEIPT.name)
        expect("回执门禁上限未越 A-09", r.get("gateCeiling") == "DESIGN_APPROVED", RECEIPT.name)
        expect("回执建议页哈希可复算", any(
            a.get("file") == str(PROPOSAL.relative_to(ROOT)) and a.get("sha256") == sha256(PROPOSAL)
            for a in r.get("artifacts", [])), RECEIPT.name)
        expect("回执登记授权来源", r.get("authorization", {}).get("marker") ==
               "OWNER_OVERRIDE_20261216_FINAL", RECEIPT.name)
        expect("回执列明人类签署条件", any("F-06" in c.get("text", "") or "owner_activated" in c.get("text", "")
                                   for c in r.get("conditions", [])), RECEIPT.name)
        expect("回执如实披露 INCONCLUSIVE/NOT_MET",
               r.get("disclosure", {}).get("gate-injection-tests") == "INCONCLUSIVE" and
               r.get("disclosure", {}).get("semantic-consumption") == "NOT_MET", RECEIPT.name)

    cand = json.loads(CANDIDATE.read_text(encoding="utf-8"))
    expect("预填候选回执原文保留",
           cand.get("status") == "CANDIDATE_NOT_EFFECTIVE" and
           all(v == "PENDING" for v in cand.get("authorizationScope", {}).values()), CANDIDATE.name)

    adr = ADR.read_text(encoding="utf-8")
    expect("ADR 登记 Owner 点名批准", "APPROVED_BY_OWNER_POINT_NAME" in adr, ADR.name)
    expect("ADR 签署栏仍空（AI 不代签）", "| Owner | （空） | （空） | （空） |" in adr, ADR.name)

    expect("KERT 侧裁决登记页已落", KERT_LANDING.is_file(), "KERT OWNER-AUTHORIZATION-LANDING.md")
    if KERT_LANDING.is_file():
        body = KERT_LANDING.read_text(encoding="utf-8")
        expect("裁决页点名选项 B 优先", "选项 B 优先" in body, KERT_LANDING.name)
        expect("裁决页含授权 marker", "OWNER_OVERRIDE_20261216_FINAL" in body, KERT_LANDING.name)
        expect("裁决页声明原文保留", "PRESERVED" in body or "原文保留" in body, KERT_LANDING.name)
        expect("裁决页不改写既有只读副本", "不修改" in body or "不改" in body, KERT_LANDING.name)

    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("STATE 相位为 W16 或后续已授权相位且仍在 qa_pass",
           state.get("current_phase") in {"w16_authorization_landed", "w17_contract_chain_complete",
                                          "w18_dual_pin_gate_complete", "w19_independent_judgement_complete",
                                          "w20_effectivity_registered", "w21_closure_complete"} and
           state.get("status") == "qa_pass" and state.get("blocked") is False, "STATE.json")

    check_logs = sorted(EVID.glob("W16-check-*.log"))
    expect("W16 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W16-check-*.log")
    red_logs = sorted(EVID.glob("W16-ITER-red-*.log"))
    expect("W16 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W16-ITER-red-*.log")
    expect("W16 红测先登记 FAILURES.md", "W16-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    expect("W16 波次复跑留证存在", bool(sorted(EVID.glob("W16-ITER-green-*.log"))),
           "evidence/W16-ITER-green-*.log")

    expect("qa_attest.py 机读通道未放宽", sha256(QA_ATTEST) == QA_ATTEST_SHA256, "scripts/qa_attest.py")
    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    qa = evidence.get("independent_qa", {})
    expect("EVIDENCE.json.independent_qa 未被改写",
           qa.get("status") == "pass" and qa.get("actor") == "independent-qa-agent" and
           qa.get("evidence_sha256") == sha256(EVID / "INDEPENDENT-QA-AGENT-REPORT.md"), "EVIDENCE.json")
    old = json.loads(OLD_LOOP.read_text(encoding="utf-8"))
    expect("gate_state.current 未再提升（A-09 上限）",
           old["gate_state"]["current"] == "DESIGN_APPROVED", "ontology-split/LOOP.yaml:19")
    old_text = OLD_LOOP.read_text(encoding="utf-8")
    expect("agent_must_not 原文保留", '"充当独立 QA"' in old_text, "ontology-split/LOOP.yaml:70-76")
    expect("owner_activated 仍 BLOCKED",
           old["gate_state"]["wave_unlock"]["owner_activated"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:53-60")
    index_text = INDEX.read_text(encoding="utf-8")
    expect("五个 ONTO1 合同在册",
           all(f'"CTR-ONTO1-{c}-001"' in index_text for c in
               ("ABOX", "LAYERS", "SKOS", "SHACL", "PROJECTION")), "CONTRACT_INDEX.yaml")
    expect("migration_status 为历史态或授权终态",
           (index_text.count('"migration_status": "pending_kert_landing"') == 4 or
            index_text.count('"migration_status": "superseded_by_kert"') == 4) and
           index_text.count('"migration_status"') == 4, "CONTRACT_INDEX.yaml")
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
    print(f"W16-authorization-landing-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
