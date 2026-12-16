#!/usr/bin/env python3
"""W3 ITER 红测：L1 A-Box 权威合同先行链是否完整且红线未破（fail-closed）。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import stat
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
WAVES = LOOP / "memory/waves"
AUTH = ROOT / "docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md"
INDEX = ROOT / "specs/CONTRACT_INDEX.yaml"
SOURCE = ROOT / "specs/ontology/l1-abox-authority.schema.json"
NORMALIZED = ROOT / "generated/ontology/l1-abox-authority.schema.json"
MANIFEST = ROOT / "generated/manifest.json"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"

VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    auth = AUTH.read_text(encoding="utf-8")
    expect("Owner 连续开发决议已落盘", "OWNER_CONTINUE_20261216" in auth, "授权文档 §8")
    spec = json.loads((LOOP / "LOOP.yaml").read_text(encoding="utf-8"))
    for path in ("specs/", "docs/adr/", "../Leibniz-KERT/specs/ontology/"):
        expect(f"scope 含 {path}", path in spec["scope"]["include"], "LOOP.yaml.scope.include")

    index = json.loads(INDEX.read_text(encoding="utf-8"))
    entry = next((c for c in index["contracts"] if c["id"] == "CTR-ONTO1-ABOX-001"), None)
    expect("合同条目已注册", entry is not None, "CONTRACT_INDEX.yaml")
    if entry:
        expect("复用 CANDIDATE 词汇", entry.get("status") == "CANDIDATE", "CTR-ONTO1-ABOX-001.status")
        expect("兼容级别 explicit_migration", entry.get("compatibility") == "explicit_migration", "compatibility")
        expect("权威源注册正确",
               entry.get("authority_source") == "specs/ontology/l1-abox-authority.schema.json",
               "authority_source")
        expect("生成目标唯一且正确",
               entry.get("generated") == ["generated/ontology/l1-abox-authority.schema.json"], "generated")

    if SOURCE.is_file():
        schema = json.loads(SOURCE.read_text(encoding="utf-8"))
        expect("JSON Schema 2020-12", schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema", "$schema")
        expect("根为 object", schema.get("type") == "object", "type")
        expect("A-Box 权威字段齐备",
               all(k in schema.get("properties", {}) for k in
                   ("authorityEntity", "hostingRepo", "sourceIdentifier", "knowledgeState", "evidenceRef")),
               "properties")
        expect("字段为 fail-closed 必填", len(schema.get("required", [])) >= 5, "required")
    else:
        expect("权威源文件存在", False, str(SOURCE))

    expect("归一化制品已生成", NORMALIZED.is_file(), str(NORMALIZED))
    if SOURCE.is_file() and NORMALIZED.is_file():
        expect("制品与权威源内容一致",
               json.loads(SOURCE.read_text(encoding="utf-8")) == json.loads(NORMALIZED.read_text(encoding="utf-8")),
               "generate 归一化")
        expect("generated 只读位",
               not (NORMALIZED.stat().st_mode & stat.S_IWUSR), "generated 文件权限")

    if MANIFEST.is_file():
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        expect("manifest 记录新合同源哈希",
               "CTR-ONTO1-ABOX-001" in manifest.get("source_hashes", {}), "manifest.source_hashes")
        expect("manifest 记录新制品哈希",
               "ontology/l1-abox-authority.schema.json" in manifest.get("generated_hashes", {}),
               "manifest.generated_hashes")
        if NORMALIZED.is_file():
            expect("制品哈希与 manifest 一致",
                   manifest.get("generated_hashes", {}).get("ontology/l1-abox-authority.schema.json")
                   == hashlib.sha256(NORMALIZED.read_bytes()).hexdigest(), "generated_hashes")
    else:
        expect("manifest 存在", False, str(MANIFEST))

    logs = sorted((LOOP / "evidence").glob("W3-generate-*.log")) + sorted((LOOP / "evidence").glob("W3-check-*.log"))
    expect("generate/check 证据齐备", len(logs) >= 2 and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in logs),
           "evidence/W3-*.log")

    expect("W3 PLAN 已落盘", "预期红测" in (WAVES / "W3-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W3-PLAN.md").is_file() else False, "W3-PLAN.md")

    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("qa_actor 为空或经授权的独立智能体", state.get("qa_actor") in (None, "independent-qa-agent"), "STATE.json.qa_actor")
    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    expect("QA_PASS 仅由独立智能体记录", (evidence.get("independent_qa", {}).get("status") != "pass" or evidence.get("independent_qa", {}).get("actor") == "independent-qa-agent"), "EVIDENCE.json")
    receipt = json.loads((LOOP / "memory/authorization-receipt.CANDIDATE.json").read_text(encoding="utf-8"))
    expect("未伪造签名", receipt.get("signedBy") is None, "authorization-receipt.signedBy")
    old_loop = json.loads((ROOT / "loops/ONTO1-ontology-split/LOOP.yaml").read_text(encoding="utf-8"))
    expect("gate_state.current 为历史态或 A-09 上限", old_loop["gate_state"]["current"] in {"RETURN_TO_HLD", "DESIGN_APPROVED"}, "ontology-split/LOOP.yaml:19")
    expect("四条 migration_status 为 W17 授权终态",
           INDEX.read_text(encoding="utf-8").count('"migration_status": "superseded_by_kert"') == 4
           and INDEX.read_text(encoding="utf-8").count('"migration_status"') == 4,
           "CONTRACT_INDEX.yaml")
    veto = VETO.read_text(encoding="utf-8").splitlines()
    for line_no, expected in VETO_LINES.items():
        expect(f"hard veto 第 {line_no} 行原文保留",
               len(veto) >= line_no and veto[line_no - 1] == expected, f"三方评审:{line_no}")

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W3-contract-chain-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
