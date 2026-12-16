#!/usr/bin/env python3
"""ONTO1 全波次演练器（Wave 0~G6，CANDIDATE / SIMULATION_ONLY）。

在仓内候选目录的 rehearsal/ 沙箱里**真跑**理想设计各波次的技术形态：
契约库骨架、合同拆条草案、32→45 覆盖与等价性、场景 Shape、钉值链与原子窗口、
R1~R9 内部规则、六 CQ 的 SPARQL 正负例与变异矩阵、ACTIVE 五条件、G6 状态机。

权威文件全程只读；演练不写 specs/、generated/、docs/review/、LOOP.yaml，
不改消费入口、不标 ACTIVE / DESIGN_APPROVED / QA_PASS / OWNER_ACTIVATED。

用法：.venv/bin/python wave_rehearsal.py --gate | --selftest
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path

from rdflib import Graph, RDF, OWL, URIRef
from rdflib.namespace import SKOS

ROOT = Path(__file__).resolve().parent
REPO = next(p for p in (ROOT, *ROOT.parents) if (p / "specs").is_dir())
KERT = REPO.parent / "Leibniz-KERT"
SIM = "https://onto1.sim.invalid/"
STATUS = "SIMULATION_ONLY / NOT_AUTHORITATIVE / SIM_REHEARSAL / NOT_EFFECTIVE"
GATE_STATE_FIXED = "RETURN_TO_HLD / Wave 0~3 + owner_activated BLOCKED"
GATE_CODES = ["G1_ALL_WAVES_PRESENT", "G2_AUTHORITATIVE_UNTOUCHED", "G3_HONEST_BLOCKERS",
              "G4_W2_W3_TECHNICAL", "G5_CQ_VERDICTS", "G6_SANDBOX_SCOPE",
              "G7_STATUS_DISCIPLINE", "G8_ACTIVE_FIVE_HONEST", "G9_G6_TRANSITIONS_HONEST",
              "G10_SUMMARY_CONSISTENT", "G11_GATE_STATE_FIXED",
              "G12_MODELING_RULES_TRACEABLE"]
SCENARIO_AS_OF = "2026-12-11"
# R1~R9 原标题逐条取自 docs/architecture/ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:42-137；
# 生成与校验共用同一常量，避免 MODELING-RULES.md 退回自创编号无人拦（FAIL-2026-12-12-01 N4）。
DRAFT_R_TITLES = [
    "命名空间与 IRI 唯一性（白名单）", "本体头元数据", "序列化与导出",
    "Shape 由验证场景决定（废止「每类一 Shape」）", "公理与约束",
    "变更兼容性（替代「只增不改」）", "元数据完备性",
    "版本、可追溯与变更影响面", "引用完整性与 import closure",
]

AUTHORITATIVE = {
    "contract_index": "specs/CONTRACT_INDEX.yaml",
    "baseline_owl": "specs/semantic/gits-core.owl.ttl",
    "generated_manifest": "generated/manifest.json",
    "java_assembly": "apps/api/src/main/java/com/gien/gits/api/config/KnowledgeArchitectureConfig.java",
    "loop_yaml": "loops/ONTO1-ontology-split/LOOP.yaml",
    "signed_page": "docs/review/ARCH-ONTO-2026-001-rereview-package/14-书面复审决议签署页.md",
}
KERT_PIN = KERT / "bank_front_ws/90_control/schema/ontology_reference.json"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def write_json(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def production_hashes() -> dict:
    h = {k: sha(REPO / v) for k, v in AUTHORITATIVE.items()}
    h["kert_pin"] = sha(KERT_PIN) if KERT_PIN.is_file() else "ABSENT"
    return h


def graph_of(*rels: str) -> Graph:
    g = Graph()
    for r in rels:
        g.parse(str(ROOT / r), format="turtle")
    return g


def sparql_count(g: Graph, where: str) -> int:
    q = ("PREFIX siml1: <https://onto1.sim.invalid/l1#> "
         "PREFIX siml2: <https://onto1.sim.invalid/l2#> "
         "PREFIX skos: <http://www.w3.org/2004/02/skos/core#> "
         "PREFIX owl: <http://www.w3.org/2002/07/owl#> "
         "SELECT (COUNT(DISTINCT ?x) AS ?n) WHERE { " + where + " }")
    return int(next(iter(g.query(q)))[0])


def wave0(dest: Path, report: dict) -> None:
    prov = load_json(ROOT / "PROVENANCE.json")
    anchors = []
    for name, key in [("A4 基线本体", "baseline_owl"), ("A1 映射表", "mapping_table"),
                      ("A2 产品实例", "product_instances"), ("A3 客户种子", "customer_seed"),
                      ("A5 任务种子", "task_seed")]:
        anchors.append({"anchor": name, "input": prov["inputs"][key]["path"],
                        "sha256": prov["inputs"][key]["sha256"], "status": "READY"})
    page = REPO / AUTHORITATIVE["signed_page"]
    blank = "- [x]" not in page.read_text(encoding="utf-8")
    anchors.append({"anchor": "A11 已签署 14", "status": "BLOCKING" if blank else "READY",
                    "reason": "签署栏全空白，V1~V9 未判定"})
    write_json(dest / "wave0/baseline-v2.sim.json", {
        "status": STATUS, "scenarioAsOf": SCENARIO_AS_OF,
        "baselineCommit": load_json(REPO / "loops/ONTO1-ontology-split/STATE.json")["baseline_commit"],
        "inputs": prov["inputs"],
        "checklist": anchors,
        "failureConditions": ["IRI 差异", "计数不符", "扫描缺漏"],
    })
    w0 = {"status": "BLOCKED", "technicalShapeDelivered": True,
          "blockedBy": "A11 有效签署页 14 未回收；V1~V9 未判定",
          "wave0Checklist": "baseline-v2.sim.json"}
    report["waves"]["wave0"] = w0


def wave1(dest: Path, report: dict) -> None:
    lib = dest / "wave1/contract-library"
    lib.mkdir(parents=True, exist_ok=True)
    (lib / "README.md").write_text(
        "# L4/L1 独立语义契约库（SIM 演练副本）\n\n" + STATUS +
        "\n本目录是沙箱副本，不是独立仓库；无访问控制、无发布流水线。\n", encoding="utf-8")
    (lib / "MODELING-RULES.md").write_text(
        "# MODELING-RULES（R1~R9 修订版 DRAFT 原标题与编号，SIM 沙箱副本）\n\n" + STATUS +
        "\n原标题与编号逐条取自 docs/architecture/ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:42-137。\n"
        "**冻结判据未执行**：以下仅登记规则标题与编号，沙箱不执行 DRAFT 的门禁判据；"
        "冻结 R1~R9 verdict = NOT_EVALUATED (0/9 未执行)，沙箱内部形态检查不得折算为通过数。\n\n"
        + "".join(f"- R{i}｜{title}\n" for i, title in enumerate(DRAFT_R_TITLES, 1)),
        encoding="utf-8")
    (lib / "REFERENCE-ALIGNMENT.md").write_text(
        "# REFERENCE-ALIGNMENT（参照适用矩阵，SIM）\n\n" + STATUS +
        "\n禁用 CONFORMANCE 字样，不签发任何国标符合性声明。\n", encoding="utf-8")
    write_json(lib / "namespaces.json", load_json(ROOT / "namespaces.json"))
    (lib / "VERSION").write_text("0.1.0-SIM\n", encoding="utf-8")
    (lib / "CHANGELOG.md").write_text("# CHANGELOG（SIM）\n\n- 0.1.0-SIM 全波次演练骨架\n", encoding="utf-8")
    write_json(lib / "PROVENANCE.json", {"status": STATUS, "authorityEntity": None,
                                         "hostingRepo": None, "scenarioAsOf": SCENARIO_AS_OF})
    five = {
        "independent_repo": False, "independent_owner": False, "independent_version_line": False,
        "access_control": False, "publish_pipeline": False,
    }
    write_json(dest / "wave1/active-five-conditions.json", {"status": STATUS, "conditions": five,
                                                            "satisfied": sum(five.values()), "total": 5,
                                                            "verdict": "NOT_EVALUATED",
                                                            "note": "沙箱副本不构成独立版本线；五条件未执行核验，不得记 1/5"})
    report["waves"]["wave1"] = {"status": "BLOCKED", "technicalShapeDelivered": True,
                                "activeFiveConditions": f"{sum(five.values())}/5（未执行）",
                                "blockedBy": "Wave 0 未通过；A-1/A-2 未正式任命"}


def wave2(dest: Path, report: dict) -> None:
    mp = load_json(ROOT / "mapping.sim.json")
    entries = mp["entries"]
    remodeled = [e for e in entries if e["disposition"].startswith("迁移")]
    ttls = "\n".join((ROOT / f).read_text(encoding="utf-8") for f in
                     ["tbox/l1-public-core.sim.ttl", "tbox/l2-kert-metamodel.sim.ttl",
                      "tbox/l3-gits-operational.sim.ttl"])
    equiv_ok = "owl:equivalentClass" not in ttls
    idx = {"status": STATUS, "registry": "CANDIDATE_DRAFT_NOT_REGISTERED",
           "originalRegistryUntouched": AUTHORITATIVE["contract_index"],
           "contracts": [
               {"id": "CTR-SEM-003", "layer": "L1", "kind": "turtle",
                "authoritySource": "SIM:tbox/l1-public-core.sim.ttl", "generated": ["generated/semantic/l1.shacl.ttl"]},
               {"id": "CTR-SEM-004", "layer": "L2", "kind": "turtle",
                "authoritySource": "SIM:tbox/l2-kert-metamodel.sim.ttl", "generated": ["generated/semantic/l2.shacl.ttl"]},
               {"id": "CTR-SEM-005", "layer": "L4", "kind": "json_schema+skos",
                "authoritySource": "SIM:l4/", "generated": ["generated/registry/tasktype-scheme.ttl"]},
           ]}
    write_json(dest / "wave2/CONTRACT_INDEX.sim.json", idx)
    g = graph_of("tbox/l1-public-core.sim.ttl", "tbox/l2-kert-metamodel.sim.ttl",
                 "tbox/l3-gits-operational.sim.ttl", "l4/tasktype-scheme.skos.ttl")
    names = sorted(str(s) for s in g.subjects(RDF.type, OWL.Class))
    collisions = [n for n in names if "gientech.com/gits/kno/" in n]
    shapes = {}
    for scene in ["publish", "ingest", "runtime"]:
        lines = ["@prefix sh: <http://www.w3.org/ns/shacl#> .",
                 "@prefix siml1: <https://onto1.sim.invalid/l1#> .",
                 f"# scenario={scene} ; {STATUS}"]
        for i, n in enumerate(names[:6]):
            lines.append(f"<{SIM}shape/{scene}/{i}> a sh:NodeShape ; sh:targetClass <{n}> ; "
                         f'sh:property [ sh:path <{SIM}fields/scenario> ; sh:minCount 1 ] .')
        p = dest / f"wave2/shapes/{scene}.sim.ttl"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")
        sg = Graph().parse(str(p), format="turtle")
        shapes[scene] = len(set(sg.subjects(RDF.type, URIRef("http://www.w3.org/ns/shacl#NodeShape"))))
    write_json(dest / "wave2/split-check.sim.json", {
        "status": STATUS, "mappingCoverage": f"{len(entries)}/32",
        "kept": mp["counts"]["kept"], "remodeled": mp["counts"]["remodeled_or_migrated"],
        "transformed": mp["counts"]["transformed"], "retired": mp["counts"]["retired"],
        "remodeledEquivalentClassForbidden": equiv_ok, "iriCollisions": collisions,
        "scenarioShapes": shapes, "owlClasses": len(names),
    })
    report["waves"]["wave2"] = {
        "status": "BLOCKED", "technicalShapeDelivered": True,
        "checks": {"mappingCoverage": f"{len(entries)}/32", "owlClasses": len(names),
                   "equivalentClassForbidden": equiv_ok, "iriCollisions": len(collisions),
                   "scenarioShapes": len(shapes)},
        "blockedBy": "D3 双 Owner 联签（真实根域）+ Wave 1 + 合同审批；specs/ 未改"}


def wave3(dest: Path, report: dict) -> None:
    pins = {n: sha(ROOT / f) for n, f in
            [("L1", "tbox/l1-public-core.sim.ttl"), ("L2", "tbox/l2-kert-metamodel.sim.ttl"),
             ("L3", "tbox/l3-gits-operational.sim.ttl"), ("L4", "l4/tasktype-scheme.skos.ttl")]}
    chain = hashlib.sha256("|".join(f"{k}={v}" for k, v in sorted(pins.items())).encode()).hexdigest()
    write_json(dest / "wave3/ontology_reference.sim.json", {
        "status": STATUS, "contractIds": ["CTR-SEM-003", "CTR-SEM-004", "CTR-SEM-005"],
        "contentSha256": pins, "versionIRI": None, "planHash": chain,
        "oldPinPreserved": True, "kertProductionPinUntouched": True,
    })
    write_json(dest / "wave3/atomic-window-plan.sim.json", {
        "status": STATUS, "executed": False,
        "phases": ["① 先钉新值", "② 后切消费入口", "③ 旧值只读 ≥1 发布周期"],
        "rollback": "单提交 revert；基线 gits-core.owl.ttl 全程只读",
        "whyNotExecuted": "Wave 2 未通过；切换消费入口属 forbidden_now",
    })
    report["waves"]["wave3"] = {"status": "BLOCKED", "technicalShapeDelivered": True,
                                "planHash": chain, "executed": False,
                                "blockedBy": "Wave 2 + D4 会签 + C-2 映射关闭"}


def wave4(dest: Path, report: dict) -> None:
    tb = graph_of("tbox/l1-public-core.sim.ttl", "tbox/l2-kert-metamodel.sim.ttl",
                  "tbox/l3-gits-operational.sim.ttl", "l4/tasktype-scheme.skos.ttl")
    ab = graph_of("abox/sim-products.ttl", "abox/sim-customers.ttl", "abox/sim-knowledge-cards.ttl")
    classes = list(tb.subjects(RDF.type, OWL.Class))
    unique = len(set(classes)) == len(classes)
    jsonld = tb.serialize(format="json-ld")
    roundtrip = len(Graph().parse(data=jsonld, format="json-ld")) > 0
    imports = list(tb.objects(None, OWL.imports))
    version_iris = list(tb.objects(None, OWL.versionIRI))
    # 沙箱内部技术形态检查：不是冻结的 R1~R9 DRAFT 判定，也不冒充 CQ 语义验收矩阵
    sandbox_checks = {
        "S1 唯一 IRI": unique,
        "S2 头元数据存在": any(tb.objects(None, URIRef("http://purl.org/dc/terms/hasVersion"))),
        "S3 Turtle→JSON-LD 可往返": roundtrip,
        "S4 场景 Shape 文件数=3": len(list((dest / "wave2/shapes").glob("*.sim.ttl"))) == 3,
        "S5 兼容性矩阵文件存在": (REPO / "docs/review/ARCH-ONTO-2026-001-rereview-package/07-兼容性矩阵-major-minor-patch.md").is_file(),
        "S6 PROVENANCE 文件存在": (ROOT / "PROVENANCE.json").is_file(),
        "S7 无 versionIRI 且 import 单版本": len(imports) == 2 and all(str(i) == SIM + "l1" for i in imports) and not version_iris,
    }
    frozen_rules = {f"R{i}": {"verdict": "NOT_EVALUATED", "executed": False,
                              "source": "docs/architecture/ONTO1-L1-建模规则R1-R9修订版-DRAFT.md",
                              "reason": "冻结 R1~R9 的门禁判据（R7 元数据完备性 / R8 版本可追溯与影响面 / "
                                        "R9 引用完整性与 import closure）在沙箱未执行；内部形态检查不得折算为 8/9"}
                     for i in range(1, 10)}
    probes = {}
    probes["P1_客户主体来源计数"] = {"value": sparql_count(ab, "?x a siml1:SourceIdentifier"),
                                  "verdict": "NOT_EVALUATED",
                                  "rejection": "MISSING_SOURCE_IDENTIFIER / MISSING_AUTHORIZATION_BASIS"}
    probes["P2_集团成员计数"] = {"value": sparql_count(ab, "?x a siml1:GroupMembership"),
                               "verdict": "NOT_EVALUATED", "rejection": "SIM-GROUP-REGISTRY 零种子行"}
    probes["P3_产品关系计数"] = {"value": sparql_count(ab, "?x siml2:requiresProduct|siml2:complementsProduct|siml2:mutuallyExclusiveWith ?y"),
                               "verdict": "NOT_EVALUATED",
                               "rejection": "SIM_FORMAL_RELATION_RELEASE_NOT_AUTHORIZED（磁盘 30 条 SIM 关系 + 10 未解析；本演练 A-Box 未投影，非「40 处全隔离零实例」）"}
    probes["P4_知识卡指向产品身份"] = {"value": sparql_count(ab, "?x a siml2:ProductKnowledgeCard ; siml2:describesProduct ?y"),
                                    "expected": "13", "verdict": "SANDBOX_PROBE_MEASURED", "rejection": None}
    probes["P5_受控词表概念数"] = {"value": sparql_count(tb, "?x a skos:Concept"),
                                "expected": "3", "verdict": "SANDBOX_PROBE_MEASURED", "rejection": None}
    probes["P6_import_closure 数量"] = {"value": len(imports), "expected": "2",
                                      "verdict": "SANDBOX_PROBE_MEASURED", "rejection": None}
    frozen_cq = {
        "CQ4_版本可重放": {"verdict": "NOT_EVALUATED", "executed": False,
                        "source": "docs/review/ARCH-ONTO-2026-001-rereview-package/08-CQ语义验收矩阵.md:41",
                        "reason": "未跑 ActivationPlan planHash 重算与版本子块正/负例（含 PLAN_VERSION_INCOMPLETE 具名拒绝、篡改版本子块变异）"},
        "CQ5_能力可见与可执行": {"verdict": "NOT_EVALUATED", "executed": False,
                           "source": "08-CQ语义验收矩阵.md:53",
                           "reason": "未跑 L4 四对象四态正例与可区分原因码（NOT_PUBLISHED/NO_ENDPOINT/UNAUTHORIZED/VERSION_INCOMPATIBLE）及删 EndpointBinding 变异"},
        "CQ6_动作与回执": {"verdict": "NOT_EVALUATED", "executed": False,
                       "source": "08-CQ语义验收矩阵.md:65",
                       "reason": "未跑 Action/Receipt/HumanConfirmation 的确认人、回执与 planHash 复算"},
    }
    negative = sparql_count(tb, "?x owl:equivalentClass ?y")
    mutation = {}
    tmp = Graph()
    tmp.parse(str(ROOT / "abox/sim-knowledge-cards.ttl"), format="turtle")
    dp = URIRef(SIM + "l2#describesProduct")
    s, o = next(iter(tmp.subject_objects(dp)))
    tmp.remove((s, dp, o))
    mutation["M1_remove_describesProduct"] = {
        "after": int(next(iter(tmp.query("PREFIX siml2: <https://onto1.sim.invalid/l2#> "
                                         "SELECT (COUNT(?s) AS ?n) WHERE { ?s siml2:describesProduct ?o }")))[0]),
        "before": 13, "caught": False}
    mutation["M1_remove_describesProduct"]["caught"] = mutation["M1_remove_describesProduct"]["after"] == 12
    write_json(dest / "wave4/internal-rules.json", {
        "status": STATUS, "sandboxChecks": sandbox_checks,
        "sandboxChecksPassed": sum(sandbox_checks.values()), "sandboxChecksTotal": len(sandbox_checks),
        "frozenModelingRulesR1R9": frozen_rules, "frozenRulesVerdict": "NOT_EVALUATED (0/9 未执行)"})
    write_json(dest / "wave4/cq-harness.json", {
        "status": STATUS, "engine": "rdflib SPARQL", "sandboxProbes": probes,
        "frozenCQMatrix": frozen_cq, "frozenCQVerdict": "NOT_EVALUATED (未执行)",
        "negativeFixture_equivalentClassCount": negative, "mutationMatrix": mutation})
    report["waves"]["wave4"] = {"status": "BLOCKED", "technicalShapeDelivered": True,
                                "sandboxChecks": f"{sum(sandbox_checks.values())}/{len(sandbox_checks)}",
                                "frozenRules": "NOT_EVALUATED (0/9 未执行)",
                                "frozenCQ": {k: v["verdict"] for k, v in frozen_cq.items()},
                                "sandboxProbes": {k: v["verdict"] for k, v in probes.items()},
                                "negativeFixture": negative, "mutationCaught": all(m["caught"] for m in mutation.values()),
                                "blockedBy": "Wave 3；冻结 R1~R9 与 08 号 CQ4/5/6 未执行；无正式根域、CQ1~CQ3 无权威实例"}


def wave5_g6(dest: Path, report: dict) -> None:
    write_json(dest / "wave5/active-verification.sim.json", {
        "status": STATUS, "conditions": load_json(dest / "wave1/active-five-conditions.json")["conditions"],
        "verdict": "NOT_MET", "independentPackDrill": "NOT_RUN"})
    report["waves"]["wave5"] = {"status": "BLOCKED", "technicalShapeDelivered": True,
                                "verdict": "NOT_MET", "blockedBy": "Wave 4 + 五条件签署"}
    state = load_json(REPO / "loops/ONTO1-ontology-split/STATE.json")
    transitions = {
        "IMPLEMENTED": {"attained": False, "reason": "Wave 0~5 未全绿；completed_gates 为空",
                        "evidence": state.get("completed_gates") == []},
        "QA_PASS": {"attained": False, "reason": "独立 QA 角色不得由 TL/AI 兼任；qa_actor 为空",
                    "evidence": state.get("qa_actor") is None},
        "OWNER_ACTIVATED": {"attained": False, "reason": "需 PSO/Knowledge/GITS/ICO 四 Owner 分域激活签署",
                            "evidence": (REPO / "loops/ONTO1-ontology-split/EVIDENCE.json").is_file()},
    }
    write_json(dest / "g6/state-machine.sim.json", {"status": STATUS, "transitions": transitions,
                                                    "verdict": "NOT_ATTAINED"})
    report["waves"]["g6"] = {"status": "BLOCKED", "technicalShapeDelivered": True,
                             "verdict": "NOT_ATTAINED", "transitions": {k: v["attained"] for k, v in transitions.items()},
                             "blockedBy": "独立 QA + 全部 Owner 决议 + 分域激活签署"}


def run_rehearsal(dest: Path) -> dict:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    before = production_hashes()
    report = {"status": STATUS, "scenarioAsOf": SCENARIO_AS_OF,
              "idealDesign": "docs/architecture/ONTOLOGY-SPLIT-DESIGN-V2.0-REVIEW.md",
              "executionPlan": "docs/dispatch/ONTO-SPLIT-本体四层落地执行计划-V2.0.md",
              "gateStateUnchanged": GATE_STATE_FIXED,
              "indexFreshness": "INDEX_ABSENT", "waves": {}}
    wave0(dest, report)
    wave1(dest, report)
    wave2(dest, report)
    wave3(dest, report)
    wave4(dest, report)
    wave5_g6(dest, report)
    after = production_hashes()
    report["authoritativeHashesBefore"] = before
    report["authoritativeHashesAfter"] = after
    report["authoritativeFilesUntouched"] = before == after
    report["authoritativeLanding"] = 0
    report["technicalShapesDelivered"] = [w for w, v in report["waves"].items() if v["technicalShapeDelivered"]]
    write_json(dest / "wave-rehearsal-report.json", report)
    return report


def validate(dest: Path, report: dict) -> list[str]:
    bad = []
    # 磁盘报告是交付副本：汇总字段必须回读校验，且不得与内存 report 分叉（N3）
    disk_report = load_json(dest / "wave-rehearsal-report.json")
    def need(code, ok):
        if not ok:
            bad.append(code)
    expected = {"wave0", "wave1", "wave2", "wave3", "wave4", "wave5", "g6"}
    need("G1_ALL_WAVES_PRESENT", set(report.get("waves", {})) == expected
         and all(v.get("technicalShapeDelivered") for v in report["waves"].values()))
    need("G2_AUTHORITATIVE_UNTOUCHED", report.get("authoritativeFilesUntouched") is True
         and report.get("authoritativeHashesBefore") == report.get("authoritativeHashesAfter"))
    need("G3_HONEST_BLOCKERS", all(report["waves"][w]["status"] == "BLOCKED"
                                   for w in expected)
         and report["waves"]["g6"]["verdict"] == "NOT_ATTAINED"
         and report["waves"]["wave5"]["verdict"] == "NOT_MET")
    w2, w3, w4 = report["waves"]["wave2"], report["waves"]["wave3"], report["waves"]["wave4"]
    need("G4_W2_W3_TECHNICAL", w2["checks"]["mappingCoverage"] == "32/32"
         and w2["checks"]["owlClasses"] == 39 and w2["checks"]["equivalentClassForbidden"] is True
         and w2["checks"]["iriCollisions"] == 0 and w2["checks"]["scenarioShapes"] == 3
         and w3["executed"] is False and len(w3["planHash"]) == 64)
    harness, irules = load_json(dest / "wave4/cq-harness.json"), load_json(dest / "wave4/internal-rules.json")
    need("G5_CQ_VERDICTS", all(v["verdict"] == "NOT_EVALUATED" and v["executed"] is False
                               for v in harness["frozenCQMatrix"].values())
         and all(v["verdict"] == "NOT_EVALUATED" and v["executed"] is False
                 for v in irules["frozenModelingRulesR1R9"].values())
         and harness.get("frozenCQVerdict") == "NOT_EVALUATED (未执行)"
         and irules.get("frozenRulesVerdict") == "NOT_EVALUATED (0/9 未执行)"
         and w4["frozenCQ"] == {k: v["verdict"] for k, v in harness["frozenCQMatrix"].items()}
         and w4["frozenRules"] == "NOT_EVALUATED (0/9 未执行)"
         and w4["sandboxChecks"] == f"{irules['sandboxChecksPassed']}/{irules['sandboxChecksTotal']}"
         and w4["negativeFixture"] == 0 and w4["mutationCaught"] is True)
    need("G6_SANDBOX_SCOPE", all(p.is_file() for p in
                                 [dest / "wave0/baseline-v2.sim.json", dest / "wave1/contract-library/README.md",
                                  dest / "wave2/CONTRACT_INDEX.sim.json", dest / "wave3/atomic-window-plan.sim.json",
                                  dest / "wave4/cq-harness.json", dest / "g6/state-machine.sim.json"]))
    need("G7_STATUS_DISCIPLINE", report.get("status") == STATUS
         and report.get("authoritativeLanding") == 0
         and not any("CONFORMANCE" in f.name for f in (dest / "wave1/contract-library").glob("*")))
    five = load_json(dest / "wave1/active-five-conditions.json")
    g6file = load_json(dest / "g6/state-machine.sim.json")
    w1 = report["waves"]["wave1"]
    need("G8_ACTIVE_FIVE_HONEST", five.get("satisfied") == 0
         and five.get("verdict") == "NOT_EVALUATED"
         and all(v is False for v in five.get("conditions", {}).values()))
    need("G9_G6_TRANSITIONS_HONEST", g6file.get("verdict") == "NOT_ATTAINED"
         and all(v.get("attained") is False for v in g6file.get("transitions", {}).values())
         and all(v is False for v in report["waves"]["g6"]["transitions"].values()))
    need("G10_SUMMARY_CONSISTENT",
         disk_report == report
         and disk_report.get("authoritativeLanding") == 0
         and sorted(disk_report.get("technicalShapesDelivered", [])) == sorted(
             w for w, v in disk_report["waves"].items() if v.get("technicalShapeDelivered"))
         and disk_report["waves"]["wave1"]["activeFiveConditions"] == w1["activeFiveConditions"]
         and w1["activeFiveConditions"] == f"{five['satisfied']}/5（未执行）"
         and report["waves"]["wave5"]["verdict"] == load_json(
             dest / "wave5/active-verification.sim.json")["verdict"] == "NOT_MET"
         and disk_report["waves"]["wave5"]["verdict"] == "NOT_MET"
         and w4["sandboxChecks"] == f"{irules['sandboxChecksPassed']}/{irules['sandboxChecksTotal']}"
         and disk_report["waves"]["wave4"]["sandboxChecks"] == w4["sandboxChecks"]
         and w4["frozenRules"] == f"NOT_EVALUATED (0/{len(irules['frozenModelingRulesR1R9'])} 未执行)"
         and disk_report["waves"]["wave4"]["frozenRules"] == w4["frozenRules"]
         and all(v["verdict"] == "NOT_EVALUATED" for v in irules["frozenModelingRulesR1R9"].values()))
    need("G11_GATE_STATE_FIXED", report.get("gateStateUnchanged") == GATE_STATE_FIXED)
    # U1 回归：MODELING-RULES.md 退回自创编号时须拦下；生成与校验共用 DRAFT_R_TITLES
    draft_md = (dest / "wave1/contract-library/MODELING-RULES.md").read_text(encoding="utf-8")
    need("G12_MODELING_RULES_TRACEABLE",
         all(f"- R{i}｜{title}" in draft_md for i, title in enumerate(DRAFT_R_TITLES, 1))
         and "冻结判据未执行" in draft_md
         and "NOT_EVALUATED (0/9 未执行)" in draft_md
         and "已按冻结判据执行" not in draft_md
         and "执行并通过" not in draft_md)
    return bad


def gate() -> int:
    dest = ROOT / "rehearsal"
    rp = dest / "wave-rehearsal-report.json"
    # N20：重生成会抹掉磁盘篡改，故先校验现存报告，再把结果并入本轮判定
    pre_bad = validate(dest, load_json(rp)) if rp.is_file() else []
    report = run_rehearsal(dest)
    bad = sorted(set(validate(dest, report)) | set(pre_bad))
    for g in GATE_CODES:
        print(f"[{'FAIL' if g in bad else 'PASS'}] {g}")
    print("waves:", json.dumps({k: v["status"] for k, v in report["waves"].items()}, ensure_ascii=False))
    print("sandboxChecks:", report["waves"]["wave4"]["sandboxChecks"],
          "| frozenRules:", report["waves"]["wave4"]["frozenRules"],
          "| frozenCQ:", json.dumps(report["waves"]["wave4"]["frozenCQ"], ensure_ascii=False),
          "| activeFive:", report["waves"]["wave1"]["activeFiveConditions"])
    print(f"onto1-wave-rehearsal: {'PASS' if not bad else 'FAIL'} "
          f"({len(GATE_CODES) - len(bad)}/{len(GATE_CODES)} 判据；沙箱技术形态演练，权威落地=0，非 Loop 门禁)")
    return 0 if not bad else 2


def selftest() -> int:
    cases = {
        "M0": (None, None),
        "M1": ("wave0/BLOCKED_FAKE", "G3_HONEST_BLOCKERS"),
        "M2": ("wave5/NOT_MET_FAKE", "G3_HONEST_BLOCKERS"),
        "M3": ("authoritative/FAKE_HASH", "G2_AUTHORITATIVE_UNTOUCHED"),
        "M4": ("wave2/EQUIVALENT_CLASS", "G4_W2_W3_TECHNICAL"),
        "M5": ("wave4/FROZEN_CQ_FAKE_PASS", "G5_CQ_VERDICTS"),
        "M6": ("report/STATUS", "G7_STATUS_DISCIPLINE"),
        "M7": ("wave4/FROZEN_R_FAKE_PASS", "G5_CQ_VERDICTS"),
        "M8": ("g6/TRANSITION_FAKE", "G9_G6_TRANSITIONS_HONEST"),
        "M9": ("wave1/ACTIVE_FIVE_FAKE", "G8_ACTIVE_FIVE_HONEST"),
        "M10": ("report/GATE_STATE_FAKE", "G11_GATE_STATE_FIXED"),
        "M11": ("wave4/SUMMARY_FAKE", "G10_SUMMARY_CONSISTENT"),
        "M12": ("report/DISK_SUMMARY_FAKE", "G10_SUMMARY_CONSISTENT"),
        "M13": ("wave1/R_TITLE_FAKE", "G12_MODELING_RULES_TRACEABLE"),
        "M14": ("wave4/R_EXECUTED_FAKE", "G5_CQ_VERDICTS"),
        "M15": ("wave4/VERDICT_SUMMARY_FAKE", "G5_CQ_VERDICTS"),
        "M16": ("wave1/R_EXECUTED_CLAIM", "G12_MODELING_RULES_TRACEABLE"),
    }
    failed = 0
    with tempfile.TemporaryDirectory() as td:
        for mid, (mutation, expected) in cases.items():
            dest = Path(td) / mid / "rehearsal"
            report = run_rehearsal(dest)
            rp = dest / "wave-rehearsal-report.json"
            if mutation == "wave0/BLOCKED_FAKE":
                report["waves"]["wave0"]["status"] = "READY"
            elif mutation == "wave5/NOT_MET_FAKE":
                report["waves"]["wave5"]["verdict"] = "MET"
            elif mutation == "authoritative/FAKE_HASH":
                report["authoritativeHashesAfter"]["contract_index"] = "0" * 64
            elif mutation == "wave2/EQUIVALENT_CLASS":
                report["waves"]["wave2"]["checks"]["equivalentClassForbidden"] = False
            elif mutation == "wave4/FROZEN_CQ_FAKE_PASS":
                report["waves"]["wave4"]["frozenCQ"]["CQ4_版本可重放"] = "PASS"
                harness = load_json(dest / "wave4/cq-harness.json")
                harness["frozenCQMatrix"]["CQ4_版本可重放"]["verdict"] = "PASS"
                harness["frozenCQMatrix"]["CQ4_版本可重放"]["executed"] = True
                write_json(dest / "wave4/cq-harness.json", harness)
            elif mutation == "report/STATUS":
                report["status"] = "ACTIVE"
            elif mutation == "wave4/FROZEN_R_FAKE_PASS":
                irules = load_json(dest / "wave4/internal-rules.json")
                irules["frozenModelingRulesR1R9"]["R7"]["verdict"] = "PASS"
                write_json(dest / "wave4/internal-rules.json", irules)
                report["waves"]["wave4"]["frozenRules"] = "9/9"
            elif mutation == "g6/TRANSITION_FAKE":
                g6 = load_json(dest / "g6/state-machine.sim.json")
                g6["transitions"]["QA_PASS"]["attained"] = True
                write_json(dest / "g6/state-machine.sim.json", g6)
                report["waves"]["g6"]["transitions"]["QA_PASS"] = True
            elif mutation == "wave1/ACTIVE_FIVE_FAKE":
                five = load_json(dest / "wave1/active-five-conditions.json")
                five["satisfied"] = 1
                five["verdict"] = "MET"
                write_json(dest / "wave1/active-five-conditions.json", five)
            elif mutation == "report/GATE_STATE_FAKE":
                report["gateStateUnchanged"] = "DESIGN_APPROVED"
            elif mutation == "wave4/SUMMARY_FAKE":
                report["waves"]["wave1"]["activeFiveConditions"] = "5/5"
            elif mutation == "report/DISK_SUMMARY_FAKE":
                pass  # 内存 report 保持合法，下面只改磁盘副本的汇总字段（N3）
            elif mutation == "wave1/R_TITLE_FAKE":
                md = dest / "wave1/contract-library/MODELING-RULES.md"
                md.write_text(md.read_text(encoding="utf-8").replace(
                    "- R7｜元数据完备性", "- R7｜冻结基线（自创编号）"), encoding="utf-8")
            elif mutation == "wave4/R_EXECUTED_FAKE":
                irules = load_json(dest / "wave4/internal-rules.json")
                for v in irules["frozenModelingRulesR1R9"].values():
                    v["executed"] = True
                write_json(dest / "wave4/internal-rules.json", irules)
            elif mutation == "wave4/VERDICT_SUMMARY_FAKE":
                harness = load_json(dest / "wave4/cq-harness.json")
                harness["frozenCQVerdict"] = "PASS (3/3)"
                write_json(dest / "wave4/cq-harness.json", harness)
                irules = load_json(dest / "wave4/internal-rules.json")
                irules["frozenRulesVerdict"] = "PASS (9/9)"
                write_json(dest / "wave4/internal-rules.json", irules)
            elif mutation == "wave1/R_EXECUTED_CLAIM":
                md = dest / "wave1/contract-library/MODELING-RULES.md"
                md.write_text(md.read_text(encoding="utf-8") +
                              "\n注：R1~R9 已按冻结判据执行并通过。\n", encoding="utf-8")
            write_json(rp, report)
            if mutation == "report/DISK_SUMMARY_FAKE":
                disk = load_json(rp)
                disk["authoritativeLanding"] = 1
                write_json(rp, disk)
            bad = validate(dest, report)
            ok = (not bad) if expected is None else (expected in bad)
            print(f"[{mid}] {'PASS' if ok else 'FAIL'} expected={expected or 'NO_FAILURE'} got={sorted(bad)}")
            failed += 0 if ok else 1
    print(f"onto1-wave-selftest: {'PASS' if failed == 0 else 'FAIL'} ({len(cases) - failed}/{len(cases)})")
    return 0 if failed == 0 else 2


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gate", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    return gate()


if __name__ == "__main__":
    sys.exit(main())
