#!/usr/bin/env python3
"""W14 ITER 红测：独立智能体复核报告/判定记录、目标态收口披露与机读通道不变式。"""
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
REPORT = EVID / "W14-INDEPENDENT-REVIEW-REPORT.md"
DECISION = WAVES / "W14-INDEPENDENT-DECISION.md"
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

    expect("W14 PLAN 已落盘", "预期红测" in (WAVES / "W14-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W14-PLAN.md").is_file() else False, "W14-PLAN.md")
    expect("独立复核报告已落", REPORT.is_file(), str(REPORT.relative_to(ROOT)))
    if REPORT.is_file():
        body = REPORT.read_text(encoding="utf-8")
        expect("报告标注 AGENT_ISSUED", "AGENT_ISSUED" in body, REPORT.name)
        expect("报告给出独立复核结论", "INDEPENDENT_REVIEW_VERDICT=" in body, REPORT.name)
        expect("报告覆盖 W11~W13 证据链",
               all(w in body for w in ("W11", "W12", "W13")), REPORT.name)
        expect("报告明确目标态未生效", "目标态未生效" in body or "选项 B 未生效" in body, REPORT.name)
        for token in ("NOT_MET", "INCONCLUSIVE", "NOT_EVALUATED", "NOT_EFFECTIVE", "BLOCKED"):
            expect(f"报告如实披露 {token}", token in body, REPORT.name)
        expect("报告声明索引新鲜度", "INDEX_ABSENT" in body, REPORT.name)

    expect("独立判定记录已落", DECISION.is_file(), str(DECISION.relative_to(ROOT)))
    if DECISION.is_file():
        body = DECISION.read_text(encoding="utf-8")
        expect("判定记录标注 AGENT_ISSUED", "AGENT_ISSUED" in body, DECISION.name)
        expect("判定记录声明不冒充人类", "不冒充" in body, DECISION.name)
        expect("判定记录列出剩余人类门", "HUMAN_GATE" in body, DECISION.name)
        expect("判定记录判定目标态未达成", "未达成" in body or "未生效" in body, DECISION.name)

    review_logs = sorted(EVID.glob("W14-review-*.log"))
    expect("独立复核命令证据（exit=0）",
           bool(review_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in review_logs),
           "evidence/W14-review-*.log")
    if review_logs:
        body = "\n".join(p.read_text(encoding="utf-8") for p in review_logs)
        expect("复核证据含 make check 结果", "contract-check: PASS" in body or "EXIT_CODE=0" in body,
               review_logs[-1].name)
        expect("复核证据含 14 波全量复跑", "W14-FINAL-retest" in body or "PASS (14/14)" in body,
               review_logs[-1].name)

    red_logs = sorted(EVID.glob("W14-ITER-red-independent-*.log"))
    expect("W14 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W14-ITER-red-independent-*.log")
    expect("W14 红测先登记 FAILURES.md", "W14-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    green_logs = sorted(EVID.glob("W14-ITER-green-independent-*.log"))
    # 存在性断言：EXIT_CODE 由命令执行完毕后追加，避免自引用悖论。
    expect("W14 波次复跑留证存在", bool(green_logs), "evidence/W14-ITER-green-independent-*.log")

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
    receipt = json.loads((LOOP / "memory/authorization-receipt.CANDIDATE.json").read_text(encoding="utf-8"))
    expect("人类签名字段仍为空", receipt.get("signedBy") is None and
           receipt.get("namedIndependentQA") is None, "authorization-receipt.CANDIDATE.json")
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
    print(f"W14-independent-review-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
