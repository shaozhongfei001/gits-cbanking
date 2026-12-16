#!/usr/bin/env python3
"""W15 ITER 红测：最终目标生效授权建议页、预填回执候选与权威状态不变式。"""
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
PROPOSAL = ROOT / "docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md"
RECEIPT = LOOP / "memory/authorization-receipt.FINAL-TARGET.CANDIDATE.json"
OLD_RECEIPT = LOOP / "memory/authorization-receipt.CANDIDATE.json"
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

    expect("W15 PLAN 已落盘", "预期红测" in (WAVES / "W15-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W15-PLAN.md").is_file() else False, "W15-PLAN.md")

    expect("授权建议页已落", PROPOSAL.is_file(), str(PROPOSAL.relative_to(ROOT)))
    if PROPOSAL.is_file():
        body = PROPOSAL.read_text(encoding="utf-8")
        expect("建议页标注 CANDIDATE / 未生效",
               "CANDIDATE" in body and "NOT_EFFECTIVE" in body and "待 Owner 点名授权" in body,
               PROPOSAL.name)
        expect("建议页记录 Owner 诉求", "我来授权" in body, PROPOSAL.name)
        expect("建议页覆盖 F-01~F-08 点名授权项",
               all(f"F-0{i}" in body for i in range(1, 9)), PROPOSAL.name)
        expect("建议页给出架构 Findings P7~P12",
               all(f"P{i}" in body for i in range(7, 13)), PROPOSAL.name)
        expect("建议页给出最小采纳组合", "最小采纳组合" in body, PROPOSAL.name)
        expect("建议页给出授权模板", "授权模板" in body or "点名授权句式" in body, PROPOSAL.name)
        expect("建议页列出不接受的授权形式", "不接受的授权形式" in body, PROPOSAL.name)
        expect("建议页给出授权后执行顺序", "授权后执行顺序" in body, PROPOSAL.name)
        expect("建议页声明不代签不冒充", "不冒充" in body and "不代签" in body, PROPOSAL.name)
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
        expect("回执候选签名字段为空",
               r.get("signedBy") is None and r.get("signedAt") is None and
               r.get("namedIndependentQA") is None, RECEIPT.name)
        scope = r.get("authorizationScope", {})
        expect("F-01~F-08 授权项全为 PENDING",
               len(scope) == 8 and all(v == "PENDING" for v in scope.values()), RECEIPT.name)
        expect("回执候选建议页哈希可复算",
               bool(r.get("artifacts")) and
               r["artifacts"][0].get("sha256") == sha256(PROPOSAL) if PROPOSAL.is_file() else False,
               RECEIPT.name)
        expect("回执候选门禁上限未越 A-09", r.get("gateCeiling") == "DESIGN_APPROVED", RECEIPT.name)

    check_logs = sorted(EVID.glob("W15-check-*.log"))
    expect("W15 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W15-check-*.log")
    red_logs = sorted(EVID.glob("W15-ITER-red-auth-*.log"))
    expect("W15 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W15-ITER-red-auth-*.log")
    expect("W15 红测先登记 FAILURES.md", "W15-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    green_logs = sorted(EVID.glob("W15-ITER-green-auth-*.log"))
    # 存在性断言：EXIT_CODE 由命令执行完毕后追加，避免自引用悖论。
    expect("W15 波次复跑留证存在", bool(green_logs), "evidence/W15-ITER-green-auth-*.log")

    old_receipt = json.loads(OLD_RECEIPT.read_text(encoding="utf-8"))
    expect("既有回执签名字段仍为空",
           old_receipt.get("signedBy") is None and old_receipt.get("namedIndependentQA") is None and
           sum(1 for a in old_receipt.get("attendees", []) if a.get("name") is None) == 5,
           "authorization-receipt.CANDIDATE.json")
    expect("qa_attest.py 机读通道未放宽", sha256(QA_ATTEST) == QA_ATTEST_SHA256, "scripts/qa_attest.py")
    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    qa = evidence.get("independent_qa", {})
    expect("EVIDENCE.json.independent_qa 未被改写",
           qa.get("status") == "pass" and qa.get("actor") == "independent-qa-agent" and
           qa.get("evidence_sha256") == sha256(EVID / "INDEPENDENT-QA-AGENT-REPORT.md"),
           "EVIDENCE.json")
    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("STATE 仍为 qa_pass 且未阻塞", state.get("status") == "qa_pass" and
           state.get("qa_actor") == "independent-qa-agent" and state.get("blocked") is False,
           "STATE.json")
    old = json.loads(OLD_LOOP.read_text(encoding="utf-8"))
    expect("gate_state.current 未再提升（A-09 上限）",
           old["gate_state"]["current"] == "DESIGN_APPROVED", "ontology-split/LOOP.yaml:19")
    old_text = OLD_LOOP.read_text(encoding="utf-8")
    expect("agent_must_not 原文保留", '"充当独立 QA"' in old_text, "ontology-split/LOOP.yaml:70-76")
    expect("owner_activated 仍 BLOCKED",
           old["gate_state"]["wave_unlock"]["owner_activated"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:53-60")
    expect("wave_0 仍 BLOCKED",
           old["gate_state"]["wave_unlock"]["wave_0"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:53-60")
    index_text = INDEX.read_text(encoding="utf-8")
    expect("五个 ONTO1 合同在册",
           all(f'"CTR-ONTO1-{c}-001"' in index_text for c in
               ("ABOX", "LAYERS", "SKOS", "SHACL", "PROJECTION")), "CONTRACT_INDEX.yaml")
    expect("四条 migration_status 为 W17 授权终态",
           index_text.count('"migration_status": "superseded_by_kert"') == 4, "CONTRACT_INDEX.yaml")
    expect("权威形状源哈希未变", sha256(SHAPE) == SHAPE_SHA256, "l1-abox-authority.shacl.ttl")
    expect("形状哈希仍与 manifest 一致",
           json.loads(MANIFEST.read_text(encoding="utf-8"))
           .get("source_hashes", {}).get("CTR-ONTO1-SHACL-001") == SHAPE_SHA256,
           "generated/manifest.json")
    loop_spec = json.loads((LOOP / "LOOP.yaml").read_text(encoding="utf-8"))
    expect("scope 仍含授权白名单",
           all(e in loop_spec["scope"]["include"] for e in
               ("specs/", "adapters/**", "modules/semantic-runtime/**", "apps/api/**",
                "loops/ONTO1-ontology-split/LOOP.yaml")), "LOOP.yaml.scope.include")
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
    print(f"W15-auth-proposal-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
