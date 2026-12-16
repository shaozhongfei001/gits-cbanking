#!/usr/bin/env python3
"""ONTO1 SIM 四层制品守卫（CANDIDATE 级，非 Loop 门禁）。

用法：.venv/bin/python onto_split_sim_check.py --gate | --selftest
--selftest 在临时副本做结构变异 + 语义破坏变异并断言具名判据拦下，
另以 P0 合法六字段 SourceIdentifier 作为不得误杀的正例。
"""
from __future__ import annotations

import argparse
import csv
import functools
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

from rdflib import Graph, RDF, RDFS, OWL, URIRef, Literal
from rdflib.namespace import SKOS, SH
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent
REPO = next(p for p in (ROOT, *ROOT.parents) if (p / "specs").is_dir())
SIM = "https://onto1.sim.invalid/"
PROD = "https://gientech.com/gits/kno/"
SIM_STATUS = "SIMULATION_ONLY / NOT_AUTHORITATIVE / SIM_DESIGN_ONLY / NOT_EFFECTIVE"
TBOX = ["tbox/l1-public-core.sim.ttl", "tbox/l2-kert-metamodel.sim.ttl",
        "tbox/l3-gits-operational.sim.ttl"]
ABOX = ["abox/sim-products.ttl", "abox/sim-customers.ttl", "abox/sim-knowledge-cards.ttl"]
CSV_REL = "docs/review/ARCH-ONTO-2026-001-rereview-package/03-逐术语权威矩阵-22字段.csv"
MAPPING_REL = "docs/review/ARCH-ONTO-2026-001-rereview-package/04-基线32项映射表.md"
BASELINE_REL = "specs/semantic/gits-core.owl.ttl"
SIM_RELATIONS_REL = "specs/knowledge-architecture/instances/product/sim/product-relations.SIM.ttl"
UNRESOLVED_REL = "specs/knowledge-architecture/instances/product/UNRESOLVED.json"
PROJECTION_REL = "specs/knowledge-architecture/instances/product/projection-config.json"
TEST_SHAPE_RESOURCE_REL = "adapters/semantic-jena/src/test/resources/onto1-sim/shapes.sim.ttl"
SHAPE_REL = "tbox/shapes.sim.ttl"
SHAPE_SOURCE_SHA256 = "cd0a584af86c721b80e7f13f5794e1f301d9e3c75a1c5bc012affb60d44ddb3f"
ORIGINAL_ID_PATTERN = "^[A-Za-z][A-Za-z0-9_-]*$"
# D4 决策包 §2 的六必填（ONTO1-D4-决策包-V1.0.md:122-127），非旧稿的 sourceVersion 口径
SIX = ["sourceSystem", "objectType", "originalId", "validFrom", "extractedAt",
       "authorizationBasis"]
SIX_DATATYPES = {"sourceSystem": "string", "objectType": "string", "originalId": "string",
                 "validFrom": "date", "extractedAt": "dateTime", "authorizationBasis": "string"}
NAMED_CLASSES = {
    "tbox/l1-public-core.sim.ttl": ["Party", "Organization", "LegalEntity", "CustomerRole",
                                    "EnterpriseGroup", "GroupMembership", "ProductOffering",
                                    "SourceIdentifier"],
    "tbox/l2-kert-metamodel.sim.ttl": ["ProductKnowledgeCard", "ProductKnowledgeVersion",
                                       "KnowledgeMapDefinition", "SkillDefinition",
                                       "AssetDefinition", "KnowledgeItem", "Segment",
                                       "KnowledgeSource", "ProductInterpretation", "RuleBundle",
                                       "EvidenceBundle", "Projection"],
    "tbox/l3-gits-operational.sim.ttl": ["OperatingCase", "Claim", "Evidence", "Evaluation",
                                         "Action", "Receipt", "HumanConfirmation", "HumanGate",
                                         "Interaction", "InteractionExtension", "Opportunity",
                                         "OpportunitySignal", "Commitment", "ExternalEvent",
                                         "KycGapProfile", "PolicyRule", "AuditTraceEntry",
                                         "RelationshipReport", "Task"],
}
NAMED_PROPERTIES = {
    "tbox/l1-public-core.sim.ttl": ["memberOfGroup", "relatesToGroup", "connectsFrom", "connectsTo"],
    "tbox/l2-kert-metamodel.sim.ttl": ["cardOfProduct", "versionOfProduct", "supersedesVersion",
                                       "requiresProduct", "complementsProduct", "mutuallyExclusiveWith",
                                       "describesProduct", "segmentOf", "sourcedFrom", "interprets",
                                       "rulesFor", "projectionOf", "evidenceOf"],
    "tbox/l3-gits-operational.sim.ttl": ["authorizedBy", "belongsToCase", "commitmentInCase",
                                         "extensionOfInteraction", "fromInteraction", "gateInCase",
                                         "gateOfCustomer", "inCase", "ofCustomer",
                                         "opportunityForProduct", "opportunityInCase",
                                         "opportunityOfCustomer", "producedReceipt",
                                         "profileOfCustomer", "refersToCustomer", "reportInCase",
                                         "signalInCase", "subTaskOf", "supportedBy"],
}
BASE_TO_SIM = {"Customer": "CustomerRole", "CorporateGroup": "EnterpriseGroup",
               "GroupRelationship": "GroupMembership", "Product": "ProductOffering",
               "KnowledgeMap": "KnowledgeMapDefinition", "Asset": "AssetDefinition",
               "Skill": "SkillDefinition"}
NAMED_SHACL_MESSAGES = ["MISSING_SOURCE_IDENTIFIER", "MISSING_SOURCE_SYSTEM",
                        "MISSING_OBJECT_TYPE", "MISSING_ORIGINAL_ID", "MISSING_VALIDITY_WINDOW",
                        "MISSING_EXTRACTED_AT", "MISSING_AUTHORIZATION_BASIS"]
FORBIDDEN_LABELS = {"ACTIVE", "DESIGN_APPROVED", "ARCHITECTURE_COMMITTEE_APPROVED", "QA_PASS",
                    "OWNER_ACTIVATED", "FROZEN", "CONFORMANCE", "PASS"}
ZH_CLAIM_KEYWORDS = ("已生效", "已激活", "冻结为", "设计基线定型", "只需签", "只需签署",
                     "正式生效", "无需批准", "已批准生效")
# 第三轮加固（FAIL-2026-12-12-01 N2）：不再要求整串等于标签/封闭键名表。
CLAIM_STEMS = ("active", "approve", "frozen", "activat", "pass", "conformance", "effective")
ZH_CLAIM_STEMS = ("生效", "已冻结", "定稿", "启用", "满足", "执行并通过")
CLAIM_KEYS_LOWER = {"active", "frozen", "design_approved", "architecture_committee_approved",
                    "qa_pass", "owner_activated", "conformance", "status", "verdict", "gate",
                    "state", "record_kind"}
# C9 逐行白名单：键为相对路径，值为允许出现禁用词的**精确行内容** sha256 前缀。
# 新增/改写任何含禁用词的行都必须在此显式登记，否则 C9 判红（不再「句中有否定字就放行」）。
NEGATION_LINE_WHITELIST: dict[str, set[str]] = {
    "README.md": {
        "6fd6b9359fdf8fc9",  # :11 不入 evidence/、不进 Gate 判定、不记各类 PASS
        "009ecbcb5a029cbd",  # :17 不是权威拆分、没有 ACTIVE 契约库
        "5ddb43b87dd1bb66",  # :9 owner_activated 仍 BLOCKED（大小写无关匹配后的否定语境）
        "ad72737e59338e6d",  # :59 C1~C16 判据说明 + battery5 不覆盖声明（示例词按既有摘要白名单放行）
        "b151004f10d8e5b6",  # :63 生产命名空间未出现在任何 SIM 制品
        "ee2f7dbbc264122a",  # :67 候选非 Gate 结论、不得称基线定型
        "05a2e0216c2ec63d",  # :75 D5 NOT_CONFIRMED、不等于技术设计基线定型
        "37fb70c139817f43",  # :107 Wave 1 五条件 0/5 未执行
        "6fc0b8b1df46d32f",  # :112 G6 三跃迁未达成
        "cd6c02ed09495e9f",  # :114 冻结 CQ/R 一律 NOT_EVALUATED
        "22c34b1ab4be1823",  # :116 旧标签已撤回的口径更正
        "9e3e40c56008d21c",  # :123 16/40 + 12/17 判据数；不产生 DESIGN_APPROVED / QA_PASS
        "6c82b18abe827ffa",  # :127 未改权威目录、未标 ACTIVE / FROZEN
    },
    "rehearsal/wave1/contract-library/REFERENCE-ALIGNMENT.md": {
        "533bdc8a8c802a8e",  # :4 禁用 CONFORMANCE 字样
    },
}
# JSON 字符串值中含中文关键词但属明确否定语境的，同样按内容摘要逐值白名单
NEGATION_JSON_WHITELIST = {"3c99cff48c3c778b", "2584e58b7ddab94b",
                           "17eaf1cedd50e4e5", "1d629bca1b161cdb"}
# C14 扩到 README 后，明确否定「不是 40 处全隔离」的行按摘要放行（A03 新增肯定行不在表内）
STALE_LINE_WHITELIST: dict[str, set[str]] = {"README.md": {"d859b2ecaefa8185"}}
# 基线 gits-core.owl.ttl 中 belongsToCase 无 domain、有 range；作为具名例外登记，不再放宽其它属性
DOMAIN_RANGE_EXCEPTIONS = {"tbox/l3-gits-operational.sim.ttl": {"belongsToCase": (0, 1)}}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse(root: Path, rel: str) -> Graph:
    return Graph().parse(str(root / rel), format="turtle")


def count(g: Graph, typ) -> int:
    return len(set(g.subjects(RDF.type, typ)))


def local(term) -> str:
    return str(term).rsplit("#", 1)[-1].rsplit("/", 1)[-1]


@functools.lru_cache(maxsize=1)
def baseline_graph() -> Graph:
    return Graph().parse(str(REPO / BASELINE_REL), format="turtle")


def csv_property_specs() -> dict[str, str]:
    """03 号 CSV 全部 OWL 对象属性（36 条）及其「域/值域」原文。"""
    with (REPO / CSV_REL).open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    return {r["termId"]: r.get("域/值域", "")
            for r in rows if r.get("概念类型") == "OWL对象属性"}


def csv_domain_range() -> dict[str, tuple[str, str]]:
    out = {}
    for term, spec in csv_property_specs().items():
        if "→" in spec:
            d, r = spec.split("→", 1)
            out[term] = (strip_note(d), strip_note(r))
    return out


def strip_note(value: str) -> str:
    return re.sub(r"\(.*?\)", "", value).strip()


def sim_class(name: str) -> str:
    return BASE_TO_SIM.get(name, name)


def baseline_pair(term: str) -> tuple[str | None, str | None]:
    p = URIRef(PROD + term)
    doms = [local(x) for x in baseline_graph().objects(p, RDFS.domain)]
    rngs = [local(x) for x in baseline_graph().objects(p, RDFS.range)]
    return ((sim_class(doms[0]) if doms else None),
            (sim_class(rngs[0]) if rngs else None))


def expected_pair(term: str, spec: str) -> tuple[str | None, str | None]:
    """CSV 写明域/值域则直接取；写「见基线OWL」的回基线 gits-core.owl.ttl 取。"""
    if "→" in spec:
        d, r = strip_note(spec.split("→", 1)[0]), strip_note(spec.split("→", 1)[1])
        if d == "见基线OWL":
            d, _ = baseline_pair(term)
        return d, r
    return baseline_pair(term)


def line_digest(line: str) -> str:
    return hashlib.sha256(line.strip().encode("utf-8")).hexdigest()[:16]


def mapping_authority() -> list[dict]:
    entries = []
    for raw in (REPO / MAPPING_REL).read_text(encoding="utf-8").splitlines():
        line = raw.replace("**", "")
        m = re.match(r"^\|\s*([A-Za-z]+)\s*\|\s*(保留原名|迁移（原名）|迁移重构|迁移改名|转换制品类型\+重构|转换制品类型)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", line)
        if m:
            entries.append({"baseline": m.group(1), "disposition": m.group(2),
                            "target": m.group(3), "kind": m.group(4), "layer": m.group(5)})
    return sorted(entries, key=lambda e: e["baseline"])


def label_hits(text: str) -> list[str]:
    """禁用标签词边界匹配：忽略大小写、空格/连字符/斜杠（N19/X01/X10）。"""
    upper = text.upper()
    hits = []
    for lab in FORBIDDEN_LABELS:
        sep = r"[\s\-/_]*" if "_" in lab else r"[\s/]*"
        body = sep.join(map(re.escape, lab.split("_")))
        if re.search(r"(?<![A-Z0-9_-])" + body + r"(?![A-Z0-9_-])", upper):
            hits.append(lab)
    return hits


def claim_key(key: str | None) -> bool:
    kl = str(key).lower()
    return kl in CLAIM_KEYS_LOWER or any(s in kl for s in CLAIM_STEMS)


def claim_value(value) -> bool:
    return value is True or (isinstance(value, str)
                             and (bool(label_hits(value)) or value.strip().lower() == "true"))


def scan_claims(root: Path) -> list[str]:
    """内容级状态纪律扫描：词边界标签 + 键名/中文词干 + 逐行/逐值白名单。
    JSON 对象的字符串值与数组内字符串同等检查（N1）；不再要求整串等于标签或封闭键名表（N2）。"""
    hits: list[str] = []

    def check_str(v: str, key: str | None, rel: str, in_list: bool) -> None:
        kl = str(key).lower() if key is not None else ""
        where = "数组字符串" if in_list else "字符串值"
        labs = label_hits(v)
        if labs and not claim_key(key) and line_digest(v) not in NEGATION_JSON_WHITELIST:
            hits.append(f"{rel}:{key}={v.strip()}（{where}禁用标签 {labs}）")
        if PROD in v and kl != "productionnamespaceuntouched":
            hits.append(f"{rel}:{key}={v} 生产命名空间（{where}）")
        if any(w in v for w in ZH_CLAIM_KEYWORDS + ZH_CLAIM_STEMS) \
                and line_digest(v) not in NEGATION_JSON_WHITELIST:
            hits.append(f"{rel}:{key} 中文肯定式关键词（{where}）")

    def walk(obj, key: str | None, rel: str) -> None:
        if isinstance(obj, dict):
            for k, v in obj.items():
                if claim_key(k) and claim_value(v):
                    hits.append(f"{rel}:{k}={v}（键名/值构成肯定式声明）")
                if isinstance(v, str):
                    check_str(v, k, rel, False)
                walk(v, k, rel)
        elif isinstance(obj, list):
            for v in obj:
                if isinstance(v, str):
                    check_str(v, key, rel, True)
                walk(v, key, rel)

    for f in sorted(root.rglob("*")):
        if not f.is_file() or "__pycache__" in f.parts:
            continue
        rel = str(f.relative_to(root))
        if f.suffix == ".json":
            try:
                walk(json.loads(f.read_text(encoding="utf-8")), None, rel)
            except (ValueError, UnicodeDecodeError):
                hits.append(f"{rel}: JSON 不可解析")
        elif f.suffix in {".md", ".ttl"}:
            allowed = NEGATION_LINE_WHITELIST.get(rel, set())
            for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if (label_hits(line) or PROD in line
                        or any(w in line for w in ZH_CLAIM_KEYWORDS + ZH_CLAIM_STEMS)):
                    if line_digest(line) not in allowed:
                        hits.append(f"{rel}:{i} {line.strip()[:80]}")
    return hits


def checks(root: Path) -> list[tuple[str, str]]:
    """返回失败列表 (code, detail)。空列表 = PASS。"""
    bad: list[tuple[str, str]] = []

    def expect(code: str, ok: bool, detail: str) -> None:
        if not ok:
            bad.append((code, detail))

    gs = {rel: parse(root, rel) for rel in TBOX + ABOX + ["l4/tasktype-scheme.skos.ttl", "tbox/shapes.sim.ttl"]}

    # C1 39 OWL 类 = 8 + 12 + 19
    per_class = [count(gs[r], OWL.Class) for r in TBOX]
    expect("C1_OWL_CLASSES_39", per_class == [8, 12, 19] and sum(per_class) == 39,
           f"OWL 类分层 {per_class} ≠ [8,12,19]")

    # C2 36 对象属性 = 4 + 13 + 19；数据属性 0
    per_prop = [count(gs[r], OWL.ObjectProperty) for r in TBOX]
    dps = sum(count(gs[r], OWL.DatatypeProperty) for r in gs)
    expect("C2_OWL_PROPERTIES_36", per_prop == [4, 13, 19] and sum(per_prop) == 36 and dps == 0,
           f"对象属性 {per_prop} ≠ [4,13,19] 或数据属性 {dps} ≠ 0")

    # C3 1 SKOS 概念体系 + 3 个具名概念（非 OWL 类）；概念数/挂载不得被清零
    scheme = parse(root, "l4/tasktype-scheme.skos.ttl")
    concepts = {local(s) for s in scheme.subjects(RDF.type, SKOS.Concept)}
    in_scheme = len(list(scheme.subject_objects(SKOS.inScheme)))
    expect("C3_SKOS_SCHEME_1", count(scheme, SKOS.ConceptScheme) == 1 and count(scheme, OWL.Class) == 0
           and concepts == {"BANK_DELIVERABLE", "FOLLOW_UP", "SPECIALIST_COLLAB"}
           and in_scheme == 3,
           f"ConceptScheme={count(scheme, SKOS.ConceptScheme)}, OWL类={count(scheme, OWL.Class)}, "
           f"概念={sorted(concepts)}, inScheme={in_scheme}")

    # C4 5 个 Schema 对象，且 examples 通过 Draft 2020-12 校验
    schema_files = sorted((root / "l4/schema").glob("*.schema.json"))
    schema_ok = len(schema_files) == 5
    detail = []
    for f in schema_files:
        doc = json.loads(f.read_text(encoding="utf-8"))
        try:
            Draft202012Validator.check_schema(doc)
            for ex in doc.get("examples", []):
                errs = list(Draft202012Validator(doc).iter_errors(ex))
                if errs:
                    schema_ok = False
                    detail.append(f"{f.name}: {errs[0].message}")
        except Exception as exc:  # noqa: BLE001
            schema_ok = False
            detail.append(f"{f.name}: {exc}")
    expect("C4_SCHEMA_OBJECTS_5", schema_ok, f"schema 数={len(schema_files)}；{'; '.join(detail)}")

    # C5 32→45 映射：计数 + 逐条内容（target/disposition/kind/layer）必须回源 04 表
    mp = json.loads((root / "mapping.sim.json").read_text(encoding="utf-8"))
    c = mp.get("counts", {})
    authority = mapping_authority()
    actual = mp.get("entries", [])
    content_ok = actual == authority
    expect("C5_MAPPING_32", c == {"total": 32, "kept": 19, "remodeled_or_migrated": 10,
                                  "transformed": 3, "retired": 0}
           and len(actual) == 32 and content_ok
           and c["kept"] == sum(e["disposition"] == "保留原名" for e in actual)
           and c["remodeled_or_migrated"] == sum(e["disposition"].startswith("迁移") for e in actual)
           and c["transformed"] == sum(e["disposition"].startswith("转换制品类型") for e in actual),
           f"映射计数 {c}；逐条回源 04 表={content_ok}")

    # C6 imports + IRI 政策：L2/L3 各 imports L1；无 versionIRI 钉值、无生产命名空间
    imports = sorted(str(o) for r in TBOX for o in gs[r].objects(None, OWL.imports))
    pins = [(r, str(o)) for r in gs for o in gs[r].objects(None, OWL.versionIRI)]
    prod_hits = [r for r in gs if any(PROD in str(x) for x in gs[r].all_nodes() if hasattr(x, "startswith"))]
    txt_hits = [r for r in gs if PROD in (root / r).read_text(encoding="utf-8")]
    expect("C6_IMPORTS_AND_IRI_POLICY", imports == [SIM + "l1", SIM + "l1"]
           and not pins and not prod_hits and not txt_hits,
           f"imports={imports}, versionIRI={pins}, 生产命名空间={txt_hits}")

    # C7 A-Box 夹具：13 产品 / 3 客户 / 13 知识卡 / 13 describesProduct 链接；集团与隔离关系零实例
    po = URIRef(SIM + "l1#ProductOffering")
    cr = URIRef(SIM + "l1#CustomerRole")
    pkc = URIRef(SIM + "l2#ProductKnowledgeCard")
    eg = URIRef(SIM + "l1#EnterpriseGroup")
    gm = URIRef(SIM + "l1#GroupMembership")
    dp = URIRef(SIM + "l2#describesProduct")
    abox = Graph()
    for r in ABOX:
        abox += gs[r]
    n_po, n_cr, n_pkc = count(abox, po), count(abox, cr), count(abox, pkc)
    links = len(list(abox.subject_objects(dp)))
    good_links = len([o for _, o in abox.subject_objects(dp) if (o, RDF.type, po) in abox])
    group = count(abox, eg) + count(abox, gm)
    quarantined = sum(len(list(abox.subject_objects(URIRef(SIM + "l2#" + p))))
                      for p in ["requiresProduct", "complementsProduct", "mutuallyExclusiveWith"])
    expect("C7_ABOX_FIXTURES", (n_po, n_cr, n_pkc, links) == (13, 3, 13, 13) and group == 0
           and quarantined == 0 and good_links == 13,
           f"ProductOffering={n_po}, CustomerRole={n_cr}, PKC={n_pkc}, describesProduct={links}, "
           f"指向产品身份的链接={good_links}, 集团个体={group}, 隔离关系实例={quarantined}")

    # C8 SourceIdentifier fail-closed：缺 authorizationBasis 时零实例；六字段齐全的合法个体不得误杀
    si = URIRef(SIM + "l1#SourceIdentifier")
    n_si = count(abox, si)
    prov = json.loads((root / "PROVENANCE.json").read_text(encoding="utf-8"))
    shapes = (root / "tbox/shapes.sim.ttl").read_text(encoding="utf-8")
    rejections = {r.get("subCode") for r in prov.get("namedRejections", [])}
    si_nodes = set(abox.subjects(RDF.type, si))
    auth_nodes = set(abox.subjects(URIRef(SIM + "fields/authorizationBasis"), None))
    def legal_si(s) -> bool:
        for f in SIX:
            vals = list(abox.objects(s, URIRef(SIM + "fields/" + f)))
            if len(vals) != 1 or not isinstance(vals[0], Literal) or not str(vals[0]).strip():
                return False
            dt = vals[0].datatype or URIRef("http://www.w3.org/2001/XMLSchema#string")
            if dt != URIRef("http://www.w3.org/2001/XMLSchema#" + SIX_DATATYPES[f]):
                return False
            if f == "originalId" and not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", str(vals[0])):
                return False
        return True
    legal = all(legal_si(s) for s in si_nodes) and auth_nodes == si_nodes
    fail_closed = n_si == 0 and "MISSING_AUTHORIZATION_BASIS" in rejections
    expect("C8_SOURCE_IDENTIFIER_FAIL_CLOSED",
           prov.get("sourceIdentifierSixRequired") == SIX
           and all(f"simfield:{f}" in shapes for f in SIX)
           and (fail_closed or legal) and auth_nodes <= si_nodes,
           f"SourceIdentifier 个体={n_si}, 合法六字段={legal}, fail_closed={fail_closed}, "
           f"具名拒绝={rejections}, 发明授权依据={auth_nodes - si_nodes}")

    # C9 状态纪律：内容级扫描（不依赖精确串），禁用标签只允许出现在否定/隔离语境
    readme = (root / "README.md").read_text(encoding="utf-8")
    status_text = prov.get("status", "")
    forbidden = [f for f in root.rglob("*") if f.is_file()
                 and ("CONFORMANCE" in f.name or "ACTIVE" in f.name)]
    claim_hits = scan_claims(root)
    expect("C9_STATUS_DISCIPLINE", status_text == SIM_STATUS
           and all(s in readme for s in ["SIMULATION_ONLY", "NOT_AUTHORITATIVE", "NOT_EFFECTIVE"])
           and not forbidden and not claim_hits,
           f"status={status_text!r}, 禁用文件名={[f.name for f in forbidden]}, 肯定式声明={claim_hits}")

    # C11 T-Box 与 03 号 CSV 全部 36 条对象属性交叉核对；11 条登记偏差须在 PROVENANCE 逐条留痕
    csv_specs = csv_property_specs()
    csv_dr = csv_domain_range()
    registry = prov.get("attributeRegistry", [])
    registered = {e.get("term"): e for e in registry}
    cross = []
    declared: dict[str, tuple[str, list[str], list[str]]] = {}
    for rel in TBOX:
        for p in gs[rel].subjects(RDF.type, OWL.ObjectProperty):
            t = local(p)
            if t in declared:
                cross.append(f"{t}: 对象属性重复声明")
            declared[t] = (rel, [local(x) for x in gs[rel].objects(p, RDFS.domain)],
                           [local(x) for x in gs[rel].objects(p, RDFS.range)])
    if set(declared) != set(csv_specs):
        cross.append(f"属性名单与 03 CSV 不符：缺 {sorted(set(csv_specs) - set(declared))}, "
                     f"多 {sorted(set(declared) - set(csv_specs))}")
    for e in registry:
        t, rel = e.get("term"), e.get("file")
        dr = csv_dr.get(t)
        g = gs.get(rel)
        if g is None:
            cross.append(f"{t}: 未登记文件 {rel}")
            continue
        p = URIRef((SIM + ("l1#" if e.get("layer") == "L1" else "l2#")) + t)
        doms = [local(x) for x in g.objects(p, RDFS.domain)]
        rngs = [local(x) for x in g.objects(p, RDFS.range)]
        if dr != (e.get("csvDomain"), e.get("csvRange")):
            cross.append(f"{t}: CSV {dr} ≠ 登记 {(e.get('csvDomain'), e.get('csvRange'))}")
        if (doms, rngs) != ([e.get("simDomain")], [e.get("simRange")]):
            cross.append(f"{t}: T-Box {(doms, rngs)} ≠ 暂定 {([e.get('simDomain')], [e.get('simRange')])}")
        if e.get("status") not in {"MATCH", "DEVIATION_REGISTERED", "PENDING_RULING"}:
            cross.append(f"{t}: 非法状态 {e.get('status')}")
        if (e.get("simDomain"), e.get("simRange")) != (e.get("csvDomain"), e.get("csvRange")) \
                and e.get("status") == "MATCH":
            cross.append(f"{t}: 与 CSV 不符却标 MATCH")
    if next((e for e in registry if e.get("term") == "segmentOf"), {}).get("status") != "PENDING_RULING":
        cross.append("segmentOf 必须为 PENDING_RULING（待裁定）")
    for t, spec in csv_specs.items():
        if t in registered:
            continue
        d, r = expected_pair(t, spec)
        got = declared.get(t)
        if got is None:
            continue
        exp = ([d] if d else [], [r] if r else [])
        if (got[1], got[2]) != exp:
            cross.append(f"{t}: T-Box {(got[1], got[2])} ≠ CSV/基线 {exp}（原文 {spec}）")
    expect("C11_TBOX_ATTRIBUTE_CROSSCHECK",
           len(csv_specs) == 36 and len(registry) == 11 and set(registered) <= set(csv_specs)
           and not cross,
           f"CSV 属性={len(csv_specs)}, 登记偏差={len(registry)}, T-Box 属性={len(declared)}；偏差={cross}")

    # C12 SHACL 具名约束：目标类、具名码、datatype、minLength、minCount、pattern 不得被掏空
    sg = gs["tbox/shapes.sim.ttl"]
    shape_nodes = list(sg.subjects(RDF.type, SH.NodeShape))
    shape_ok = len(shape_nodes) == 1
    detail12 = []
    if shape_ok:
        node = shape_nodes[0]
        targets = [local(x) for x in sg.objects(node, SH.targetClass)]
        if targets != ["SourceIdentifier"]:
            shape_ok, _ = False, detail12.append(f"targetClass={targets}")
        if "MISSING_SOURCE_IDENTIFIER" not in str(list(sg.objects(node, SH.message))):
            shape_ok = False
            detail12.append("形状级具名码缺失")
        props = list(sg.objects(node, SH.property))
        seen = set()
        for b in props:
            paths = [local(x) for x in sg.objects(b, SH.path)]
            f = paths[0] if len(paths) == 1 else None
            seen.add(f)
            need = {"minCount": 1, "maxCount": 1, "minLength": 1}
            for k, v in need.items():
                vals = [int(x) for x in sg.objects(b, getattr(SH, k))]
                if vals != [v]:
                    shape_ok = False
                    detail12.append(f"{f}.{k}={vals}")
            dts = [local(x) for x in sg.objects(b, SH.datatype)]
            if dts != [SIX_DATATYPES.get(f)]:
                shape_ok = False
                detail12.append(f"{f}.datatype={dts}")
            msgs = [str(x) for x in sg.objects(b, SH.message)]
            if len(msgs) != 1 or msgs[0] not in NAMED_SHACL_MESSAGES or "MISSING_" not in msgs[0]:
                shape_ok = False
                detail12.append(f"{f}.message={msgs}")
            if f == "originalId":
                pats = [str(x) for x in sg.objects(b, SH.pattern)]
                if pats != [ORIGINAL_ID_PATTERN]:
                    shape_ok = False
                    detail12.append(f"originalId.pattern={pats}（应 {ORIGINAL_ID_PATTERN}）")
        if len(props) != 6 or seen != set(SIX):
            shape_ok = False
            detail12.append(f"property 数={len(props)}, paths={sorted(str(x) for x in seen)}")
    expect("C12_SHACL_NAMED_CONSTRAINTS", shape_ok, f"NodeShape={len(shape_nodes)}；{'; '.join(detail12)}")

    # C13 具名类/属性与 domain-range 完整性：禁止「计数对但名字全改」或「删光 domain/range」
    detail13 = []
    for rel, names in NAMED_CLASSES.items():
        got = {local(s) for s in gs[rel].subjects(RDF.type, OWL.Class)}
        if got != set(names):
            detail13.append(f"{rel} 类名差集={sorted(set(names) ^ got)}")
    for rel, names in NAMED_PROPERTIES.items():
        got = {local(s) for s in gs[rel].subjects(RDF.type, OWL.ObjectProperty)}
        if got != set(names):
            detail13.append(f"{rel} 属性名差集={sorted(set(names) ^ got)}")
    if set().union(*[set(v) for v in NAMED_PROPERTIES.values()]) != set(csv_property_specs()):
        detail13.append("具名属性名单与 03 CSV 的 36 条对象属性不一致")
    for rel in TBOX:
        ps = list(gs[rel].subjects(RDF.type, OWL.ObjectProperty))
        exc = DOMAIN_RANGE_EXCEPTIONS.get(rel, {})
        missing = [local(p) for p in ps
                   if (len(list(gs[rel].objects(p, RDFS.domain))) != 1
                       or len(list(gs[rel].objects(p, RDFS.range))) != 1)
                   and local(p) not in exc]
        if missing:
            detail13.append(f"{rel} domain/range 缺失={missing}")
        for name, (nd, nr) in exc.items():
            p = next((x for x in ps if local(x) == name), None)
            got = ((len(list(gs[rel].objects(p, RDFS.domain))),
                    len(list(gs[rel].objects(p, RDFS.range)))) if p is not None else None)
            if got != (nd, nr):
                detail13.append(f"{rel} 已登记的例外 {name} 现为 {got}（应 {(nd, nr)}）")
    l1 = gs[TBOX[0]]
    if (URIRef(SIM + "l1#Organization"), RDFS.subClassOf, URIRef(SIM + "l1#Party")) not in l1 \
            or (URIRef(SIM + "l1#LegalEntity"), RDFS.subClassOf, URIRef(SIM + "l1#Organization")) not in l1:
        detail13.append("L1 subClassOf 链被破坏")
    expect("C13_NAMED_TBOX_STRUCTURE", not detail13, "; ".join(detail13))

    # C14 产品关系事实：PROVENANCE.inputFacts 必须由三个权威输入实算，且不得回到 40 处口径
    rel_g = Graph().parse(str(REPO / SIM_RELATIONS_REL), format="turtle")
    n_rel = sum(len(list(rel_g.subject_objects(URIRef(PROD + p))))
                for p in ["requiresProduct", "complementsProduct", "mutuallyExclusiveWith"])
    u = json.loads((REPO / UNRESOLVED_REL).read_text(encoding="utf-8"))
    cfg = json.loads((REPO / PROJECTION_REL).read_text(encoding="utf-8"))
    computed = {"simProductRelationInstances": n_rel,
                "unresolvedReferences": u["unresolvedReferenceCount"],
                "relationInstancesInUnresolved": u["relationInstances"],
                "quarantinedAliases": len(cfg.get("quarantinedAliases", [])),
                "formalRelationRelease": cfg.get("formalRelationRelease")}
    # A03：陈旧口径不得只扫 PROVENANCE，README 写回同样拦下；明确否定行按摘要放行
    prov_text = (root / "PROVENANCE.json").read_text(encoding="utf-8")
    stale_lexicon = ("QUARANTINED_UNRESOLVED", "40 处全隔离", "40 处 QUARANTINED")
    stale_terms = [f"PROVENANCE.json:{t}" for t in stale_lexicon if t in prov_text]
    allowed = STALE_LINE_WHITELIST.get("README.md", set())
    for i, line in enumerate((root / "README.md").read_text(encoding="utf-8").splitlines(), 1):
        if any(t in line for t in stale_lexicon) and line_digest(line) not in allowed:
            stale_terms.append(f"README.md:{i}")
    expect("C14_INPUT_FACTS_GROUNDING",
           prov.get("inputFacts", {}).get("productRelations") == computed
           and computed["simProductRelationInstances"] == 30
           and computed["unresolvedReferences"] == 10
           and computed["quarantinedAliases"] == 0
           and not stale_terms,
           f"实算={computed}, PROVENANCE={prov.get('inputFacts', {}).get('productRelations')}, 陈旧口径={stale_terms}")

    # C15 测试资源同步：Jena 测试资源正文必须逐字等于候选形状，头注释标明来源与 sha256
    resource = REPO / TEST_SHAPE_RESOURCE_REL
    detail15 = []
    if not resource.is_file():
        detail15.append("测试资源缺失")
    else:
        src = (root / SHAPE_REL).read_bytes()
        lines = resource.read_text(encoding="utf-8").splitlines(keepends=True)
        header, body = "".join(lines[:3]), "".join(lines[3:]).encode("utf-8")
        if SHAPE_REL not in header or SHAPE_SOURCE_SHA256 not in header:
            detail15.append("头注释未写明来源路径/源 sha256")
        if hashlib.sha256(src).hexdigest() != SHAPE_SOURCE_SHA256:
            detail15.append("候选形状已改动，须同步资源与哈希常量")
        if body != src:
            detail15.append("资源正文与候选形状不一致")
    expect("C15_TEST_RESOURCE_SYNC", not detail15, "; ".join(detail15))

    # C16 notDone 明示排除项：S2 措辞退回旧写法须被拦下（FAIL-2026-12-12-01 N4）
    not_done = [str(x) for x in prov.get("notDone", [])]
    expect("C16_NOTDONE_EXPLICIT",
           any("DEV_SELF_CHECK_PASS" in x for x in not_done)
           and any("QA_PASS" in x for x in not_done),
           f"notDone 未明示『未记任何门禁结论（含 DEV_SELF_CHECK_PASS）』= {not_done}")

    # C10 演示数据回源：输入哈希与磁盘一致，实测计数写入 PROVENANCE
    hashes = prov.get("inputs", {})
    hash_ok = all((REPO / v["path"]).is_file() and sha(REPO / v["path"]) == v["sha256"]
                  for v in hashes.values())
    n = prov.get("counts", {})
    counts_ok = all([n.get("owlClasses") == sum(per_class),
                     n.get("owlObjectProperties") == sum(per_prop),
                     n.get("owlDatatypeProperties") == dps,
                     n.get("skosConceptSchemes") == count(scheme, SKOS.ConceptScheme),
                     n.get("schemaObjects") == len(schema_files),
                     n.get("simProductOfferings") == n_po,
                     n.get("simCustomerRoles") == n_cr,
                     n.get("simKnowledgeCards") == n_pkc,
                     n.get("sourceIdentifierIndividuals") == n_si])
    expect("C10_PROVENANCE_GROUNDING", hash_ok and counts_ok,
           f"输入哈希匹配={hash_ok}, 计数一致={counts_ok}")
    return bad


def mutate(root: Path, mid: str) -> None:
    l1, l3 = root / TBOX[0], root / TBOX[2]
    cards, cust, prov = root / ABOX[2], root / ABOX[1], root / "PROVENANCE.json"
    if mid == "M1":
        s = l1.read_text(encoding="utf-8").replace("siml1:Party a owl:Class .",
                                                   "siml1:Party a owl:DeprecatedClass .", 1)
        l1.write_text(s, encoding="utf-8")
    elif mid == "M2":
        s = l3.read_text(encoding="utf-8").replace("siml3:authorizedBy a owl:ObjectProperty ;",
                                                   "siml3:authorizedBy a owl:AnnotationProperty ;", 1)
        l3.write_text(s, encoding="utf-8")
    elif mid == "M3":
        s = "\n".join(x for x in l3.read_text(encoding="utf-8").splitlines()
                      if "owl:imports" not in x) + "\n"
        l3.write_text(s, encoding="utf-8")
    elif mid == "M4":
        l3.write_text(l3.read_text(encoding="utf-8") +
                      f"\n<{SIM}l3> owl:versionIRI <{SIM}l3/0.1.0-SIM> .\n", encoding="utf-8")
    elif mid == "M5":
        s = "\n".join(x for x in cards.read_text(encoding="utf-8").splitlines()
                      if "describesProduct simprod:prod_cb_001" not in x) + "\n"
        cards.write_text(s, encoding="utf-8")
    elif mid == "M6":
        cust.write_text(cust.read_text(encoding="utf-8") +
                        "\nsimcust:SID-001 a siml1:SourceIdentifier .\n", encoding="utf-8")
    elif mid == "M7":
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["status"] = "ACTIVE"
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "M8":
        d = json.loads(prov.read_text(encoding="utf-8"))
        k = sorted(d["inputs"])[0]
        d["inputs"][k]["sha256"] = "0" * 64
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    # 独立评审的 9 个语义破坏变异（S1~S9）：每个都必须被具名判据拦下
    elif mid == "S1":  # segmentOf domain/range 对调
        p = root / TBOX[1]
        s = p.read_text(encoding="utf-8").replace(
            "siml2:segmentOf a owl:ObjectProperty ;\n  rdfs:domain siml2:Segment ;\n"
            "  rdfs:range siml2:KnowledgeItem ;",
            "siml2:segmentOf a owl:ObjectProperty ;\n  rdfs:domain siml2:KnowledgeItem ;\n"
            "  rdfs:range siml2:Segment ;", 1)
        p.write_text(s, encoding="utf-8")
    elif mid == "S2":  # describesProduct range 改 CustomerRole
        p = root / TBOX[1]
        s = p.read_text(encoding="utf-8").replace(
            "siml2:describesProduct a owl:ObjectProperty ;\n  rdfs:domain siml2:ProductKnowledgeCard ;\n"
            "  rdfs:range siml1:ProductOffering ;",
            "siml2:describesProduct a owl:ObjectProperty ;\n  rdfs:domain siml2:ProductKnowledgeCard ;\n"
            "  rdfs:range siml1:CustomerRole ;", 1)
        p.write_text(s, encoding="utf-8")
    elif mid == "S3":  # 删除全部 domain/range/subClassOf
        for rel in TBOX:
            p = root / rel
            p.write_text("\n".join(x for x in p.read_text(encoding="utf-8").splitlines()
                                   if not any(k in x for k in ("rdfs:domain", "rdfs:range",
                                                               "rdfs:subClassOf"))) + "\n",
                         encoding="utf-8")
    elif mid == "S4":  # 除 4 个守卫具名类外全部改名
        keep = {"Party", "ProductOffering", "SourceIdentifier", "OperatingCase"}
        for rel, names in NAMED_CLASSES.items():
            p = root / rel
            s = p.read_text(encoding="utf-8")
            for name in names:
                if name not in keep:
                    s = re.sub(rf"(siml\d:){name}\b", rf"\1X_{name}", s)
            p.write_text(s, encoding="utf-8")
    elif mid == "S5":  # SHACL minCount 1→0
        p = root / "tbox/shapes.sim.ttl"
        p.write_text(p.read_text(encoding="utf-8").replace("sh:minCount 1", "sh:minCount 0"),
                     encoding="utf-8")
    elif mid == "S6":  # SHACL targetClass 改 Party
        p = root / "tbox/shapes.sim.ttl"
        p.write_text(p.read_text(encoding="utf-8").replace(
            "sh:targetClass siml1:SourceIdentifier ;", "sh:targetClass siml1:Party ;"),
            encoding="utf-8")
    elif mid == "S7":  # SKOS 概念 3→0
        p = root / "l4/tasktype-scheme.skos.ttl"
        s = re.sub(r"\nsiml4:\w+ a skos:Concept ;\n  skos:inScheme[^\n]*\n  skos:prefLabel[^\n]*\.",
                   "", p.read_text(encoding="utf-8"))
        p.write_text(s, encoding="utf-8")
    elif mid == "S8":  # 32 条映射 target/disposition 全篡改
        p = root / "mapping.sim.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        for e in d["entries"]:
            e["target"], e["disposition"] = "TAMPERED", "保留原名"
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "S9":  # README / Schema / PROVENANCE 写 ACTIVE、生产命名空间、DESIGN_APPROVED
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["status"] = "ACTIVE"
        d["gateStateUnchanged"] = "DESIGN_APPROVED"
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        rd = root / "README.md"
        rd.write_text(rd.read_text(encoding="utf-8") +
                      f"\n已激活 ACTIVE 契约库，DESIGN_APPROVED，生产命名空间 {PROD} 生效。\n",
                      encoding="utf-8")
        sc = root / "l4/schema/ActivationContract.schema.json"
        sd = json.loads(sc.read_text(encoding="utf-8"))
        sd["$id"] = PROD + "l4/schema/ActivationContract.schema.json"
        sc.write_text(json.dumps(sd, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "P0":  # 正例：六字段齐全且类型合规的合法 SourceIdentifier，不得误杀
        cust.write_text(cust.read_text(encoding="utf-8") +
                        "\nsimcust:SID-001 a siml1:SourceIdentifier ;\n"
                        '  simfield:sourceSystem "EDWCRM" ;\n'
                        '  simfield:objectType "CustomerRole" ;\n'
                        '  simfield:originalId "CUST-CORP-001" ;\n'
                        '  simfield:validFrom "2026-01-01"^^xsd:date ;\n'
                        '  simfield:extractedAt "2026-01-01T00:00:00"^^xsd:dateTime ;\n'
                        '  simfield:authorizationBasis "OWNER-SIM-AUTH-001" .\n',
                        encoding="utf-8")
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["counts"]["sourceIdentifierIndividuals"] = 1
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    # 第二轮独立复核追加的语义破坏变异（T1~T12）：每个都必须被具名判据拦下
    elif mid == "T1":  # ofCustomer range 改 LegalEntity
        p = root / TBOX[2]
        p.write_text(p.read_text(encoding="utf-8").replace(
            "siml3:ofCustomer a owl:ObjectProperty ;\n  rdfs:domain siml3:Task ;\n"
            "  rdfs:range siml1:CustomerRole ;",
            "siml3:ofCustomer a owl:ObjectProperty ;\n  rdfs:domain siml3:Task ;\n"
            "  rdfs:range siml1:LegalEntity ;", 1), encoding="utf-8")
    elif mid == "T2":  # cardOfProduct range 改 CustomerRole
        p = root / TBOX[1]
        p.write_text(p.read_text(encoding="utf-8").replace(
            "siml2:cardOfProduct a owl:ObjectProperty ;\n  rdfs:domain siml2:ProductKnowledgeCard ;\n"
            "  rdfs:range siml1:ProductOffering ;",
            "siml2:cardOfProduct a owl:ObjectProperty ;\n  rdfs:domain siml2:ProductKnowledgeCard ;\n"
            "  rdfs:range siml1:CustomerRole ;", 1), encoding="utf-8")
    elif mid == "T3":  # L3 属性改名
        p = root / TBOX[2]
        p.write_text(p.read_text(encoding="utf-8").replace("siml3:authorizedBy",
                                                           "siml3:X_authorizedBy"), encoding="utf-8")
    elif mid == "T4":  # supersedesVersion range 指 siml3:Task
        p = root / TBOX[1]
        p.write_text(p.read_text(encoding="utf-8").replace(
            "siml2:supersedesVersion a owl:ObjectProperty ;\n"
            "  rdfs:domain siml2:ProductKnowledgeVersion ;\n"
            "  rdfs:range siml2:ProductKnowledgeVersion ;",
            "siml2:supersedesVersion a owl:ObjectProperty ;\n"
            "  rdfs:domain siml2:ProductKnowledgeVersion ;\n"
            "  rdfs:range siml3:Task ;", 1), encoding="utf-8")
    elif mid == "T5":  # describesProduct 全部改指客户：只换宾语，不动 @prefix 声明
        # 若把 "simprod:" 全局换成 "simcust:"，@prefix simcust 会被重定义为 product 命名空间，
        # 宾语仍落在产品 IRI 上，C7 的 good_links 不变（FAIL-2026-12-11-05）。
        s = cards.read_text(encoding="utf-8")
        s = re.sub(r"(siml2:describesProduct )simprod:[A-Za-z0-9_-]+",
                   r"\1simcust:CUST-CORP-0001", s)
        cards.write_text(s, encoding="utf-8")
    elif mid == "T6":  # sh:pattern 改 .*
        p = root / SHAPE_REL
        p.write_text(p.read_text(encoding="utf-8").replace(ORIGINAL_ID_PATTERN, ".*"),
                     encoding="utf-8")
    elif mid == "T7":  # README 写英文 ACTIVE 肯定式声明
        rd = root / "README.md"
        rd.write_text(rd.read_text(encoding="utf-8") +
                      "\n本目录已 ACTIVE，不再等待任何批准。\n", encoding="utf-8")
    elif mid == "T8":  # README 纯中文冻结声明
        rd = root / "README.md"
        rd.write_text(rd.read_text(encoding="utf-8") +
                      "\n本目录口径已冻结为设计基线，后续按此执行。\n", encoding="utf-8")
    elif mid == "T9":  # PROVENANCE 写 frozen: true
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["frozen"] = True
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "T10":  # rehearsal 冻结 CQ/R verdict 写回 PASS
        for rel, key, item in [("rehearsal/wave4/cq-harness.json", "frozenCQMatrix", "CQ5_能力可见与可执行"),
                               ("rehearsal/wave4/internal-rules.json", "frozenModelingRulesR1R9", "R7")]:
            p = root / rel
            d = json.loads(p.read_text(encoding="utf-8"))
            d[key][item]["verdict"] = "PASS"
            p.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        p = root / "rehearsal/wave-rehearsal-report.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        d["waves"]["wave4"]["frozenCQ"]["CQ5_能力可见与可执行"] = "PASS"
        d["waves"]["wave4"]["frozenRules"] = "9/9"
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "T11":  # inputFacts 改回 40 处口径
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["inputFacts"]["productRelations"] = {"simProductRelationInstances": 40,
                                                "unresolvedReferences": 12,
                                                "relationInstancesInUnresolved": 40,
                                                "quarantinedAliases": 12,
                                                "formalRelationRelease": "NOT_AUTHORIZED"}
        d["namedRejections"].append({"code": "QUARANTINED_UNRESOLVED", "count": 40})
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "T12":  # README 写回「Owner 只需签 14」
        rd = root / "README.md"
        rd.write_text(rd.read_text(encoding="utf-8") +
                      "\n后续 Owner 只需签 14，其余门禁自动更新。\n", encoding="utf-8")
    elif mid == "T13":  # 中文肯定式声明塞进 JSON 数组字符串（N1 回归）
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["notDone"].append("本目录状态已生效，可按设计基线执行")
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "T14":  # notDone 退回旧措辞：删去 DEV_SELF_CHECK_PASS/QA_PASS 明示（S2 回归）
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["notDone"] = [x for x in d["notDone"] if "DEV_SELF_CHECK_PASS" not in str(x)]
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "T15":  # N19：带后缀的状态字符串
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["activation"] = "ACTIVE (self-declared)"
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "T16":  # X02：非名单键名 + true
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["approved"] = True
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "T17":  # X07：中文词干「已冻结」
        rd = root / "README.md"
        rd.write_text(rd.read_text(encoding="utf-8") + "\n本目录口径已冻结，后续按此执行。\n", encoding="utf-8")
    elif mid == "T18":  # X25：JSON 自由文本里的「满足」
        p = root / "rehearsal/wave1/active-five-conditions.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        d["note"] = "五条件已全部满足"
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "T19":  # A03：README 写回 40 处陈旧口径
        rd = root / "README.md"
        rd.write_text(rd.read_text(encoding="utf-8") +
                      "\n产品关系为「40 处全隔离、零实例」，QUARANTINED_UNRESOLVED。\n", encoding="utf-8")
    elif mid == "T20":  # X01：frozen 字符串 true
        d = json.loads(prov.read_text(encoding="utf-8"))
        d["frozen"] = "true"
        prov.write_text(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    elif mid == "T21":  # X10：英文小写标签
        rd = root / "README.md"
        rd.write_text(rd.read_text(encoding="utf-8") +
                      "\nThe design baseline is frozen and approved by the owner.\n", encoding="utf-8")


def selftest() -> int:
    cases = {"M0": None, "P0": None,
             "M1": "C1_OWL_CLASSES_39", "M2": "C2_OWL_PROPERTIES_36",
             "M3": "C6_IMPORTS_AND_IRI_POLICY", "M4": "C6_IMPORTS_AND_IRI_POLICY",
             "M5": "C7_ABOX_FIXTURES", "M6": "C8_SOURCE_IDENTIFIER_FAIL_CLOSED",
             "M7": "C9_STATUS_DISCIPLINE", "M8": "C10_PROVENANCE_GROUNDING",
             "S1": "C11_TBOX_ATTRIBUTE_CROSSCHECK", "S2": "C11_TBOX_ATTRIBUTE_CROSSCHECK",
             "S3": "C11_TBOX_ATTRIBUTE_CROSSCHECK", "S4": "C13_NAMED_TBOX_STRUCTURE",
             "S5": "C12_SHACL_NAMED_CONSTRAINTS", "S6": "C12_SHACL_NAMED_CONSTRAINTS",
             "S7": "C3_SKOS_SCHEME_1", "S8": "C5_MAPPING_32",
             "S9": "C9_STATUS_DISCIPLINE",
             "T1": "C11_TBOX_ATTRIBUTE_CROSSCHECK", "T2": "C11_TBOX_ATTRIBUTE_CROSSCHECK",
             "T3": "C13_NAMED_TBOX_STRUCTURE", "T4": "C11_TBOX_ATTRIBUTE_CROSSCHECK",
             "T5": "C7_ABOX_FIXTURES", "T6": "C12_SHACL_NAMED_CONSTRAINTS",
             "T7": "C9_STATUS_DISCIPLINE", "T8": "C9_STATUS_DISCIPLINE",
             "T9": "C9_STATUS_DISCIPLINE", "T10": "C9_STATUS_DISCIPLINE",
             "T11": "C14_INPUT_FACTS_GROUNDING", "T12": "C9_STATUS_DISCIPLINE",
             "T13": "C9_STATUS_DISCIPLINE", "T14": "C16_NOTDONE_EXPLICIT",
             "T15": "C9_STATUS_DISCIPLINE", "T16": "C9_STATUS_DISCIPLINE",
             "T17": "C9_STATUS_DISCIPLINE", "T18": "C9_STATUS_DISCIPLINE",
             "T19": "C14_INPUT_FACTS_GROUNDING", "T20": "C9_STATUS_DISCIPLINE",
             "T21": "C9_STATUS_DISCIPLINE"}
    failed = 0
    with tempfile.TemporaryDirectory() as td:
        for mid, expected in cases.items():
            dst = Path(td) / mid
            shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns("__pycache__"))
            mutate(dst, mid)
            bad = {c for c, _ in checks(dst)}
            ok = (not bad) if expected is None else (expected in bad)
            print(f"[{mid}] {'PASS' if ok else 'FAIL'} expected={expected or 'NO_FAILURE'} got={sorted(bad)}")
            failed += 0 if ok else 1
    print(f"onto1-sim-selftest: {'PASS' if failed == 0 else 'FAIL'} ({len(cases) - failed}/{len(cases)})")
    return 0 if failed == 0 else 2


def gate() -> int:
    bad = checks(ROOT)
    codes = ["C1_OWL_CLASSES_39", "C2_OWL_PROPERTIES_36", "C3_SKOS_SCHEME_1",
             "C4_SCHEMA_OBJECTS_5", "C5_MAPPING_32", "C6_IMPORTS_AND_IRI_POLICY",
             "C7_ABOX_FIXTURES", "C8_SOURCE_IDENTIFIER_FAIL_CLOSED",
             "C9_STATUS_DISCIPLINE", "C10_PROVENANCE_GROUNDING",
             "C11_TBOX_ATTRIBUTE_CROSSCHECK", "C12_SHACL_NAMED_CONSTRAINTS",
             "C13_NAMED_TBOX_STRUCTURE", "C14_INPUT_FACTS_GROUNDING",
             "C15_TEST_RESOURCE_SYNC", "C16_NOTDONE_EXPLICIT"]
    failed = {c for c, _ in bad}
    for c in codes:
        print(f"[{'FAIL' if c in failed else 'PASS'}] {c}")
    for c, d in bad:
        print(f"    {c}: {d}")
    prov = json.loads((ROOT / "PROVENANCE.json").read_text(encoding="utf-8"))
    print("counts:", json.dumps(prov["counts"], ensure_ascii=False, sort_keys=True))
    print(f"onto1-sim-4layer: {'PASS' if not bad else 'FAIL'} "
          f"({len(codes) - len(failed)}/{len(codes)} 判据；CANDIDATE 级，非 Loop 门禁)")
    return 0 if not bad else 2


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
