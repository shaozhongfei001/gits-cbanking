#!/usr/bin/env python3
"""W2 ITER 红测：S1.5 合同先行链可机读前置是否齐备且红线未破（fail-closed）。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
WAVES = LOOP / "memory/waves"
ADR = ROOT / "docs/dispatch/ONTO1-S1.5-ADR候选草案-V1.0-CANDIDATE.md"
DELTA = ROOT / "docs/dispatch/ONTO1-S1.5-合同影响面与合同源差分-V1.0-CANDIDATE.md"
GATES = WAVES / "W2-S15-GATE-TABLE.md"
MANIFEST = WAVES / "W2-artifacts.json"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"

VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}


def content(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    expect("W2 PLAN 含预期红测", "预期红测" in content(WAVES / "W2-PLAN.md"), "W2-PLAN.md")

    adr = content(ADR)
    for token in ("OPTION_B", "CANDIDATE", "PROVENANCE.md:66", "不代签"):
        expect(f"ADR 候选草案含 {token}", token in adr, ADR.name)

    delta = content(DELTA)
    for token in ("CTR-DATA-002", "CTR-MAP-001", "CTR-DATA-003", "CTR-DATA-004",
                  "explicit_migration", "不引入新状态词汇"):
        expect(f"合同影响面/差分含 {token}", token in delta, DELTA.name)

    gates = content(GATES)
    for stage in ("S1.5", "S2", "S3", "S4", "S5", "S6", "S7"):
        expect(f"阶段 Gate 判定表覆盖 {stage}", stage in gates, GATES.name)
    expect("判定表登记机读命令口径", "record_gate.py" in gates, GATES.name)

    if MANIFEST.is_file():
        manifest = json.loads(content(MANIFEST))
        items = manifest.get("artifacts", {})
        revisions = manifest.get("artifact_revisions", [])
        expect("材料清单条目数 >= 4", len(items) >= 4, "W2-artifacts.json")
        for rel, digest in items.items():
            target = ROOT / rel
            actual = hashlib.sha256(target.read_bytes()).hexdigest() if target.is_file() else ""
            chain = [r for r in revisions if r.get("file") == rel]
            revised = (any(r.get("previous_sha256") == digest for r in chain)
                       and any(r.get("current_sha256") == actual for r in chain))
            expect(f"冻结哈希一致或已登记 revision {pathlib.Path(rel).name}",
                   actual == digest or revised, rel)
    else:
        expect("材料清单存在", False, "W2-artifacts.json")

    state = json.loads(content(LOOP / "STATE.json"))
    expect("Loop 处于合法状态", state.get("status") in {"in_progress", "ready_for_independent_qa", "qa_pass"}, "STATE.json.status")
    expect("qa_actor 为空或经授权的独立智能体", state.get("qa_actor") in (None, "independent-qa-agent"), "STATE.json.qa_actor")
    evidence = json.loads(content(LOOP / "EVIDENCE.json"))
    expect("QA_PASS 仅由独立智能体记录", (evidence.get("independent_qa", {}).get("status") != "pass" or evidence.get("independent_qa", {}).get("actor") == "independent-qa-agent"),
           "EVIDENCE.json.independent_qa")

    board = json.loads(content(LOOP / "memory/ROLE_BOARD.yaml"))
    expect("角色板已同步 IN_PROGRESS", board.get("board_status") == "IN_PROGRESS", "ROLE_BOARD.yaml")

    old_loop = json.loads(content(ROOT / "loops/ONTO1-ontology-split/LOOP.yaml"))
    expect("gate_state.current 为历史态或 A-09 上限", old_loop["gate_state"]["current"] in {"RETURN_TO_HLD", "DESIGN_APPROVED"},
           "loops/ONTO1-ontology-split/LOOP.yaml:19")

    spec = json.loads(content(LOOP / "LOOP.yaml"))
    expect("scope 白名单为历史态或 W8 授权扩展态",
           spec["scope"]["include"] in (
               ["docs/dispatch/", "loops/ONTO1-unattended-longhaul/"],
               ["docs/dispatch/", "loops/ONTO1-unattended-longhaul/", "specs/", "docs/adr/",
                "../Leibniz-KERT/specs/ontology/", "modules/semantic-runtime/**", "apps/api/**",
                "adapters/**", "loops/ONTO1-ontology-split/LOOP.yaml"]),
           "LOOP.yaml.scope.include")

    contracts = content(ROOT / "specs/CONTRACT_INDEX.yaml")
    expect("未自造 migration_status 词汇（W17 授权终态）",
           contracts.count('"migration_status"') == 4
           and contracts.count('"migration_status": "superseded_by_kert"') == 4,
           "specs/CONTRACT_INDEX.yaml")

    veto = content(VETO).splitlines()
    for line_no, expected in VETO_LINES.items():
        expect(f"hard veto 第 {line_no} 行原文保留",
               len(veto) >= line_no and veto[line_no - 1] == expected, f"三方评审:{line_no}")

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W2-readiness-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
