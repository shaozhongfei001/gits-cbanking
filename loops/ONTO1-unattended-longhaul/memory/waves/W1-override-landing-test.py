#!/usr/bin/env python3
"""W1 ITER 红测：Owner 点名决议覆盖是否已落盘且红线未破（fail-closed）。"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
AUTH = ROOT / "docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md"
RECEIPT = LOOP / "memory/authorization-receipt.CANDIDATE.json"
STATE = LOOP / "STATE.json"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"
CONTRACTS = ROOT / "specs/CONTRACT_INDEX.yaml"

VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    text = AUTH.read_text(encoding="utf-8") if AUTH.is_file() else ""
    for token in ("OWNER_OVERRIDE_20261216", "邵钟飞", "不删除", "不代签", "不记 `QA_PASS`"):
        checks.append((f"§6 决议登记含 {token}", token in text, str(AUTH)))

    if RECEIPT.is_file():
        receipt = json.loads(RECEIPT.read_text(encoding="utf-8"))
        checks.append(("回执 A-03 已按 Owner 决议覆盖",
                       receipt.get("authorizationScope", {}).get("A-03") == "OVERRIDDEN_BY_OWNER_DECISION",
                       "authorizationScope.A-03"))
        checks.append(("回执含 override_record", bool(receipt.get("override_record")), "override_record"))
        checks.append(("回执未伪造签名", receipt.get("signedBy") is None, "signedBy"))
    else:
        checks.append(("回执存在", False, str(RECEIPT)))

    state = json.loads(STATE.read_text(encoding="utf-8"))
    checks.append(("Loop 已解除阻塞或进入独立判定态", state.get("status") in {"in_progress", "ready_for_independent_qa", "qa_pass"} and state.get("blocked") is False,
                   "STATE.json.status/blocked"))
    checks.append(("qa_actor 为空或经授权的独立智能体（不代签独立 QA）", state.get("qa_actor") in (None, "independent-qa-agent"), "STATE.json.qa_actor"))

    veto = VETO.read_text(encoding="utf-8").splitlines()
    for line_no, expected in VETO_LINES.items():
        checks.append((f"hard veto 第 {line_no} 行原文保留",
                       len(veto) >= line_no and veto[line_no - 1] == expected,
                       f"{VETO.relative_to(ROOT)}:{line_no}"))

    contracts = CONTRACTS.read_text(encoding="utf-8")
    checks.append(("未自造 migration_status 词汇（W17 授权终态）",
                   contracts.count('"migration_status": "superseded_by_kert"') == 4
                   and contracts.count('"migration_status"') == 4,
                   "specs/CONTRACT_INDEX.yaml"))

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W1-override-landing-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
