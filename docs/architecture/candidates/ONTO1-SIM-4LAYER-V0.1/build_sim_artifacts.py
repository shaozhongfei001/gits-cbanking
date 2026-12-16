#!/usr/bin/env python3
"""ONTO1 SIM 四层制品构建器（CANDIDATE / SIMULATION_ONLY / NOT_AUTHORITATIVE）。

只从磁盘既有权威输入派生 SIM 候选制品，不写 specs/、generated/、CONTRACT_INDEX.yaml、
冻结复审包，不改门禁。用法：.venv/bin/python build_sim_artifacts.py
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from rdflib import Graph, RDF, RDFS, OWL, URIRef

ROOT = Path(__file__).resolve().parent
REPO = next(p for p in (ROOT, *ROOT.parents) if (p / "specs").is_dir())

SIM = "https://onto1.sim.invalid/"
PREFIXES = {
    "siml1": SIM + "l1#",
    "siml2": SIM + "l2#",
    "siml3": SIM + "l3#",
    "siml4": SIM + "l4#",
    "simprod": SIM + "abox/product/",
    "simcust": SIM + "abox/customer/",
    "simcard": SIM + "abox/kcard/",
    "simfield": SIM + "fields/",
    "owl": "http://www.w3.org/2002/07/owl#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
}

INPUTS = {
    "baseline_owl": "specs/semantic/gits-core.owl.ttl",
    "product_instances": "specs/knowledge-architecture/instances/product/products.ttl",
    "customer_seed": "demo-bootstrap/bundle/gits/db-migration/h2/V018__customer_seed_data.sql",
    "task_seed": "scenario/seed/06_interactions/tasks.jsonl",
    "mapping_table": "docs/review/ARCH-ONTO-2026-001-rereview-package/04-基线32项映射表.md",
    "sim_product_relations": "specs/knowledge-architecture/instances/product/sim/product-relations.SIM.ttl",
    "unresolved_references": "specs/knowledge-architecture/instances/product/UNRESOLVED.json",
    "projection_config": "specs/knowledge-architecture/instances/product/projection-config.json",
}

L3_CLASSES = [
    "OperatingCase", "Claim", "Evidence", "Evaluation", "Action", "Receipt",
    "HumanConfirmation", "HumanGate", "Interaction", "InteractionExtension",
    "Opportunity", "OpportunitySignal", "Commitment", "ExternalEvent",
    "KycGapProfile", "PolicyRule", "AuditTraceEntry", "RelationshipReport", "Task",
]
L1_CLASSES = [
    "Party", "Organization", "LegalEntity", "CustomerRole", "EnterpriseGroup",
    "GroupMembership", "ProductOffering", "SourceIdentifier",
]
L2_CLASSES = [
    "ProductKnowledgeCard", "ProductKnowledgeVersion", "KnowledgeMapDefinition",
    "SkillDefinition", "AssetDefinition", "KnowledgeItem", "Segment",
    "KnowledgeSource", "ProductInterpretation", "RuleBundle", "EvidenceBundle",
    "Projection",
]
SCHEMA_OBJECTS = [
    "ActivationContract", "CapabilityPublication", "EndpointBinding",
    "ConsumerBinding", "ContractVersion",
]

L1_PROPS = ["memberOfGroup", "relatesToGroup", "connectsFrom", "connectsTo"]
L2_BASE_PROPS = [
    "cardOfProduct", "versionOfProduct", "supersedesVersion", "requiresProduct",
    "complementsProduct", "mutuallyExclusiveWith",
]
L4_FIELDS = [
    "hasTaskType", "governedByContract", "invokesCapability", "referencesAsset",
    "referencesSkill",
]
L2_NEW_PROPS = {
    "describesProduct": ("ProductKnowledgeCard", "ProductOffering"),
    "segmentOf": ("Segment", "KnowledgeItem"),
    "sourcedFrom": ("KnowledgeItem", "KnowledgeSource"),
    "interprets": ("ProductInterpretation", "ProductOffering"),
    "rulesFor": ("RuleBundle", "ProductOffering"),
    "projectionOf": ("Projection", "KnowledgeMapDefinition"),
    "evidenceOf": ("EvidenceBundle", "KnowledgeItem"),
}

BASE_CLASS_MAP = {
    "Customer": ("siml1", "CustomerRole"),
    "CorporateGroup": ("siml1", "EnterpriseGroup"),
    "GroupRelationship": ("siml1", "GroupMembership"),
    "Product": ("siml1", "ProductOffering"),
    "LegalEntity": ("siml1", "LegalEntity"),
    "KnowledgeMap": ("siml2", "KnowledgeMapDefinition"),
    "Asset": ("siml2", "AssetDefinition"),
    "Skill": ("siml2", "SkillDefinition"),
    "ActivationContract": None,
    "Capability": None,
    "TaskType": None,
}
for _c in L3_CLASSES:
    BASE_CLASS_MAP[_c] = ("siml3", _c)
for _c in L1_CLASSES:
    BASE_CLASS_MAP.setdefault(_c, ("siml1", _c))
for _c in L2_CLASSES:
    BASE_CLASS_MAP.setdefault(_c, ("siml2", _c))

SIM_STATUS = "SIMULATION_ONLY / NOT_AUTHORITATIVE / SIM_DESIGN_ONLY / NOT_EFFECTIVE"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(rel: str, content: str) -> None:
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content if content.endswith("\n") else content + "\n", encoding="utf-8")


def dump_json(rel: str, obj: object) -> None:
    write(rel, json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True))


def header() -> str:
    lines = [f"@prefix {k}: <{v}> ." for k, v in sorted(PREFIXES.items())]
    lines.append("")
    lines.append("# SIM candidate ontology. " + SIM_STATUS)
    lines.append("# IRI policy: PENDING:{NS-L1}#X — no authoritative root domain, no versionIRI pin.")
    return "\n".join(lines) + "\n"


def ontology_decl(local: str, label: str, imports: list[str] | None = None) -> str:
    lines = [f"<{SIM + local}> a owl:Ontology ;", f'  rdfs:label "{label}"@zh ;']
    for iri in imports or []:
        lines.append(f"  owl:imports <{iri}> ;")
    lines.append('  dcterms:hasVersion "0.1.0-SIM" ;')
    lines.append(f'  rdfs:comment "{SIM_STATUS}" .')
    return "\n".join(lines) + "\n"


def class_decl(prefix: str, name: str, parent: str | None = None) -> str:
    base = f"{prefix}:{name} a owl:Class"
    return base + (f" ; rdfs:subClassOf {parent} ." if parent else " .")


def prop_decl(prefix: str, name: str, domain: str | None, rng: str | None) -> str:
    lines = [f"{prefix}:{name} a owl:ObjectProperty ;"]
    if domain:
        lines.append(f"  rdfs:domain {domain} ;")
    if rng:
        lines.append(f"  rdfs:range {rng} ;")
    lines.append(f'  rdfs:comment "SIM T-Box; range/domain 为暂定解释"@zh .')
    return "\n".join(lines)


def read_baseline():
    g = Graph().parse(str(REPO / INPUTS["baseline_owl"]), format="turtle")
    local = lambda x: str(x).rsplit("/", 1)[-1]
    classes = {local(s) for s in g.subjects(RDF.type, OWL.Class)}
    obj = {local(s) for s in g.subjects(RDF.type, OWL.ObjectProperty)}
    dom, rng = {}, {}
    for p in obj:
        s = URIRef("https://gientech.com/gits/kno/" + p)
        dom[p] = [local(x) for x in g.objects(s, RDFS.domain)]
        rng[p] = [local(x) for x in g.objects(s, RDFS.range)]
    return g, classes, obj, dom, rng


def map_class(name: str) -> str | None:
    if name not in BASE_CLASS_MAP:
        return None
    mapped = BASE_CLASS_MAP[name]
    return None if mapped is None else f"{mapped[0]}:{mapped[1]}"


def build_tbox(dom, rng, obj):
    l3_props = sorted(obj - set(L2_BASE_PROPS) - set(L1_PROPS) - set(L4_FIELDS))

    # L1: 8 类 + 4 对象属性（domain/range 从基线迁移适配）
    lines = [header(), ontology_decl("l1", "L1 企业公共业务语义核心（SIM）")]
    for c in L1_CLASSES:
        parent = {"Organization": "siml1:Party", "LegalEntity": "siml1:Organization"}.get(c)
        lines.append(class_decl("siml1", c, parent))
    lines.append("")
    for p in L1_PROPS:
        d, r = dom.get(p, []), rng.get(p, [])
        lines.append(prop_decl("siml1", p, map_class(d[0]) if d else None,
                               map_class(r[0]) if r else None))
    write("tbox/l1-public-core.sim.ttl", "\n".join(lines))

    # L2: 12 类 + 13 对象属性 + imports L1
    lines = [header(), ontology_decl("l2", "L2 KERT 知识供给元模型（SIM）", [SIM + "l1"])]
    for c in L2_CLASSES:
        lines.append(class_decl("siml2", c))
    lines.append("")
    for p in L2_BASE_PROPS:
        d, r = dom.get(p, []), rng.get(p, [])
        lines.append(prop_decl("siml2", p, map_class(d[0]) if d else None,
                               map_class(r[0]) if r else None))
    for p, (d, r) in sorted(L2_NEW_PROPS.items()):
        dp = "siml2:" + d if d in L2_CLASSES else "siml1:" + d
        rp = "siml2:" + r if r in L2_CLASSES else "siml1:" + r
        lines.append(prop_decl("siml2", p, dp, rp))
    write("tbox/l2-kert-metamodel.sim.ttl", "\n".join(lines))

    # L3: 19 类 + 19 对象属性 + imports L1；4 条 range 改指 CustomerRole、1 条指 ProductOffering
    lines = [header(), ontology_decl("l3", "L3 GITS 经营运行本体（SIM）", [SIM + "l1"])]
    for c in L3_CLASSES:
        lines.append(class_decl("siml3", c))
    lines.append("")
    customer_role = {"ofCustomer", "opportunityOfCustomer", "profileOfCustomer", "gateOfCustomer"}
    for p in l3_props:
        d, r = dom.get(p, []), rng.get(p, [])
        domain = map_class(d[0]) if d else None
        if p in customer_role:
            rang = "siml1:CustomerRole"
        elif p == "opportunityForProduct":
            rang = "siml1:ProductOffering"
        elif p == "refersToCustomer":
            rang = "siml1:CustomerRole"  # 04 表未列明，暂定并登记在 attributeRegistry 之外（SIM 暂定解释）
        else:
            rang = map_class(r[0]) if r else None
        lines.append(prop_decl("siml3", p, domain, rang))
    write("tbox/l3-gits-operational.sim.ttl", "\n".join(lines))

    # SHACL：SourceIdentifier 六必填按 D4 包 §2（设计层，非 OWL 数据属性）
    six = ["sourceSystem", "objectType", "originalId", "validFrom", "extractedAt",
           "authorizationBasis"]
    shape_spec = {
        "sourceSystem": ("xsd:string", "MISSING_SOURCE_SYSTEM"),
        "objectType": ("xsd:string", "MISSING_OBJECT_TYPE"),
        "originalId": ("xsd:string", "MISSING_ORIGINAL_ID"),
        "validFrom": ("xsd:date", "MISSING_VALIDITY_WINDOW"),
        "extractedAt": ("xsd:dateTime", "MISSING_EXTRACTED_AT"),
        "authorizationBasis": ("xsd:string", "MISSING_AUTHORIZATION_BASIS"),
    }
    lines = [f"@prefix {k}: <{v}> ." for k, v in sorted({**PREFIXES, "sh": "http://www.w3.org/ns/shacl#"}.items())]
    lines += ["", "siml1:SourceIdentifierShape a sh:NodeShape ;",
              "  sh:targetClass siml1:SourceIdentifier ;",
              '  sh:message "MISSING_SOURCE_IDENTIFIER（fail_closed=true）" ;']
    props = []
    for f in six:
        dt, code = shape_spec[f]
        pat = ' ; sh:pattern "^[A-Za-z][A-Za-z0-9_-]*$"' if f == "originalId" else ""
        props.append(f"  sh:property [ sh:path simfield:{f} ; sh:minCount 1 ; sh:maxCount 1 ; "
                     f"sh:datatype {dt} ; sh:minLength 1 ; sh:message \"{code}\"{pat} ]")
    lines.append(" ;\n".join(props) + " .")
    write("tbox/shapes.sim.ttl", "\n".join(lines))
    return l3_props, six


def read_products():
    g = Graph().parse(str(REPO / INPUTS["product_instances"]), format="turtle")
    out = []
    for s in sorted(g.subjects(RDF.type, URIRef("https://gientech.com/gits/kno/Product"))):
        local = str(s).rsplit("#", 1)[-1].rsplit("/", 1)[-1]
        label = next((str(x) for x in g.objects(s, RDFS.label)), local)
        comment = next((str(x) for x in g.objects(s, RDFS.comment)), "")
        out.append({"local": local, "label": label, "comment": comment,
                    "card": re.search(r"source card:\s*(\S+)", comment).group(1).removesuffix(".md") if "source card:" in comment else local.upper()})
    return out


def read_customers():
    sql = (REPO / INPUTS["customer_seed"]).read_text(encoding="utf-8")
    rows = re.findall(r"VALUES\s*\('(CUST-CORP-\d+)',\s*'([^']+)'", sql)
    return [{"id": i, "name": n} for i, n in rows]


def read_task_types():
    text = (REPO / INPUTS["task_seed"]).read_text(encoding="utf-8")
    return sorted({m for line in text.splitlines() if line.strip()
                   for m in re.findall(r'"task_type":\s*"([A-Z_]+)"', line)})


def build_l4(task_types):
    lines = [f"@prefix {k}: <{v}> ." for k, v in sorted(PREFIXES.items())]
    lines += ["", "siml4:TaskTypeScheme a skos:ConceptScheme ;",
              '  dcterms:hasVersion "0.1.0-SIM" ;',
              '  skos:prefLabel "TaskTypeScheme（SIM 词表，源自 tasks.jsonl）"@zh ;',
              f'  rdfs:comment "{SIM_STATUS}" .']
    for t in task_types:
        lines += ["", f"siml4:{t} a skos:Concept ;",
                  "  skos:inScheme siml4:TaskTypeScheme ;",
                  f'  skos:prefLabel "{t}"@en .']
    write("l4/tasktype-scheme.skos.ttl", "\n".join(lines))

    specs = {
        "ActivationContract": (["contractId", "consumer", "capability", "simStatus"],
                               {"contractId": "SIM-AC-001", "consumer": "GITS",
                                "capability": "SIM-CAP-001", "simStatus": "SIMULATION_ONLY"}),
        "CapabilityPublication": (["publicationId", "capability", "endpoint", "simStatus"],
                                  {"publicationId": "SIM-CAP-001", "capability": "SIM-CAP-001",
                                   "endpoint": "SIM-EP-001", "simStatus": "SIMULATION_ONLY"}),
        "EndpointBinding": (["bindingId", "endpoint", "contractVersion", "simStatus"],
                            {"bindingId": "SIM-EP-001", "endpoint": "SIM-EP-001",
                             "contractVersion": "0.1.0-SIM", "simStatus": "SIMULATION_ONLY"}),
        "ConsumerBinding": (["bindingId", "consumer", "publicationId", "simStatus"],
                            {"bindingId": "SIM-CB-001", "consumer": "GITS",
                             "publicationId": "SIM-CAP-001", "simStatus": "SIMULATION_ONLY"}),
        "ContractVersion": (["version", "compat", "artifact", "simStatus"],
                            {"version": "0.1.0-SIM", "compat": "EXPLICIT_MIGRATION",
                             "artifact": "l4-registry", "simStatus": "SIMULATION_ONLY"}),
    }
    for name, (required, example) in specs.items():
        props = {k: {"type": "string"} for k in required}
        props["simStatus"] = {"const": "SIMULATION_ONLY"}
        dump_json(f"l4/schema/{name}.schema.json", {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": SIM + f"l4/schema/{name}.schema.json",
            "title": name,
            "description": SIM_STATUS,
            "type": "object",
            "required": required,
            "properties": props,
            "additionalProperties": False,
            "examples": [example],
        })


def build_abox(products, customers):
    lines = [header(), ""]
    lines.append('# SIM A-Box 载体：SIM-PRODUCT-CATALOG（13 个产品身份，源自 products.ttl）')
    for p in products:
        lines += ["", f"simprod:{p['local']} a siml1:ProductOffering ;",
                  f'  rdfs:label "{p["label"]}"@zh ;',
                  '  simfield:simCarrier "SIM-PRODUCT-CATALOG" ;',
                  f'  rdfs:comment "{p["comment"]}；SIM 暂定身份，无 SourceIdentifier"@zh .']
    write("abox/sim-products.ttl", "\n".join(lines))

    lines = [header(), "", '# SIM A-Box 载体：SIM-CUSTOMER-MASTER（3 条客户主档，源自 V018 seed）']
    lines.append('# legal_entity / group_relationship 零种子行 ⇒ 无 EnterpriseGroup / GroupMembership 个体；group_flag 布尔不构成实例。')
    for c in customers:
        lines += ["", f"simcust:{c['id']} a siml1:CustomerRole ;",
                  f'  rdfs:label "{c["name"]}"@zh ;',
                  '  simfield:simCarrier "SIM-CUSTOMER-MASTER" .']
    write("abox/sim-customers.ttl", "\n".join(lines))

    lines = [header(), "", '# SIM A-Box 载体：L2 知识卡（13 张，describesProduct 指向 L1 产品身份）']
    lines.append('# 本 SIM 目录的 A-Box 未包含产品关系实例；磁盘另有 30 条 SIM 已批准关系'
                 '（product-relations.SIM.ttl）与 10 条未解析引用（UNRESOLVED.json），不得写成「磁盘零实例」。')
    for p in products:
        lines += ["", f"simcard:card_{p['local']} a siml2:ProductKnowledgeCard ;",
                  f'  rdfs:label "{p["label"]}知识卡"@zh ;',
                  f"  siml2:describesProduct simprod:{p['local']} ;",
                  f'  simfield:sourceCard "{p["card"]}" .']
    write("abox/sim-knowledge-cards.ttl", "\n".join(lines))


def build_mapping():
    text = (REPO / INPUTS["mapping_table"]).read_text(encoding="utf-8")
    entries = []
    for raw in text.splitlines():
        line = raw.replace("**", "")
        m = re.match(r"^\|\s*([A-Za-z]+)\s*\|\s*(保留原名|迁移（原名）|迁移重构|迁移改名|转换制品类型\+重构|转换制品类型)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", line)
        if m:
            entries.append({"baseline": m.group(1), "disposition": m.group(2),
                            "target": m.group(3), "kind": m.group(4), "layer": m.group(5)})
    kept = sum(e["disposition"] == "保留原名" for e in entries)
    remodeled = sum(e["disposition"].startswith("迁移") for e in entries)
    transformed = sum(e["disposition"].startswith("转换制品类型") for e in entries)
    dump_json("mapping.sim.json", {
        "status": SIM_STATUS,
        "source": INPUTS["mapping_table"],
        "entries": sorted(entries, key=lambda e: e["baseline"]),
        "counts": {"total": len(entries), "kept": kept, "remodeled_or_migrated": remodeled,
                   "transformed": transformed, "retired": 0},
        "netNew": {"OWL 类 L1": ["Party", "Organization", "SourceIdentifier"],
                   "OWL 类 L2": ["KnowledgeItem", "Segment", "KnowledgeSource",
                                 "ProductInterpretation", "RuleBundle", "EvidenceBundle", "Projection"],
                   "Schema 对象 L4": ["EndpointBinding", "ConsumerBinding", "ContractVersion"]},
        "equivalencePolicy": {"保留原名": "owl:equivalentClass 候选",
                              "迁移重构/改名": "禁止 equivalentClass，SKOS closeMatch / REMODELED",
                              "转换制品类型": "TRANSFORMED，经注册表 RDF 投影保持图查询"},
    })
    return len(entries), kept, remodeled, transformed


def read_relation_facts():
    from rdflib import Namespace
    g = Graph().parse(str(REPO / INPUTS["sim_product_relations"]), format="turtle")
    ns = Namespace("https://gientech.com/gits/kno/")
    n = sum(len(list(g.subject_objects(ns[p])))
            for p in ["requiresProduct", "complementsProduct", "mutuallyExclusiveWith"])
    u = json.loads((REPO / INPUTS["unresolved_references"]).read_text(encoding="utf-8"))
    cfg = json.loads((REPO / INPUTS["projection_config"]).read_text(encoding="utf-8"))
    return {"simProductRelationInstances": n,
            "unresolvedReferences": u["unresolvedReferenceCount"],
            "relationInstancesInUnresolved": u["relationInstances"],
            "quarantinedAliases": len(cfg.get("quarantinedAliases", [])),
            "formalRelationRelease": cfg.get("formalRelationRelease")}


def attribute_registry():
    """7 条 L2 新增属性 + 4 条 L1 属性：SIM 暂定解释与 03 号 CSV 的逐条差异登记。

    csvDomain/csvRange 来自 03-逐术语权威矩阵-22字段.csv 的「域/值域」列；
    simDomain/simRange 是本 SIM T-Box 的暂定解释，均 NOT_CONFIRMED，不作冻结。
    """
    l2 = "tbox/l2-kert-metamodel.sim.ttl"
    l1 = "tbox/l1-public-core.sim.ttl"
    rows = [
        ("L2", "describesProduct", "ProductKnowledgeCard", "ProductOffering",
         "ProductKnowledgeCard", "ProductOffering", "MATCH"),
        ("L2", "segmentOf", "KnowledgeItem", "Segment",
         "Segment", "KnowledgeItem", "PENDING_RULING"),
        ("L2", "sourcedFrom", "KnowledgeItem", "KnowledgeSource",
         "KnowledgeItem", "KnowledgeSource", "MATCH"),
        ("L2", "interprets", "ProductInterpretation", "ProductOffering",
         "ProductInterpretation", "ProductOffering", "MATCH"),
        ("L2", "rulesFor", "RuleBundle", "ProductOffering",
         "RuleBundle", "ProductOffering", "MATCH"),
        ("L2", "projectionOf", "Projection", "服务版本",
         "Projection", "KnowledgeMapDefinition", "DEVIATION_REGISTERED"),
        ("L2", "evidenceOf", "EvidenceBundle", "目标对象",
         "EvidenceBundle", "KnowledgeItem", "DEVIATION_REGISTERED"),
        ("L1", "memberOfGroup", "Party", "EnterpriseGroup",
         "LegalEntity", "EnterpriseGroup", "DEVIATION_REGISTERED"),
        ("L1", "relatesToGroup", "GroupMembership", "EnterpriseGroup",
         "GroupMembership", "EnterpriseGroup", "MATCH"),
        ("L1", "connectsFrom", "GroupMembership", "Party",
         "GroupMembership", "LegalEntity", "DEVIATION_REGISTERED"),
        ("L1", "connectsTo", "GroupMembership", "Party",
         "GroupMembership", "LegalEntity", "DEVIATION_REGISTERED"),
    ]
    notes = {
        "segmentOf": "待裁定：03 CSV:77 为 KnowledgeItem→Segment，SIM T-Box 为 Segment→KnowledgeItem；"
                     "KERT 两流水线方向相反（Leibniz-KERT/src/kert/application/extract.py:248 对 "
                     "scripts/seed_customer_knowledge.py:355），不得由 TL 裁定或冻结",
        "projectionOf": "03 CSV:81 的 range 为『服务版本』（非 03 CSV 的 OWL 类）；SIM 暂指 KnowledgeMapDefinition",
        "evidenceOf": "03 CSV:82 的 range 为『目标对象』（未指定类型）；SIM 暂指 KnowledgeItem",
        "memberOfGroup": "03 CSV:66 与 04 表:60 为 Party；设计附录 A:322 写 LegalEntity，SIM 暂用 LegalEntity",
        "connectsFrom": "03 CSV:68 为 Party；SIM 暂用 LegalEntity",
        "connectsTo": "03 CSV:69 为 Party；SIM 暂用 LegalEntity",
    }
    return [{"term": t, "layer": layer, "file": l2 if layer == "L2" else l1,
             "csvDomain": cd, "csvRange": cr, "simDomain": sd, "simRange": sr,
             "status": st, "authority": CSV_REL, "note": notes.get(t, ""),
             "disposition": "NOT_CONFIRMED / SIM_TEMPORARY_INTERPRETATION"}
            for layer, t, cd, cr, sd, sr, st in rows]


CSV_REL = "docs/review/ARCH-ONTO-2026-001-rereview-package/03-逐术语权威矩阵-22字段.csv"


def build_meta(products, customers, task_types, six, l3_props, map_counts):
    rel = read_relation_facts()
    dump_json("namespaces.json", {
        "status": SIM_STATUS, "prefixes": PREFIXES,
        "simNamespace": SIM, "authoritativeRootDomain": None,
        "iriPolicy": "PENDING:{NS-L1}#X（D3 未签署，禁止正式根域字面量）",
        "versionIRIPin": None,
        "productionNamespaceUntouched": "https://gientech.com/gits/kno/",
    })
    dump_json("PROVENANCE.json", {
        "status": SIM_STATUS,
        "builder": "build_sim_artifacts.py", "version": "0.1.0-SIM",
        "inputs": {k: {"path": v, "sha256": sha(REPO / v)} for k, v in INPUTS.items()},
        "counts": {"owlClasses": 39, "owlObjectProperties": 36, "owlDatatypeProperties": 0,
                   "skosConceptSchemes": 1, "skosConcepts": len(task_types),
                   "schemaObjects": 5, "modelAssets": 45,
                   "simProductOfferings": len(products), "simCustomerRoles": len(customers),
                   "simKnowledgeCards": len(products),
                   "groupIndividuals": 0, "quarantinedRelationInstances": 0,
                   "sourceIdentifierIndividuals": 0},
        "layers": {"L1": {"owlClasses": 8, "owlObjectProperties": 4, "file": "tbox/l1-public-core.sim.ttl"},
                   "L2": {"owlClasses": 12, "owlObjectProperties": 13, "file": "tbox/l2-kert-metamodel.sim.ttl"},
                   "L3": {"owlClasses": 19, "owlObjectProperties": len(l3_props), "file": "tbox/l3-gits-operational.sim.ttl"},
                   "L4": {"skosConceptSchemes": 1, "schemaObjects": 5,
                          "files": ["l4/tasktype-scheme.skos.ttl", "l4/schema/*.schema.json"]}},
        "inputFacts": {"productRelations": rel},
        "mappingCounts": dict(zip(["total", "kept", "remodeled", "transformed"], map_counts)),
        "sourceIdentifierSixRequired": six,
        "attributeRegistry": attribute_registry(),
        "namedRejections": [
            {"code": "MISSING_SOURCE_IDENTIFIER", "subCode": "MISSING_AUTHORIZATION_BASIS",
             "reason": "演示数据无 authorizationBasis；不发明授权依据，故本 SIM 目录零 SourceIdentifier 个体，fail_closed=true"},
            {"code": "SIM_FORMAL_RELATION_RELEASE_NOT_AUTHORIZED",
             "reason": "30 条 SIM 已批准关系实例在 product-relations.SIM.ttl（simulationOnly=true, formalRelationRelease=NOT_AUTHORIZED）；UNRESOLVED.json 记 30 实例 / 10 未解析（8 PENDING_PRODUCT_CARD + 2 VOID_BY_OWNER_DECISION）；LOOP.yaml:136-141 的 12 为旧配置口径（28 投影 / 12 隔离 = 40 引用），projection-config.json 的 quarantinedAliases 现为空集；本 SIM 目录 A-Box 未投影关系实例"},
        ],
        "decisions": {
            "authorization": "Owner 2026-12-11 授权 TL 基于演示数据与需求自行建议和决策；独立只读评审后 Owner 对 D2/D5 不予确认",
            "D1_framework_stack": "方向保留：Jena 6.2.0 (arq+shacl) + rdflib 7.6 + jsonschema；Wave 2 前拟引入官方 LinkML 运行时；不引入 owlready2/OWLAPI/HermiT/Openllet/RDF4J/Fuseki/TDB2/ROBOT/skosify。pySHACL 与 Kuzu 在本仓未安装未使用 ⇒ 未验证（仅 KERT 侧声明 pySHACL 0.40.1 / Kuzu 0.11.3）",
            "D2_model_baseline": "NOT_CONFIRMED（Owner 不予确认）：45 项口径与 L1/L2/L3 SIM T-Box、L2 新增 7 条属性 domain/range 不作冻结；逐条差异见 README §5 对照表",
            "D3_refersToCustomer": "方向保留：domain=LegalEntity、range=CustomerRole，登记 REMODELED；不使用 owl:equivalentClass",
            "D4_missing_authorization": "方向保留：authorizationBasis 缺失 ⇒ 零 SourceIdentifier 个体 + 具名拒绝；不发明授权依据",
            "D5_delivery_strategy": "NOT_CONFIRMED（Owner 不予确认）：不得称『技术设计基线定型』；本批次仅为未越界的沙箱演练，只改现有文件、不新增候选文档",
            "D6_skos_and_shapes": "方向保留：SKOS 词表用 rdflib 编写 + SHACL 形状校验；Shape 按 publish/ingest/runtime 三场景，废止每类一 Shape",
        },
        "externalDependencies": [
            "D3 正式根域 / D2 产品分类 / D4 A-Box 会签：需 Owner 数据或签署，TL 不代签",
            "独立 QA 与四 Owner 分域激活：按定义不得由 TL/AI 代做",
        ],
        "notDone": ["未改 specs/", "未改 generated/", "未改 CONTRACT_INDEX.yaml",
                    "未改冻结复审包 01~14", "未切换消费入口",                     "未标 ACTIVE / DESIGN_APPROVED / QA_PASS",
                    "未记任何门禁结论（含 DEV_SELF_CHECK_PASS），亦未记 QA_PASS / DESIGN_APPROVED / ARCHITECTURE_COMMITTEE_APPROVED"],
        "gateStateUnchanged": "RETURN_TO_HLD / Wave 0~3 + owner_activated BLOCKED",
        "indexFreshness": "INDEX_ABSENT",
    })
    write("VERSION", "0.1.0-SIM")


def main():
    _, _, obj, dom, rng = read_baseline()
    l3_props, six = build_tbox(dom, rng, obj)
    products, customers, task_types = read_products(), read_customers(), read_task_types()
    build_l4(task_types)
    build_abox(products, customers)
    counts = build_mapping()
    build_meta(products, customers, task_types, six, l3_props, counts)
    print(f"SIM artifacts built: 39 OWL classes / 36 object properties / "
          f"1 SKOS scheme ({len(task_types)} concepts) / 5 schemas / "
          f"{len(products)} product offerings / {len(customers)} customer roles / "
          f"mapping {counts}")


if __name__ == "__main__":
    main()
