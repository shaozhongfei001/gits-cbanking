#!/usr/bin/env python3
"""W24 ITER 红测：二次点名授权签名字段誊写、V1~V9 逐项核对与解锁未执行不变式。"""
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
FROZEN_14 = ROOT / "docs/review/ARCH-ONTO-2026-001-rereview-package/14-书面复审决议签署页.md"
AUTH_DOC = ROOT / "docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md"
W22_PROPOSAL = ROOT / "docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md"
W23_LANDING = ROOT / "docs/dispatch/ONTO1-F-06-Owner点名授权落盘登记-V1.0.md"
FORMAL_RECEIPT = LOOP / "memory/authorization-receipt.FINAL-TARGET.json"
CAND_RECEIPT = LOOP / "memory/authorization-receipt.F-06.CANDIDATE.json"
F06_RECEIPT = LOOP / "memory/authorization-receipt.F-06.json"
LANDING = ROOT / "docs/dispatch/ONTO1-F-06-Owner二次点名授权落盘登记-V1.0.md"
ITEMIZED = EVID / "W24-F06-V1-V9-ITEMIZED-REVIEW.md"
QA_ATTEST_SHA256 = "377dc1f27398aee7b1addbbef143f861d7a83fb88956bd1d92effc4573e5e374"
SHAPE_SHA256 = "071c066b215e990e328a01a3cbb74c24e9daedc34db3730c2a0a65bb9046dbab"
AUTH_DOC_SHA256 = "c091ed3b629e93aa24c3723e3c70ad67e6363de283f24a55cb29f01492fbe84e"
OLD_LOOP_SHA256 = "677477330c796f97ea38bba80fd539c51627bebfbc2a2b3aabaf5eb6690f5fcf"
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

    expect("W24 PLAN 已落盘", "预期红测" in (WAVES / "W24-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W24-PLAN.md").is_file() else False, "W24-PLAN.md")

    expect("二次点名授权登记载体已落", LANDING.is_file(), str(LANDING.relative_to(ROOT)))
    if LANDING.is_file():
        body = LANDING.read_text(encoding="utf-8")
        expect("登记载体逐字保留二次授权原文",
               "让解锁继续执行，落盘你提到的四项，signedBy / signedAt 我授权填写" in body, LANDING.name)
        expect("登记载体启用 marker 与覆盖口径",
               "OWNER_OVERRIDE_20261216_F06_FILL" in body and "落盘覆盖" in body and
               "OWNER_REVIEW" in body, LANDING.name)
        expect("登记载体明确机械誊写且不声称独立性",
               "机械誊写" in body and "不声称四席独立性成立" in body, LANDING.name)
        expect("登记载体判定解锁仍不执行",
               "UNLOCK_NOT_EXECUTED" in body and "空白授权" in body and "不代生成" in body,
               LANDING.name)
        expect("登记载体列明四项可执行性",
               all(f"GAP-{i}" in body for i in range(1, 5)) and "KERT" in body and "D4" in body,
               LANDING.name)
        expect("登记载体红线与索引声明",
               all(t in body for t in ("不代签", "不冒充", "qa_attest.py", "gateCeiling=DESIGN_APPROVED",
                                      "原文 PRESERVED", "INDEX_ABSENT")), LANDING.name)

    expect("F-06 正式授权回执已落", F06_RECEIPT.is_file(), str(F06_RECEIPT.relative_to(ROOT)))
    if F06_RECEIPT.is_file():
        r = json.loads(F06_RECEIPT.read_text(encoding="utf-8"))
        expect("正式授权回执为点名授权登记（非解锁）",
               r.get("status") == "OWNER_AUTHORIZED" and r.get("verdict") == "APPROVED" and
               r.get("unlockExecuted") is False and r.get("effectivity") == "NOT_EFFECTIVE",
               F06_RECEIPT.name)
        expect("signedBy / signedAt 按 Owner 授权填写",
               r.get("signedBy") == "邵钟飞" and r.get("signedAt") == "2026-12-16", F06_RECEIPT.name)
        expect("签名字段标注机械誊写 / OWNER_REVIEW / 不等于签署页",
               "机械誊写" in r.get("signatureTranscription", {}).get("note", "") and
               "OWNER_REVIEW" in r.get("signatureTranscription", {}).get("recordType", "") and
               r.get("authorization", {}).get("signaturePageEquivalent") is False, F06_RECEIPT.name)
        expect("四席姓名与独立 QA 具名仍为空",
               all(a.get("name") is None for a in r.get("attendees", [])) and
               r.get("namedIndependentQA") is None, F06_RECEIPT.name)
        naming = r.get("waveUnlockNaming", {})
        expect("7 项 wave_unlock 逐项点名仍全 PENDING",
               len(naming) == 7 and all(v == "PENDING" for v in naming.values()), F06_RECEIPT.name)
        expect("正式授权回执登记四项未落盘", len(r.get("blockingMissing", [])) == 4 and
               r.get("gateCeiling") == "DESIGN_APPROVED", F06_RECEIPT.name)
        expect("候选回执 PRESERVED 且建议页哈希可复算",
               r.get("candidateReceiptPreserved") == str(CAND_RECEIPT.relative_to(ROOT)) and
               r.get("artifacts", [{}])[0].get("sha256") == sha256(W22_PROPOSAL), F06_RECEIPT.name)

    expect("AGENT_ISSUED V1~V9 逐项核对已落", ITEMIZED.is_file(), ITEMIZED.name)
    if ITEMIZED.is_file():
        body = ITEMIZED.read_text(encoding="utf-8")
        expect("逐项核对覆盖 V1~V9 且不宣称 ACCEPTED / Gate / QA_PASS",
               "AGENT_ISSUED" in body and all(f"V{i}" in body for i in range(1, 10)) and
               "不构成" in body and "ACCEPTED" in body and "QA_PASS" in body, ITEMIZED.name)
        expect("逐项核对登记 NOT_MET / INCONCLUSIVE 处置口径",
               all(t in body for t in ("NOT_MET", "INCONCLUSIVE", "F-08", "如实披露")), ITEMIZED.name)

    check_logs = sorted(EVID.glob("W24-check-*.log"))
    expect("W24 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W24-check-*.log")
    red_logs = sorted(EVID.glob("W24-ITER-red-*.log"))
    expect("W24 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W24-ITER-red-*.log")
    expect("W24 红测先登记 FAILURES.md", "W24-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    expect("W24 波次复跑留证存在", bool(sorted(EVID.glob("W24-ITER-green-*.log"))),
           "evidence/W24-ITER-green-*.log")

    cand = json.loads(CAND_RECEIPT.read_text(encoding="utf-8"))
    expect("F-06 候选回执仍为 CANDIDATE / 全 PENDING / 签名字段空",
           cand.get("status") == "CANDIDATE_NOT_EFFECTIVE" and
           cand.get("signedBy") is None and cand.get("signedAt") is None and
           all(v == "PENDING" for v in cand.get("waveUnlockNaming", {}).values()) and
           cand.get("ownerNamedAuthorization", {}).get("unlockExecuted") is False, CAND_RECEIPT.name)
    formal = json.loads(FORMAL_RECEIPT.read_text(encoding="utf-8"))
    expect("FINAL-TARGET 正式回执 F-06 仍 DEFERRED / signedBy 仍为空",
           formal["authorizationScope"]["F-06"] == "DEFERRED" and formal.get("signedBy") is None and
           formal.get("gateCeiling") == "DESIGN_APPROVED", FORMAL_RECEIPT.name)
    expect("FINAL-TARGET artifacts 授权文档哈希可复算",
           formal["artifacts"][1].get("sha256") == sha256(AUTH_DOC), FORMAL_RECEIPT.name)
    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("STATE 仍为 qa_pass / W21 相位 / 未阻塞",
           state.get("status") == "qa_pass" and state.get("current_phase") == "w21_closure_complete" and
           state.get("blocked") is False, "STATE.json")
    board = json.loads((LOOP / "memory/ROLE_BOARD.yaml").read_text(encoding="utf-8"))
    expect("ROLE_BOARD Baton 未交接",
           board["baton"]["wave"] == "W21" and board["baton"]["holder"] == "independent_qa",
           "ROLE_BOARD.yaml")
    expect("授权文档哈希未漂移", sha256(AUTH_DOC) == AUTH_DOC_SHA256, AUTH_DOC.name)
    expect("ontology-split/LOOP.yaml 哈希未漂移", sha256(OLD_LOOP) == OLD_LOOP_SHA256, "ontology-split/LOOP.yaml")
    old = json.loads(OLD_LOOP.read_text(encoding="utf-8"))
    unlock = old["gate_state"]["wave_unlock"]
    expect("gate_state.current 未再提升（A-09 上限）",
           old["gate_state"]["current"] == "DESIGN_APPROVED", "ontology-split/LOOP.yaml:19")
    expect("owner_activated 仍 BLOCKED", unlock["owner_activated"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:60")
    expect("wave_unlock 6 项仍 BLOCKED",
           sum(1 for v in unlock.values() if v.startswith("BLOCKED")) == 6, "ontology-split/LOOP.yaml:53-60")
    expect("agent_must_not 原文保留", '"充当独立 QA"' in OLD_LOOP.read_text(encoding="utf-8"),
           "ontology-split/LOOP.yaml:67-75")
    expect("冻结包 14 哈希未变", sha256(FROZEN_14).startswith("df2933d1e183b9d50e"),
           "rereview-package/14-书面复审决议签署页.md")
    expect("qa_attest.py 机读通道未放宽", sha256(QA_ATTEST) == QA_ATTEST_SHA256, "scripts/qa_attest.py")
    qa = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8")).get("independent_qa", {})
    expect("EVIDENCE.json.independent_qa 未被改写",
           qa.get("status") == "pass" and qa.get("actor") == "independent-qa-agent" and
           qa.get("evidence_sha256") == sha256(EVID / "INDEPENDENT-QA-AGENT-REPORT.md"), "EVIDENCE.json")
    expect("W22/W23 载体仍在", W22_PROPOSAL.is_file() and W23_LANDING.is_file() and
           (EVID / "W23-F06-UNLOCK-GAP-REVIEW.md").is_file(), "W22/W23 载体")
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
    print(f"W24-f06-second-authorization-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
