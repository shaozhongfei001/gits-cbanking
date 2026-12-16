#!/usr/bin/env python3
"""W5 ITER 红测：SHACL 形状合同、正负例夹具、验收判定表与门禁复验是否机读可证且红线未破。"""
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
SHAPE = ROOT / "specs/ontology/shapes/l1-abox-authority.shacl.ttl"
POSITIVE = ROOT / "specs/ontology/examples/l1-abox-positive.json"
NEGATIVE = ROOT / "specs/ontology/examples/l1-abox-negative.json"
TABLE = WAVES / "W5-ACCEPTANCE-TABLE.md"
SCHEMA = ROOT / "generated/ontology/l1-abox-authority.schema.json"

VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    expect("W5 PLAN 已落盘", "预期红测" in (WAVES / "W5-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W5-PLAN.md").is_file() else False, "W5-PLAN.md")

    index = json.loads(INDEX.read_text(encoding="utf-8"))
    shacl = next((c for c in index["contracts"] if c["id"] == "CTR-ONTO1-SHACL-001"), None)
    expect("CTR-ONTO1-SHACL-001 已注册", shacl is not None, "CONTRACT_INDEX.yaml")
    if shacl:
        expect("SHACL 权威源指向形状源",
               shacl.get("authority_source") == "specs/ontology/shapes/l1-abox-authority.shacl.ttl",
               "authority_source")
        expect("SHACL 合同 kind=turtle", shacl.get("kind") == "turtle", "kind")
        expect("SHACL 合同 generated=[]", shacl.get("generated") == [], "generated")
        expect("SHACL 合同复用 CANDIDATE", shacl.get("status") == "CANDIDATE", "status")
        expect("SHACL 合同 explicit_migration",
               shacl.get("compatibility") == "explicit_migration", "compatibility")
        expect("SHACL 合同 consumers 非空", bool(shacl.get("consumers")), "consumers")

    expect("SHACL 形状源存在", SHAPE.is_file(), str(SHAPE))
    if SHAPE.is_file():
        text = SHAPE.read_text(encoding="utf-8")
        expect("形状前缀声明齐（sh/gits/xsd）",
               all(f"@prefix {p}:" in text for p in ("sh", "gits", "xsd")), "shacl.ttl @prefix")
        for marker, label in (
            ("sh:NodeShape", "形状含 NodeShape"),
            ("sh:targetClass", "形状含 targetClass"),
            ("sh:minCount", "形状含 minCount"),
            ("sh:disjoint", "形状含 disjoint（权威实体≠承载仓）"),
            ("sh:message", "形状含具名 message"),
            ("sh:in", "形状含枚举约束 sh:in"),
        ):
            expect(label, marker in text, "shacl.ttl")
        expect("形状枚举限定 CANDIDATE", '"CANDIDATE"' in text, "shacl.ttl sh:in")
        expect("形状无 PENDING 占位", "PENDING:" not in text, "shacl.ttl")
        expect("Turtle 终止句点", text.rstrip().endswith("."), "shacl.ttl")
        try:
            import rdflib
            from rdflib.namespace import RDF, Namespace

            graph = rdflib.Graph().parse(SHAPE, format="turtle")
            sh_ns = Namespace("http://www.w3.org/ns/shacl#")
            shapes = list(graph.subjects(RDF.type, sh_ns.NodeShape))
            expect("SHACL 形状 Turtle 可解析", True, "rdflib.Graph.parse")
            expect("NodeShape 三元组非空转", len(shapes) >= 1, "rdflib rdf:type sh:NodeShape")
        except Exception as exc:  # 形状不可解析属本波红测项，不得静默放行
            expect("SHACL 形状 Turtle 可解析", False, f"rdflib: {type(exc).__name__}")
            expect("NodeShape 三元组非空转", False, "rdflib rdf:type sh:NodeShape")

    expect("正例夹具存在", POSITIVE.is_file(), str(POSITIVE))
    expect("负例夹具存在", NEGATIVE.is_file(), str(NEGATIVE))
    if POSITIVE.is_file() and NEGATIVE.is_file() and SCHEMA.is_file():
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        pos = json.loads(POSITIVE.read_text(encoding="utf-8"))
        neg = json.loads(NEGATIVE.read_text(encoding="utf-8"))
        pos_errors = list(validator.iter_errors(pos))
        neg_errors = list(validator.iter_errors(neg))
        expect("正例 0 校验错误", not pos_errors, "jsonschema positive")
        expect("负例 >0 校验错误（门禁有牙齿）", bool(neg_errors), "jsonschema negative")
        kinds = {e.validator for e in neg_errors}
        expect("负例自造字段被 additionalProperties 拦", "additionalProperties" in kinds, "negative")
        expect("负例六必填缺一被 required 拦", "required" in kinds, "negative")
        expect("负例权威级别越界被 enum 拦", "enum" in kinds, "negative")
        expect("负例含权威/承载仓混同（sh:disjoint 目标）",
               neg.get("authorityEntity") == neg.get("hostingRepo"), "authorityEntity/hostingRepo")
        expect("正例权威实体与承载仓分列",
               pos.get("authorityEntity") != pos.get("hostingRepo"), "authorityEntity/hostingRepo")
        expect("正例 status=CANDIDATE", pos.get("status") == "CANDIDATE", "status")
        expect("正例 knowledgeState=UNKNOWN（fail-safe）",
               pos.get("knowledgeState") == "UNKNOWN", "knowledgeState")
        expect("负例不引入新状态词汇", neg.get("status") == "CANDIDATE", "status")

    fixture_logs = sorted(EVID.glob("W5-fixture-validator-*.log"))
    expect("夹具校验器留证", bool(fixture_logs), "evidence/W5-fixture-validator-*.log")
    if fixture_logs:
        body = fixture_logs[-1].read_text(encoding="utf-8")
        expect("夹具校验器 PASS 且 exit=0",
               "W5-fixture-validator: PASS" in body and "EXIT_CODE=0" in body, fixture_logs[-1].name)
        expect("留证含 POSITIVE_ERRORS=0", "POSITIVE_ERRORS=0" in body, fixture_logs[-1].name)
        expect("留证含 NEGATIVE_ERRORS>0",
               bool(re.search(r"NEGATIVE_ERRORS=[1-9][0-9]*", body)), fixture_logs[-1].name)

    expect("W5 验收判定表存在", TABLE.is_file(), str(TABLE))
    if TABLE.is_file():
        table = TABLE.read_text(encoding="utf-8")
        expect("CQ1~CQ6 逐项列出", all(f"CQ{i}" in table for i in range(1, 7)), "ACCEPTANCE-TABLE")
        expect("R1~R9 逐项列出", all(f"R{i}" in table for i in range(1, 10)), "ACCEPTANCE-TABLE")
        expect("CQ/R 判定一律 NOT_EVALUATED",
               table.count("NOT_EVALUATED") >= 15, "ACCEPTANCE-TABLE")
        expect("判定表无 QA_PASS 签署", "QA_PASS" not in table, "ACCEPTANCE-TABLE")
        expect("声明 NOT_EVALUATED 不得当通过", "不得当通过" in table, "ACCEPTANCE-TABLE")
        expect("声明 INCONCLUSIVE ≠ 通过", "INCONCLUSIVE" in table and "不计为通过" in table,
               "ACCEPTANCE-TABLE")
        expect("披露 semantic-consumption 就绪缺口", "semantic-consumption" in table, "ACCEPTANCE-TABLE")
        expect("披露 gate-injection-tests 无法判定", "gate-injection-tests" in table, "ACCEPTANCE-TABLE")
        expect("Jena ShaclValidator 缺依赖声明 NOT_EVALUATED",
               "ShaclValidator" in table and "pyshacl" in table, "ACCEPTANCE-TABLE")

    for command in ("generate", "check", "contract-verify", "index-gate-tests"):
        logs = sorted(EVID.glob(f"W5-{command}-*.log"))
        expect(f"W5 {command} 证据（exit=0）",
               bool(logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in logs),
               f"evidence/W5-{command}-*.log")

    manifest = json.loads((ROOT / "generated/manifest.json").read_text(encoding="utf-8"))
    if SHAPE.is_file():
        expect("形状源哈希入 manifest",
               manifest.get("source_hashes", {}).get("CTR-ONTO1-SHACL-001")
               == hashlib.sha256(SHAPE.read_bytes()).hexdigest(), "manifest.source_hashes")
    catalog = json.loads((ROOT / "generated/contract-catalog.json").read_text(encoding="utf-8"))
    items = catalog if isinstance(catalog, list) else catalog.get("contracts", [])
    expect("形状合同入 contract-catalog",
           any(c.get("id") == "CTR-ONTO1-SHACL-001" and c.get("generated") == [] for c in items),
           "contract-catalog.json")

    red_logs = sorted(EVID.glob("W5-ITER-red-acceptance-*.log"))
    expect("W5 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W5-ITER-red-acceptance-*.log")
    expect("W5 红测先登记 FAILURES.md",
           "W5-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"), "FAILURES.md")

    state = json.loads((LOOP / "STATE.json").read_text(encoding="utf-8"))
    expect("qa_actor 为空或经授权的独立智能体", state.get("qa_actor") in (None, "independent-qa-agent"), "STATE.json.qa_actor")
    expect("Loop 状态合法且未阻塞", state.get("status") in {"in_progress", "ready_for_independent_qa", "qa_pass"} and state.get("blocked") is False,
           "STATE.json")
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
    veto = VETO.read_text(encoding="utf-8").splitlines()
    for line_no, expected in VETO_LINES.items():
        expect(f"hard veto 第 {line_no} 行原文保留",
               len(veto) >= line_no and veto[line_no - 1] == expected, f"三方评审:{line_no}")

    for name, ok, loc in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  <- {loc}")
    failed = [name for name, ok, _ in checks if not ok]
    print(f"W5-acceptance-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
