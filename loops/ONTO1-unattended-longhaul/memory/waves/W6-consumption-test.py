#!/usr/bin/env python3
"""W6 ITER 红测：L1 A-Box 授权投影合同、S4 消费切换候选材料与红线不变式。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parents[4]
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
WAVES = LOOP / "memory/waves"
EVID = LOOP / "evidence"
INDEX = ROOT / "specs/CONTRACT_INDEX.yaml"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"
TBOX = ROOT / "specs/semantic/gits-core.owl.ttl"
SOURCE = ROOT / "specs/ontology/l1-abox-projection.schema.json"
GENERATED = ROOT / "generated/ontology/l1-abox-projection.schema.json"
POSITIVE = ROOT / "specs/ontology/examples/l1-abox-projection-positive.json"
NEGATIVE = ROOT / "specs/ontology/examples/l1-abox-projection-negative.json"
INSTANCE = ROOT / "specs/ontology/instances/projection-L1-GITS.json"
TABLE = WAVES / "W6-S4-CONSUMPTION-TABLE.md"

NINE_STATES = {"UNKNOWN", "SUPPORTED", "CONFLICT", "STALE", "NOT_APPLICABLE",
               "UNBOUND", "INELIGIBLE", "NEUTRALIZED", "SUPERSEDED"}
VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    expect("W6 PLAN 已落盘", "预期红测" in (WAVES / "W6-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W6-PLAN.md").is_file() else False, "W6-PLAN.md")

    index = json.loads(INDEX.read_text(encoding="utf-8"))
    proj = next((c for c in index["contracts"] if c["id"] == "CTR-ONTO1-PROJECTION-001"), None)
    expect("CTR-ONTO1-PROJECTION-001 已注册", proj is not None, "CONTRACT_INDEX.yaml")
    if proj:
        expect("投影合同 authority_source 指向源",
               proj.get("authority_source") == "specs/ontology/l1-abox-projection.schema.json",
               "authority_source")
        expect("投影合同 kind=json_schema", proj.get("kind") == "json_schema", "kind")
        expect("投影合同归一化目标唯一",
               proj.get("generated") == ["generated/ontology/l1-abox-projection.schema.json"], "generated")
        expect("投影合同复用 CANDIDATE", proj.get("status") == "CANDIDATE", "status")
        expect("投影合同 explicit_migration",
               proj.get("compatibility") == "explicit_migration", "compatibility")
        expect("投影合同 consumers 非空", bool(proj.get("consumers")), "consumers")
        expect("投影合同注记不宣称生效", "NOT_EFFECTIVE" in proj.get("note", ""), "note")

    expect("投影合同源存在", SOURCE.is_file(), str(SOURCE))
    if SOURCE.is_file():
        body = json.loads(SOURCE.read_text(encoding="utf-8"))
        props = body.get("properties", {})
        expect("投影源 $schema=2020-12",
               body.get("$schema") == "https://json-schema.org/draft/2020-12/schema", "$schema")
        expect("投影源根为 object 且封闭",
               body.get("type") == "object" and body.get("additionalProperties") is False,
               "type/additionalProperties")
        expect("投影源必填项完整",
               set(body.get("required", [])) == {
                   "projectionId", "projectionOf", "authorityEntity", "hostingRepo",
                   "consumerBinding", "endpointBinding", "versionIRI", "contentHash",
                   "asOf", "knowledgeState", "status"}, "required")
        expect("projectionOf 锚定权威定义合同",
               props.get("projectionOf", {}).get("const") == "CTR-ONTO1-ABOX-001", "projectionOf")
        expect("GITS 侧只持授权投影",
               props.get("hostingRepo", {}).get("enum") == ["gits-cbanking"], "hostingRepo.enum")
        expect("status 仅 CANDIDATE（不造状态词汇）",
               props.get("status", {}).get("enum") == ["CANDIDATE"], "status.enum")
        expect("knowledgeState 九态复用",
               set(props.get("knowledgeState", {}).get("enum", [])) == NINE_STATES,
               "knowledgeState.enum")
        expect("contentHash 为 64 位十六进制",
               props.get("contentHash", {}).get("pattern") == "^[0-9a-f]{64}$", "contentHash")
        expect("versionIRI 为 uri", props.get("versionIRI", {}).get("format") == "uri", "versionIRI")
        expect("asOf 为 date-time", props.get("asOf", {}).get("format") == "date-time", "asOf")
        expect("合同源无 NOT_EFFECTIVE 状态值",
               "NOT_EFFECTIVE" not in json.dumps(body, ensure_ascii=False), "l1-abox-projection.schema.json")

    expect("归一化制品存在", GENERATED.is_file(), str(GENERATED))
    manifest = json.loads((ROOT / "generated/manifest.json").read_text(encoding="utf-8"))
    if GENERATED.is_file():
        expect("制品哈希入 manifest",
               manifest.get("generated_hashes", {}).get("ontology/l1-abox-projection.schema.json")
               == hashlib.sha256(GENERATED.read_bytes()).hexdigest(), "manifest.generated_hashes")
    if SOURCE.is_file():
        expect("投影源哈希入 manifest",
               manifest.get("source_hashes", {}).get("CTR-ONTO1-PROJECTION-001")
               == hashlib.sha256(SOURCE.read_bytes()).hexdigest(), "manifest.source_hashes")
    catalog = json.loads((ROOT / "generated/contract-catalog.json").read_text(encoding="utf-8"))
    items = catalog if isinstance(catalog, list) else catalog.get("contracts", [])
    expect("投影合同入 contract-catalog",
           any(c.get("id") == "CTR-ONTO1-PROJECTION-001" for c in items), "contract-catalog.json")

    expect("投影正例夹具存在", POSITIVE.is_file(), str(POSITIVE))
    expect("投影负例夹具存在", NEGATIVE.is_file(), str(NEGATIVE))
    expect("GITS 侧投影实例存在", INSTANCE.is_file(), str(INSTANCE))
    if POSITIVE.is_file() and NEGATIVE.is_file() and INSTANCE.is_file() and GENERATED.is_file():
        validator = Draft202012Validator(json.loads(GENERATED.read_text(encoding="utf-8")))
        pos = json.loads(POSITIVE.read_text(encoding="utf-8"))
        neg = json.loads(NEGATIVE.read_text(encoding="utf-8"))
        inst = json.loads(INSTANCE.read_text(encoding="utf-8"))
        pos_errors = list(validator.iter_errors(pos))
        neg_errors = list(validator.iter_errors(neg))
        inst_errors = list(validator.iter_errors(inst))
        expect("投影正例 0 校验错误", not pos_errors, "jsonschema positive")
        expect("投影实例 0 校验错误", not inst_errors, "jsonschema instance")
        expect("投影负例 >0 校验错误（门禁有牙齿）", bool(neg_errors), "jsonschema negative")
        kinds = {e.validator for e in neg_errors}
        expect("负例自造字段被 additionalProperties 拦", "additionalProperties" in kinds, "negative")
        expect("负例越权承载仓被 enum 拦", "enum" in kinds, "negative")
        expect("负例错误锚点被 const 拦", "const" in kinds, "negative")
        expect("负例伪造钉值被 pattern 拦", "pattern" in kinds, "negative")
        expect("正例权威实体与承载仓分列",
               pos.get("authorityEntity") != pos.get("hostingRepo"), "authorityEntity/hostingRepo")
        expect("正例 knowledgeState=UNKNOWN（fail-safe）",
               pos.get("knowledgeState") == "UNKNOWN", "knowledgeState")
        expect("正例/实例均为 CANDIDATE",
               pos.get("status") == inst.get("status") == "CANDIDATE", "status")
        expect("实例锚定权威定义", inst.get("projectionOf") == "CTR-ONTO1-ABOX-001", "projectionOf")

    expect("S4 消费切换处置表存在", TABLE.is_file(), str(TABLE))
    if TABLE.is_file():
        text = TABLE.read_text(encoding="utf-8")
        for marker, label in (
            ("EndpointBinding", "处置表含 EndpointBinding"),
            ("ConsumerBinding", "处置表含 ConsumerBinding"),
            ("versionIRI", "处置表含双侧钉值 versionIRI"),
            ("contentHash", "处置表含双侧钉值 contentHash"),
            ("回滚", "处置表含回滚预案"),
            ("HUMAN_GATE", "处置表披露 HUMAN_GATE"),
            ("NOT_EFFECTIVE", "处置表声明候选未生效"),
            ("semantic-consumption", "处置表披露语义消费缺口"),
            ("owner_activated", "处置表声明 owner_activated 仍 BLOCKED"),
            ("不得当通过", "处置表声明不得当通过"),
            ("INCONCLUSIVE", "处置表声明 INCONCLUSIVE 口径"),
        ):
            expect(label, marker in text, "W6-S4-CONSUMPTION-TABLE.md")
        expect("处置表无证据项一律 NOT_EVALUATED", text.count("NOT_EVALUATED") >= 5,
               "W6-S4-CONSUMPTION-TABLE.md")
        expect("处置表无 QA_PASS 签署", "QA_PASS" not in text, "W6-S4-CONSUMPTION-TABLE.md")
        expect("处置表不改独立判定", "G-1" in text or "独立执行者" in text,
               "W6-S4-CONSUMPTION-TABLE.md")

    logs = sorted(EVID.glob("W6-projection-validator-*.log"))
    expect("W6 夹具校验器留证", bool(logs), "evidence/W6-projection-validator-*.log")
    if logs:
        body = logs[-1].read_text(encoding="utf-8")
        expect("夹具校验器 PASS 且 exit=0",
               "W6-projection-validator: PASS" in body and "EXIT_CODE=0" in body, logs[-1].name)
        expect("留证含正例/实例 0 错",
               "POSITIVE_ERRORS=0" in body and "INSTANCE_ERRORS=0" in body, logs[-1].name)
        expect("留证含 NEGATIVE_ERRORS>0",
               bool(re.search(r"NEGATIVE_ERRORS=[1-9][0-9]*", body)), logs[-1].name)

    for command in ("generate", "check", "contract-verify"):
        logs = sorted(EVID.glob(f"W6-{command}-*.log"))
        expect(f"W6 {command} 证据（exit=0）",
               bool(logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in logs),
               f"evidence/W6-{command}-*.log")

    red_logs = sorted(EVID.glob("W6-ITER-red-consumption-*.log"))
    expect("W6 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W6-ITER-red-consumption-*.log")
    expect("W6 红测先登记 FAILURES.md",
           "W6-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"), "FAILURES.md")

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
    expect("W5 形状合同仍在册", "CTR-ONTO1-SHACL-001" in {c["id"] for c in index["contracts"]},
           "CONTRACT_INDEX.yaml")
    expect("W5 形状源仍在", (ROOT / "specs/ontology/shapes/l1-abox-authority.shacl.ttl").is_file(),
           "shacl.ttl")
    expect("W5 判定表仍在", (WAVES / "W5-ACCEPTANCE-TABLE.md").is_file(), "W5-ACCEPTANCE-TABLE.md")
    veto = VETO.read_text(encoding="utf-8").splitlines()
    for line_no, expected in VETO_LINES.items():
        expect(f"hard veto 第 {line_no} 行原文保留",
               len(veto) >= line_no and veto[line_no - 1] == expected, f"三方评审:{line_no}")

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W6-consumption-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
