#!/usr/bin/env python3
"""W7 ITER 红测：S4 回滚预案演练的可重放性与红线不变式。"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
WAVES = LOOP / "memory/waves"
EVID = LOOP / "evidence"
INDEX = ROOT / "specs/CONTRACT_INDEX.yaml"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"
TBOX = ROOT / "specs/semantic/gits-core.owl.ttl"
SCRIPT = WAVES / "W7-rollback-rehearsal.py"
TABLE = WAVES / "W7-S4-REHEARSAL-TABLE.md"

VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    expect("W7 PLAN 已落盘", "预期红测" in (WAVES / "W7-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W7-PLAN.md").is_file() else False, "W7-PLAN.md")
    expect("演练脚本存在", SCRIPT.is_file(), str(SCRIPT))
    if SCRIPT.is_file():
        code = SCRIPT.read_text(encoding="utf-8")
        expect("演练声明 SIMULATION_ONLY", "SIMULATION_ONLY" in code, "W7-rollback-rehearsal.py")
        expect("演练只读 L1/投影实例",
               "layer-L1.json" in code and "projection-L1-GITS.json" in code,
               "W7-rollback-rehearsal.py")
        expect("演练含漂移注入与回滚步骤",
               "drifted" in code and "restored" in code, "W7-rollback-rehearsal.py")

    expect("S4 演练对照表存在", TABLE.is_file(), str(TABLE))
    if TABLE.is_file():
        text = TABLE.read_text(encoding="utf-8")
        for marker, label in (
            ("回滚", "对照表含回滚预案"),
            ("NOT_EFFECTIVE", "对照表声明候选未生效"),
            ("HUMAN_GATE", "对照表披露 HUMAN_GATE"),
            ("semantic-consumption", "对照表披露语义消费独立判定"),
            ("owner_activated", "对照表声明 owner_activated 仍 BLOCKED"),
            ("不得当通过", "对照表声明不得当通过"),
            ("INCONCLUSIVE", "对照表声明 INCONCLUSIVE 口径"),
        ):
            expect(label, marker in text, "W7-S4-REHEARSAL-TABLE.md")
        expect("对照表无证据项一律 NOT_EVALUATED", text.count("NOT_EVALUATED") >= 5,
               "W7-S4-REHEARSAL-TABLE.md")
        expect("对照表无 QA_PASS 签署", "QA_PASS" not in text, "W7-S4-REHEARSAL-TABLE.md")
        expect("对照表不改独立判定", "G-1" in text or "独立执行者" in text,
               "W7-S4-REHEARSAL-TABLE.md")

    logs = sorted(EVID.glob("W7-rollback-rehearsal-*.log"))
    expect("演练留证存在", bool(logs), "evidence/W7-rollback-rehearsal-*.log")
    if logs:
        body = logs[-1].read_text(encoding="utf-8")
        expect("演练 PASS 且 exit=0",
               "W7-rollback-rehearsal: PASS" in body and "EXIT_CODE=0" in body, logs[-1].name)
        for marker in ("SIMULATION_ONLY", "DRIFT_DETECTED=True", "ROLLBACK_CONSISTENT=True",
                       "REPLAY_DETERMINISTIC=True", "BEFORE_PIN_HASH="):
            expect(f"留证含 {marker.split('=')[0]}", marker in body, logs[-1].name)
        match = re.search(r"TRACE_SHA256=([0-9a-f]{64})", body)
        expect("留证含 TRACE_SHA256", bool(match), logs[-1].name)
        if match and SCRIPT.is_file():
            spec = importlib.util.spec_from_file_location("w7_rehearsal", SCRIPT)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            expect("TRACE_SHA256 可独立重算（非空转）", module.digest(module.trace()) == match.group(1),
                   "W7-rollback-rehearsal.py.digest(trace())")

    check_logs = sorted(EVID.glob("W7-check-*.log"))
    expect("W7 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W7-check-*.log")
    red_logs = sorted(EVID.glob("W7-ITER-red-s4-*.log"))
    expect("W7 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W7-ITER-red-s4-*.log")
    expect("W7 红测先登记 FAILURES.md",
           "W7-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"), "FAILURES.md")

    index = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = {c["id"] for c in index["contracts"]}
    for cid in ("CTR-ONTO1-ABOX-001", "CTR-ONTO1-LAYERS-001", "CTR-ONTO1-SKOS-001",
                "CTR-ONTO1-SHACL-001", "CTR-ONTO1-PROJECTION-001"):
        expect(f"合同仍在册 {cid}", cid in ids, "CONTRACT_INDEX.yaml")
    manifest = json.loads((ROOT / "generated/manifest.json").read_text(encoding="utf-8"))
    generated = ROOT / "generated/ontology/l1-abox-projection.schema.json"
    expect("W6 制品哈希仍一致",
           manifest.get("generated_hashes", {}).get("ontology/l1-abox-projection.schema.json")
           == hashlib.sha256(generated.read_bytes()).hexdigest(), "manifest.generated_hashes")
    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("qa_actor 为空或经授权的独立智能体", state.get("qa_actor") in (None, "independent-qa-agent"), "STATE.json.qa_actor")
    expect("Loop 状态合法且未阻塞",
           state.get("status") in {"in_progress", "ready_for_independent_qa", "qa_pass"} and state.get("blocked") is False, "STATE.json")
    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    expect("QA_PASS 仅由独立智能体记录", (evidence.get("independent_qa", {}).get("status") != "pass" or evidence.get("independent_qa", {}).get("actor") == "independent-qa-agent"), "EVIDENCE.json")
    receipt = json.loads((LOOP / "memory/authorization-receipt.CANDIDATE.json").read_text(encoding="utf-8"))
    expect("未伪造签名", receipt.get("signedBy") is None, "authorization-receipt.signedBy")
    old_loop = json.loads((ROOT / "loops/ONTO1-ontology-split/LOOP.yaml").read_text(encoding="utf-8"))
    expect("gate_state.current 为历史态或 A-09 上限", old_loop["gate_state"]["current"] in {"RETURN_TO_HLD", "DESIGN_APPROVED"},
           "ontology-split/LOOP.yaml:19")
    expect("基线本体哈希未漂移",
           hashlib.sha256(TBOX.read_bytes()).hexdigest().startswith("705578d6324abd0c"), "gits-core.owl.ttl")
    expect("四条 migration_status 为 W17 授权终态",
           INDEX.read_text(encoding="utf-8").count('"migration_status": "superseded_by_kert"') == 4,
           "CONTRACT_INDEX.yaml")
    loop_scope = json.loads((LOOP / "LOOP.yaml").read_text(encoding="utf-8"))
    expect("LOOP scope 为历史态或 W8 授权扩展态",
           loop_scope["scope"]["include"] in (
               ["docs/dispatch/", "loops/ONTO1-unattended-longhaul/",
                "specs/", "docs/adr/", "../Leibniz-KERT/specs/ontology/"],
               ["docs/dispatch/", "loops/ONTO1-unattended-longhaul/", "specs/", "docs/adr/",
                "../Leibniz-KERT/specs/ontology/", "modules/semantic-runtime/**", "apps/api/**",
                "adapters/**", "loops/ONTO1-ontology-split/LOOP.yaml"]),
           "LOOP.yaml.scope.include")
    expect("W5 判定表仍在", (WAVES / "W5-ACCEPTANCE-TABLE.md").is_file(), "W5-ACCEPTANCE-TABLE.md")
    expect("W6 处置表仍在", (WAVES / "W6-S4-CONSUMPTION-TABLE.md").is_file(),
           "W6-S4-CONSUMPTION-TABLE.md")
    veto = VETO.read_text(encoding="utf-8").splitlines()
    for line_no, expected in VETO_LINES.items():
        expect(f"hard veto 第 {line_no} 行原文保留",
               len(veto) >= line_no and veto[line_no - 1] == expected, f"三方评审:{line_no}")

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W7-s4-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
