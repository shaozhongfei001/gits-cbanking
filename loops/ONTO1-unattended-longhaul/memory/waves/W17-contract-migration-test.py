#!/usr/bin/env python3
"""W17 ITER 红测：合同先行链（KERT 权威源 + 落地态词表）与权威状态不变式。"""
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
CATALOG = ROOT / "generated/contract-catalog.json"
QA_ATTEST = ROOT / "scripts/qa_attest.py"
OBS = ROOT / "evidence/gk-ke-semantic-consumption/observations.json"
RECEIPT = LOOP / "memory/authorization-receipt.FINAL-TARGET.json"
W2_ARTIFACTS = WAVES / "W2-artifacts.json"
KERT_PREFIX = "../Leibniz-KERT/specs/ontology/gits-cbanking/specs/data/"
MIGRATION_IDS = ("CTR-DATA-002", "CTR-MAP-001", "CTR-DATA-003", "CTR-DATA-004")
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

    expect("W17 PLAN 已落盘", "预期红测" in (WAVES / "W17-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W17-PLAN.md").is_file() else False, "W17-PLAN.md")

    index_text = INDEX.read_text(encoding="utf-8")
    index = json.loads(index_text)
    by_id = {c["id"]: c for c in index["contracts"]}
    expect("四条权威源改指 KERT 侧受控副本",
           all(by_id[i]["authority_source"].startswith(KERT_PREFIX) for i in MIGRATION_IDS),
           "CONTRACT_INDEX.yaml")
    expect("四条权威源磁盘可达且内容一致",
           all((ROOT / by_id[i]["authority_source"]).is_file() and
               sha256(ROOT / by_id[i]["authority_source"]) ==
               sha256(ROOT / "specs/data" / pathlib.Path(by_id[i]["authority_source"]).name)
               for i in MIGRATION_IDS), "KERT 只读副本")
    expect("四条 migration_status 推进为既有落地态",
           all(by_id[i].get("migration_status") == "superseded_by_kert" for i in MIGRATION_IDS) and
           index_text.count('"migration_status"') == 4, "CONTRACT_INDEX.yaml")
    expect("migration_target / migration_adr 未改",
           all(by_id[i].get("migration_target") == "Leibniz-KERT" and
               by_id[i].get("migration_adr") == "ADR-0018" for i in MIGRATION_IDS), "CONTRACT_INDEX.yaml")
    expect("ABOX note 已同步 W17 事实",
           "W17" in by_id["CTR-ONTO1-ABOX-001"].get("note", "") and
           "四条既有 migration_status 保持 pending_kert_landing" not in
           by_id["CTR-ONTO1-ABOX-001"].get("note", ""), "CTR-ONTO1-ABOX-001.note")
    expect("五个 ONTO1 合同在册",
           all(f'"CTR-ONTO1-{c}-001"' in index_text for c in
               ("ABOX", "LAYERS", "SKOS", "SHACL", "PROJECTION")), "CONTRACT_INDEX.yaml")

    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    cat = {c["id"]: c for c in catalog["contracts"]}
    expect("generated/contract-catalog.json 同步新权威源",
           all(cat[i]["authority_source"] == by_id[i]["authority_source"] for i in MIGRATION_IDS),
           "generated/contract-catalog.json")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    expect("manifest 源哈希与 KERT 副本一致",
           all(manifest["source_hashes"][i] == sha256(ROOT / by_id[i]["authority_source"])
               for i in MIGRATION_IDS), "generated/manifest.json")
    expect("generated/ 只读纪律", all(not (p.stat().st_mode & 0o222)
                                  for p in (ROOT / "generated").rglob("*") if p.is_file()),
           "generated/")

    for stem in ("W17-generate", "W17-check", "W17-contract-verify"):
        logs = sorted(EVID.glob(f"{stem}-*.log"))
        expect(f"{stem} 命令证据（exit=0）",
               bool(logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in logs),
               f"evidence/{stem}-*.log")

    revisions = json.loads(W2_ARTIFACTS.read_text(encoding="utf-8")).get("artifact_revisions", [])
    w17 = [r for r in revisions if r.get("wave") == "W17"]
    expect("W17 revision 登记覆盖全部口径同步文件", len(w17) >= 10, "W2-artifacts.json")
    expect("revision 当前哈希可复算",
           all(sha256(ROOT / r["file"]) == r["current_sha256"] for r in w17 if (ROOT / r["file"]).is_file())
           and all("OWNER_OVERRIDE_20261216_FINAL" in r.get("authority", "") for r in w17),
           "W2-artifacts.json")
    hist = sorted(p for p in WAVES.glob("W*-test.py") if not p.name.startswith(("W16-", "W17-")))
    expect("历史波次口径已同步落地态词表",
           bool(hist) and all('"migration_status": "superseded_by_kert"' in p.read_text(encoding="utf-8")
                              for p in hist), "memory/waves/W*-test.py")

    red_logs = sorted(EVID.glob("W17-ITER-red-*.log"))
    expect("W17 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W17-ITER-red-*.log")
    expect("W17 红测先登记 FAILURES.md", "W17-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    expect("W17 波次复跑留证存在", bool(sorted(EVID.glob("W17-ITER-green-*.log"))),
           "evidence/W17-ITER-green-*.log")
    expect("W17 载体表已落", (WAVES / "W17-CONTRACT-MIGRATION-TABLE.md").is_file(),
           "W17-CONTRACT-MIGRATION-TABLE.md")

    r = json.loads(RECEIPT.read_text(encoding="utf-8"))
    expect("正式回执 F-03 GRANTED / F-06 DEFERRED",
           r["authorizationScope"]["F-03"] == "GRANTED" and
           r["authorizationScope"]["F-06"] == "DEFERRED", RECEIPT.name)
    expect("回执人类签名字段仍为空",
           r.get("signedBy") is None and r.get("namedIndependentQA") is None, RECEIPT.name)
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
           manifest.get("source_hashes", {}).get("CTR-ONTO1-SHACL-001") == SHAPE_SHA256,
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
    print(f"W17-contract-migration-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
