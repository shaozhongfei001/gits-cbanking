#!/usr/bin/env python3
"""W20 ITER 红测：投影/KERT 权威实例生效登记、钉值重钉与权威状态不变式。"""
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
KERT_AUTH = ROOT / "../Leibniz-KERT/specs/ontology/l1-abox-authority/L1-ABOX-AUTHORITY.json"
KERT_LANDING = ROOT / "../Leibniz-KERT/specs/ontology/l1-abox-authority/LANDING.md"
REGISTRY = WAVES / "W20-EFFECTIVITY-REGISTRY.json"
VERIFIER = WAVES / "W20-effectivity-verify.py"
REGISTRATION = EVID / "W20-EFFECTIVITY-REGISTRATION.md"
TABLE = WAVES / "W20-EFFECTIVITY-TABLE.md"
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

    expect("W20 PLAN 已落盘", "预期红测" in (WAVES / "W20-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W20-PLAN.md").is_file() else False, "W20-PLAN.md")
    expect("机读生效登记已落", REGISTRY.is_file(), REGISTRY.name)
    if REGISTRY.is_file():
        r = json.loads(REGISTRY.read_text(encoding="utf-8"))
        expect("登记态为授权范围内生效",
               r.get("effectivity") == "EFFECTIVE_WITHIN_AUTHORIZED_SCOPE", REGISTRY.name)
        expect("登记含授权 marker 与 F-04 范围",
               r.get("authorization", {}).get("marker") == "OWNER_OVERRIDE_20261216_FINAL" and
               "F-04" in r.get("authorization", {}).get("scope", ""), REGISTRY.name)
        expect("登记含投影与 KERT 权威实例对象",
               all(k in r.get("registeredObjects", {}) for k in ("projection", "kertAuthorityInstance")),
               REGISTRY.name)
        pins = r.get("consumerPinRebinding", {}).get("pins", {})
        expect("钉值重钉含四项双侧值",
               all(k in pins for k in ("versionIRI", "contentHash", "endpointBinding", "consumerBinding")),
               REGISTRY.name)
        expect("钉值重钉哈希可复算", bool(r.get("consumerPinRebinding", {}).get("pinSha256")),
               REGISTRY.name)
        disc = r.get("disclosure", {})
        expect("登记如实披露 F-08 与未闭合项",
               disc.get("semantic-consumption") == "NOT_MET" and
               disc.get("gate-injection-tests") == "INCONCLUSIVE" and
               disc.get("CQ_R_15") == "NOT_EVALUATED" and
               disc.get("owner_activated") == "BLOCKED" and
               disc.get("production_ready") == "NO" and
               disc.get("index_freshness") == "INDEX_ABSENT", REGISTRY.name)
        expect("登记不改门禁上限", r.get("gateCeiling") == "DESIGN_APPROVED", REGISTRY.name)

    expect("机读核验脚本已落", VERIFIER.is_file(), VERIFIER.name)
    verify_logs = sorted(EVID.glob("W20-effectivity-verify-*.log"))
    joined = "\n".join(p.read_text(encoding="utf-8") for p in verify_logs)
    expect("机读核验命令证据（exit=0）",
           bool(verify_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in verify_logs),
           "evidence/W20-effectivity-verify-*.log")
    expect("核验结论与不变式具名输出",
           all(t in joined for t in ("EFFECTIVITY_VERIFY=PASS", "PINS_CONSISTENT=True",
                                     "SCHEMA_UNINVENTED_FIELDS=True", "DUAL_PIN_GATE_CLEAN=True")),
           "W20-effectivity-verify")

    expect("生效登记载体已落", REGISTRATION.is_file(), REGISTRATION.name)
    if REGISTRATION.is_file():
        body = REGISTRATION.read_text(encoding="utf-8")
        expect("载体为授权态登记且原文保留",
               "EFFECTIVE_WITHIN_AUTHORIZED_SCOPE" in body and "PRESERVED" in body, REGISTRATION.name)
        expect("载体声明不代签不冒充", "不代签" in body and "不冒充" in body, REGISTRATION.name)
    landing = KERT_LANDING.read_text(encoding="utf-8")
    expect("KERT LANDING 追加 W20 生效登记段", "W20 生效登记" in landing, "KERT LANDING.md")
    expect("KERT LANDING 历史原文保留",
           "CANDIDATE" in landing and "NOT_EFFECTIVE" in landing and "权威迁入未生效" in landing,
           "KERT LANDING.md")

    check_logs = sorted(EVID.glob("W20-check-*.log"))
    expect("W20 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W20-check-*.log")
    expect("W20 载体表已落", TABLE.is_file(), TABLE.name)
    red_logs = sorted(EVID.glob("W20-ITER-red-*.log"))
    expect("W20 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W20-ITER-red-*.log")
    expect("W20 红测先登记 FAILURES.md", "W20-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    expect("W20 波次复跑留证存在", bool(sorted(EVID.glob("W20-ITER-green-*.log"))),
           "evidence/W20-ITER-green-*.log")

    receipt = json.loads(RECEIPT.read_text(encoding="utf-8"))
    expect("回执 F-04/F-07/F-08 GRANTED、F-06 DEFERRED",
           all(receipt["authorizationScope"][k] == "GRANTED" for k in ("F-04", "F-07", "F-08")) and
           receipt["authorizationScope"]["F-06"] == "DEFERRED", RECEIPT.name)
    expect("回执人类签名字段仍为空",
           receipt.get("signedBy") is None and receipt.get("namedIndependentQA") is None, RECEIPT.name)
    expect("合同实例未发明 effective 字段 / 新状态",
           json.loads(PROJECTION.read_text(encoding="utf-8")).get("status") == "CANDIDATE" and
           "effective" not in json.loads(PROJECTION.read_text(encoding="utf-8")) and
           json.loads(KERT_AUTH.read_text(encoding="utf-8")).get("status") == "CANDIDATE",
           "projection-L1-GITS.json / L1-ABOX-AUTHORITY.json")
    expect("W19 独立判定记录仍在",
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
    print(f"W20-effectivity-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
