#!/usr/bin/env python3
"""W11 ITER 红测：Jena SHACL 原生验证证据载体、正负例语义一致性与红线不变式。"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

import rdflib
from rdflib.namespace import RDF, Namespace

ROOT = pathlib.Path(__file__).resolve().parents[4]
LOOP = ROOT / "loops/ONTO1-unattended-longhaul"
WAVES = LOOP / "memory/waves"
EVID = LOOP / "evidence"
VETO = ROOT / "docs/governance/ONTO1-三方评审召集规则-DRAFT.md"
OLD_LOOP = ROOT / "loops/ONTO1-ontology-split/LOOP.yaml"
INDEX = ROOT / "specs/CONTRACT_INDEX.yaml"
TBOX = ROOT / "specs/semantic/gits-core.owl.ttl"
SHAPE = ROOT / "specs/ontology/shapes/l1-abox-authority.shacl.ttl"
POS_JSON = ROOT / "specs/ontology/examples/l1-abox-positive.json"
NEG_JSON = ROOT / "specs/ontology/examples/l1-abox-negative.json"
RES = ROOT / "adapters/semantic-jena/src/test/resources/onto1-l1-abox"
POS_TTL = RES / "l1-abox-positive.ttl"
NEG_TTL = RES / "l1-abox-negative.ttl"
JUNIT = ROOT / "adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1L1AboxShapeValidationTest.java"
OBS = ROOT / "evidence/gk-ke-semantic-consumption/observations.json"
GITS = Namespace("https://gientech.com/gits/kno/")
VETO_LINES = {
    36: "| **数据平台方** | L1 A-Box 权威（客户/法人/集团/产品身份）、数据投影 | 数据 Owner（D4）+ 源系统代表 | 涉及 L1 实例权威或投影的决议**不得通过** |",
    62: "| T-8 | 数据投影合同生效（D4 域） | A-Box 权威不可由 GITS/KERT 自定 | 设计 §3.2 |",
    79: "| L1 实例权威 / 投影生效 | **数据平台方** | 设计 §3.2：GITS/KERT 只持授权投影 |",
}
NAMED_CODES = ["ONTOLOGY_AUTHORITY_ENTITY_CONFLATION", "MISSING_SOURCE_IDENTIFIER",
               "ONTOLOGY_AUTHORITY_LEVEL_INVALID", "ONTOLOGY_STATUS_VOCABULARY_VIOLATION",
               "ONTOLOGY_HOSTING_REPO_OUT_OF_OPTION_B", "ONTOLOGY_EVIDENCE_REF_INCOMPLETE"]


def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def term_value(term: rdflib.term.Node) -> str:
    return str(term)


def norm(value: str) -> str:
    return value.replace("Z", "").replace("+00:00", "")


def expand(graph: rdflib.Graph, node: rdflib.term.Node) -> dict:
    out: dict = {}
    for predicate, obj in graph.predicate_objects(node):
        if predicate == RDF.type:
            continue
        key = str(predicate).replace(str(GITS), "")
        out[key] = expand(graph, obj) if isinstance(obj, rdflib.URIRef) else term_value(obj)
    return out


def json_equal(actual: dict, expected: dict) -> bool:
    if set(actual) != set(expected):
        return False
    for key, value in expected.items():
        got = actual[key]
        if isinstance(value, dict):
            if not isinstance(got, dict) or not json_equal(got, value):
                return False
        elif norm(str(got)) != norm(str(value)):
            return False
    return True


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def expect(name: str, ok: bool, loc: str) -> None:
        checks.append((name, ok, loc))

    expect("W11 PLAN 已落盘", "预期红测" in (WAVES / "W11-PLAN.md").read_text(encoding="utf-8")
           if (WAVES / "W11-PLAN.md").is_file() else False, "W11-PLAN.md")

    index_text = INDEX.read_text(encoding="utf-8")
    expect("CTR-ONTO1-SHACL-001 已注册", '"CTR-ONTO1-SHACL-001"' in index_text, "CONTRACT_INDEX.yaml")
    expect("五个 ONTO1 合同在册",
           all(f'"CTR-ONTO1-{c}-001"' in index_text for c in
               ("ABOX", "LAYERS", "SKOS", "SHACL", "PROJECTION")), "CONTRACT_INDEX.yaml")
    shape_text = SHAPE.read_text(encoding="utf-8") if SHAPE.is_file() else ""
    for marker, label in (("sh:targetClass gits:L1AboxAuthorityDefinition", "形状声明目标类"),
                          ("sh:disjoint gits:hostingRepo", "权威/承载仓不混同"),
                          ("sh:closed true", "形状封闭边界"),
                          ("sh:in ( \"Leibniz-KERT\" )", "承载仓限定选项 B")):
        expect(label, marker in shape_text, "l1-abox-authority.shacl.ttl")
    expect("形状含 4 个 NodeShape", shape_text.count("a sh:NodeShape") == 4,
           "l1-abox-authority.shacl.ttl")

    expect("JUnit 原生验证测试已落", JUNIT.is_file(), str(JUNIT.relative_to(ROOT)))
    if JUNIT.is_file():
        text = JUNIT.read_text(encoding="utf-8")
        for marker, label in (("ShaclValidator", "使用真实 Jena ShaclValidator"),
                              ("Shapes.parse", "解析权威形状"),
                              ("targetNodeCount", "目标节点数非空转守卫"),
                              ("conforms()", "conforms 判定"),
                              ("JenaSemanticRepositoryAdapter", "生产 adapter 路径一致")):
            expect(label, marker in text, "Onto1L1AboxShapeValidationTest.java")
        expect("测试断言具名拒绝码", all(c in text for c in NAMED_CODES),
               "Onto1L1AboxShapeValidationTest.java")
        expect("测试读取 spec 权威形状", "specs/ontology/shapes/l1-abox-authority.shacl.ttl" in text,
               "Onto1L1AboxShapeValidationTest.java")

    for ttl, src, label in ((POS_TTL, POS_JSON, "正例"), (NEG_TTL, NEG_JSON, "负例")):
        expect(f"{label}数据图资源存在", ttl.is_file(), str(ttl.relative_to(ROOT)))
        if not ttl.is_file():
            continue
        head = ttl.read_text(encoding="utf-8").splitlines()[:3]
        expect(f"{label}资源头回源到权威夹具",
               any(str(src.relative_to(ROOT)) in line for line in head), ttl.name)
        expect(f"{label}资源头记录源 sha256", any(sha256(src) in line for line in head), ttl.name)
        graph = rdflib.Graph()
        graph.parse(ttl, format="turtle")
        roots = list(graph.subjects(RDF.type, GITS.L1AboxAuthorityDefinition))
        expect(f"{label}数据图声明目标类实例", len(roots) == 1, ttl.name)
        if roots:
            expect(f"{label}数据图与 JSON 夹具逐字段一致",
                   json_equal(expand(graph, roots[0]), json.loads(src.read_text(encoding="utf-8"))),
                   f"{ttl.name} vs {src.name}")
    if NEG_TTL.is_file():
        expect("负例数据图含自造字段", "gits:migration_status" in NEG_TTL.read_text(encoding="utf-8"),
               NEG_TTL.name)

    red_j = sorted(EVID.glob("W11-ITER-red-junit-*.log"))
    expect("JUnit TDD 红测留证", bool(red_j), "evidence/W11-ITER-red-junit-*.log")
    if red_j:
        expect("JUnit 红测为非零退出", "EXIT_CODE=0" not in red_j[0].read_text(encoding="utf-8")[-300:],
               red_j[0].name)
    green_j = sorted(EVID.glob("W11-ITER-green-junit-*.log"))
    expect("JUnit 复跑绿留证", bool(green_j), "evidence/W11-ITER-green-junit-*.log")
    if green_j:
        body = green_j[-1].read_text(encoding="utf-8")
        expect("JUnit 绿且 exit=0", "EXIT_CODE=0" in body and "BUILD SUCCESS" in body, green_j[-1].name)
        expect("JUnit 测试无失败", "Failures: 0" in body and "Tests run:" in body, green_j[-1].name)

    check_logs = sorted(EVID.glob("W11-check-*.log"))
    expect("W11 make check 证据（exit=0）",
           bool(check_logs) and all("EXIT_CODE=0" in p.read_text(encoding="utf-8") for p in check_logs),
           "evidence/W11-check-*.log")
    red_logs = sorted(EVID.glob("W11-ITER-red-shacl-*.log"))
    expect("W11 ITER 红测留证（exit=2）",
           bool(red_logs) and any("EXIT_CODE=2" in p.read_text(encoding="utf-8") for p in red_logs),
           "evidence/W11-ITER-red-shacl-*.log")
    expect("W11 红测先登记 FAILURES.md", "W11-ITER-red" in (LOOP / "FAILURES.md").read_text(encoding="utf-8"),
           "FAILURES.md")
    green_logs = sorted(EVID.glob("W11-ITER-green-shacl-*.log"))
    # 存在性断言：EXIT_CODE 由命令执行完毕后追加，测试运行时不可读自身退出码（避免自引用悖论）。
    expect("W11 波次复跑留证存在", bool(green_logs),
           "evidence/W11-ITER-green-shacl-*.log")

    table = WAVES / "W11-SHACL-NATIVE-TABLE.md"
    expect("原生验证证据载体表已落", table.is_file(), "W11-SHACL-NATIVE-TABLE.md")
    if table.is_file():
        body = table.read_text(encoding="utf-8")
        expect("载体表登记目标数", "targetNodeCount" in body or "目标节点数" in body,
               "W11-SHACL-NATIVE-TABLE.md")
        expect("载体表声明不代替独立 QA 判定", "不代替独立 QA 判定" in body, "W11-SHACL-NATIVE-TABLE.md")
        expect("载体表如实披露 NOT_EVALUATED", "NOT_EVALUATED" in body, "W11-SHACL-NATIVE-TABLE.md")
        expect("载体表如实披露 INCONCLUSIVE", "INCONCLUSIVE" in body, "W11-SHACL-NATIVE-TABLE.md")
        expect("载体表如实披露 NOT_EFFECTIVE", "NOT_EFFECTIVE" in body, "W11-SHACL-NATIVE-TABLE.md")

    loop_spec = json.loads((LOOP / "LOOP.yaml").read_text(encoding="utf-8"))
    expect("scope 仍含运行时授权白名单",
           all(e in loop_spec["scope"]["include"] for e in
               ("modules/semantic-runtime/**", "apps/api/**", "adapters/**",
                "loops/ONTO1-ontology-split/LOOP.yaml")), "LOOP.yaml.scope.include")
    evidence = json.loads((LOOP / "EVIDENCE.json").read_text(encoding="utf-8"))
    expect("QA_PASS 仅由独立智能体记录",
           evidence.get("independent_qa", {}).get("status") != "pass" or
           evidence.get("independent_qa", {}).get("actor") == "independent-qa-agent", "EVIDENCE.json")
    receipt = json.loads((LOOP / "memory/authorization-receipt.CANDIDATE.json").read_text(encoding="utf-8"))
    expect("人类签名字段仍为空", receipt.get("signedBy") is None, "authorization-receipt.signedBy")
    old = json.loads(OLD_LOOP.read_text(encoding="utf-8"))
    expect("gate_state.current 为历史态或 A-09 上限",
           old["gate_state"]["current"] in {"RETURN_TO_HLD", "DESIGN_APPROVED"},
           "ontology-split/LOOP.yaml:19")
    old_text = OLD_LOOP.read_text(encoding="utf-8")
    expect("agent_must_not 原文保留", '"充当独立 QA"' in old_text, "ontology-split/LOOP.yaml:70-76")
    expect("owner_activated 仍 BLOCKED",
           old["gate_state"]["wave_unlock"]["owner_activated"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:53-60")
    expect("wave_0 仍 BLOCKED",
           old["gate_state"]["wave_unlock"]["wave_0"].startswith("BLOCKED"),
           "ontology-split/LOOP.yaml:53-60")
    expect("基线本体哈希未漂移",
           sha256(TBOX).startswith("705578d6324abd0c"), "gits-core.owl.ttl")
    expect("四条 migration_status 为 W17 授权终态",
           index_text.count('"migration_status": "superseded_by_kert"') == 4, "CONTRACT_INDEX.yaml")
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
    print(f"W11-shacl-native-test: {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)})")
    if failed:
        print("FAILED_CHECKS=" + "; ".join(failed))
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
