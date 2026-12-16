package com.gien.gits.adapter.jena;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.gien.gits.semantic.SemanticPackage;
import java.io.ByteArrayInputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.HexFormat;
import java.util.Set;
import java.util.stream.Collectors;
import org.apache.jena.graph.Graph;
import org.apache.jena.graph.Node;
import org.apache.jena.graph.NodeFactory;
import org.apache.jena.graph.Triple;
import org.apache.jena.rdf.model.Model;
import org.apache.jena.rdf.model.ModelFactory;
import org.apache.jena.riot.Lang;
import org.apache.jena.riot.RDFDataMgr;
import org.apache.jena.shacl.ShaclValidator;
import org.apache.jena.shacl.Shapes;
import org.apache.jena.shacl.ValidationReport;
import org.apache.jena.util.iterator.ExtendedIterator;
import org.apache.jena.vocabulary.RDF;
import org.junit.jupiter.api.Test;

/**
 * 用项目真实引擎 Jena 6.2.0 的 ShaclValidator 执行 CTR-ONTO1-SHACL-001 权威形状。
 *
 * 形状直接解析自权威源 specs/ontology/shapes/l1-abox-authority.shacl.ttl（含 sha256 守卫），
 * 数据图为模块测试资源，头注释记录来源 JSON 夹具与源 sha256。本测试建立的是开发侧证据载体：
 * 目标节点数、conforms 与具名拒绝码，不代替独立 QA 判定，不改 specs/ / generated/，不登记 Gate 结论。
 */
class Onto1L1AboxShapeValidationTest {

    private static final String SHAPE_REL =
            "specs/ontology/shapes/l1-abox-authority.shacl.ttl";
    private static final String SHAPE_SHA256 =
            "071c066b215e990e328a01a3cbb74c24e9daedc34db3730c2a0a65bb9046dbab";
    private static final String RES_REL =
            "adapters/semantic-jena/src/test/resources/onto1-l1-abox";
    private static final String POS_TTL = "l1-abox-positive.ttl";
    private static final String NEG_TTL = "l1-abox-negative.ttl";
    private static final String GITS = "https://gientech.com/gits/kno/";
    private static final Node TARGET_CLASS =
            NodeFactory.createURI(GITS + "L1AboxAuthorityDefinition");
    private static final byte[] ONTOLOGY = turtle(
            "@prefix owl: <http://www.w3.org/2002/07/owl#> .",
            "<" + GITS + "l1-abox-authority> a owl:Ontology .");

    private static byte[] turtle(String... lines) {
        return String.join("\n", lines).getBytes(StandardCharsets.UTF_8);
    }

    private static Path root() {
        Path here = Path.of("").toAbsolutePath();
        for (Path p = here; p != null; p = p.getParent()) {
            if (Files.isRegularFile(p.resolve(SHAPE_REL))) {
                return p;
            }
        }
        throw new IllegalStateException("authoritative shape source not found: " + SHAPE_REL);
    }

    private static String shapeText() {
        return new String(shapeBytes(), StandardCharsets.UTF_8);
    }

    private static byte[] shapeBytes() {
        try {
            return Files.readAllBytes(root().resolve(SHAPE_REL));
        } catch (java.io.IOException error) {
            throw new IllegalStateException("cannot read authoritative shape", error);
        }
    }

    private static byte[] resource(String name) {
        try {
            return Files.readAllBytes(root().resolve(RES_REL).resolve(name));
        } catch (java.io.IOException error) {
            throw new IllegalStateException("cannot read fixture data graph: " + name, error);
        }
    }

    private static String sha256(byte[] bytes) {
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(bytes));
        } catch (NoSuchAlgorithmException error) {
            throw new IllegalStateException(error);
        }
    }

    private static Graph graph(byte[] ttl) {
        Model model = ModelFactory.createDefaultModel();
        RDFDataMgr.read(model, new ByteArrayInputStream(ttl), Lang.TURTLE);
        return model.getGraph();
    }

    private static Graph shapesGraph() {
        return graph(shapeBytes());
    }

    private static Shapes shapes() {
        return Shapes.parse(shapesGraph());
    }

    /** 形状图声明的 sh:targetClass 集合；Jena 6.2.0 的 Shapes 不直接暴露它。 */
    private static Set<Node> targetClasses() {
        Node predicate = NodeFactory.createURI("http://www.w3.org/ns/shacl#targetClass");
        Set<Node> classes = new java.util.HashSet<>();
        ExtendedIterator<Triple> it = shapesGraph().find(Node.ANY, predicate, Node.ANY);
        try {
            while (it.hasNext()) {
                classes.add(it.next().getObject());
            }
        } finally {
            it.close();
        }
        return classes;
    }

    /** sh:targetClass 命中数据图的节点数；为 0 说明校验空转，不得据此称 conforms（R4）。 */
    private static int targetNodeCount(Graph data) {
        Set<Node> classes = targetClasses();
        int count = 0;
        ExtendedIterator<Triple> it = data.find(Node.ANY, RDF.type.asNode(), Node.ANY);
        try {
            while (it.hasNext()) {
                if (classes.contains(it.next().getObject())) {
                    count++;
                }
            }
        } finally {
            it.close();
        }
        return count;
    }

    private static ValidationReport validate(byte[] dataTtl) {
        return ShaclValidator.get().validate(shapesGraph(), graph(dataTtl));
    }

    private static Set<String> messages(ValidationReport report) {
        return report.getEntries().stream().map(e -> e.message()).collect(Collectors.toSet());
    }

    /** 报告模型的全部 sh:message：含 sh:detail 层；Jena 把 sh:node 嵌套违规汇总成父级节点违规。 */
    private static Set<String> reportMessages(ValidationReport report) {
        Model model = report.getModel();
        return model.listObjectsOfProperty(model.createProperty(
                "http://www.w3.org/ns/shacl#", "resultMessage"))
                .toSet().stream().map(Object::toString).collect(Collectors.toSet());
    }

    private static void assertNamedRejection(byte[] dataTtl, String expectedCode) {
        Graph data = graph(dataTtl);
        assertTrue(targetNodeCount(data) > 0, "target node count must be > 0 (no vacuous validation)");
        ValidationReport report = ShaclValidator.get().validate(shapesGraph(), data);
        assertFalse(report.conforms(), "expected non-conforming for mutation " + expectedCode);
        assertTrue(reportMessages(report).contains(expectedCode),
                () -> "expected named code " + expectedCode + ", got " + reportMessages(report)
                        + " (top-level " + messages(report) + ")");
        assertTrue(report.getEntries().stream().anyMatch(e -> e.focusNode() != null),
                "report must name a focus node");
    }

    private static byte[] mutate(String fragment, String replacement) {
        String original = new String(resource(POS_TTL), StandardCharsets.UTF_8);
        assertTrue(original.contains(fragment), "mutation anchor must exist: " + fragment);
        return original.replace(fragment, replacement).getBytes(StandardCharsets.UTF_8);
    }

    @Test
    void authorityShapeIsTraceableAndDeclaresPublicationIntakeTarget() {
        assertEquals(SHAPE_SHA256, sha256(shapeBytes()), "权威形状源已漂移");
        assertEquals(2, shapes().numRootShapes(), "publication-intake 与 W12 EvidenceRef 目标根形状");
        assertTrue(targetClasses().contains(TARGET_CLASS));
        Model shapeModel = ModelFactory.createDefaultModel();
        RDFDataMgr.read(shapeModel, new ByteArrayInputStream(shapeBytes()), Lang.TURTLE);
        assertEquals(4, shapeModel.listSubjectsWithProperty(RDF.type,
                shapeModel.createResource("http://www.w3.org/ns/shacl#NodeShape")).toSet().size(),
                "4 个 NodeShape 均在权威形状源中");
        assertTrue(shapeModel.contains(null, shapeModel.createProperty(
                "http://www.w3.org/ns/shacl#", "closed")));
        assertTrue(shapeModel.contains(null, shapeModel.createProperty(
                "http://www.w3.org/ns/shacl#", "disjoint")));
    }

    @Test
    void positiveFixtureConformsWithNonEmptyTargets() {
        byte[] data = resource(POS_TTL);
        Graph dataGraph = graph(data);
        int targets = targetNodeCount(dataGraph);
        assertTrue(targets > 0, "target node count must be > 0 (R4 空转不得给绿)");
        assertEquals(2, targets, "1 个权威定义实例 + 1 个 W12 EvidenceRef 目标节点");
        ValidationReport report = ShaclValidator.get().validate(shapesGraph(), dataGraph);
        assertTrue(report.conforms(), () -> report.getModel().toString());
        assertTrue(report.getEntries().isEmpty());

        JenaSemanticRepositoryAdapter adapter = new JenaSemanticRepositoryAdapter();
        adapter.load(new SemanticPackage("onto1-l1-abox-shapes", "0.1.0-CANDIDATE",
                ONTOLOGY, shapeBytes()));
        assertTrue(adapter.validate(data).conforms(), "production adapter path must agree");
    }

    @Test
    void negativeFixtureGetsNamedRejections() {
        byte[] data = resource(NEG_TTL);
        Graph dataGraph = graph(data);
        assertTrue(targetNodeCount(dataGraph) > 0, "target node count must be > 0");
        ValidationReport report = ShaclValidator.get().validate(shapesGraph(), dataGraph);
        assertFalse(report.conforms());
        Set<String> actual = reportMessages(report);
        for (String code : new String[]{"ONTOLOGY_AUTHORITY_ENTITY_CONFLATION",
                "MISSING_SOURCE_IDENTIFIER", "ONTOLOGY_EVIDENCE_REF_INCOMPLETE"}) {
            assertTrue(actual.contains(code), () -> "missing named code " + code + ", got " + actual);
        }
        assertTrue(messages(report).contains("ONTOLOGY_EVIDENCE_REF_INCOMPLETE"),
                "sh:node 节点级具名码在顶层");
        assertTrue(shapeText().contains("ONTOLOGY_AUTHORITY_LEVEL_INVALID"),
                "形状源声明了嵌套 authorityLevel 具名码");
        assertTrue(actual.contains("ONTOLOGY_AUTHORITY_LEVEL_INVALID"),
                "W12 合同先行修复后，嵌套 sh:in 具名码进入报告（sh:targetClass 使其独立可验证）");
        assertTrue(report.getEntries().stream().anyMatch(e -> e.focusNode() != null));

        JenaSemanticRepositoryAdapter adapter = new JenaSemanticRepositoryAdapter();
        adapter.load(new SemanticPackage("onto1-l1-abox-shapes", "0.1.0-CANDIDATE",
                ONTOLOGY, shapeBytes()));
        assertFalse(adapter.validate(data).conforms(), "production adapter path must agree");
    }

    @Test
    void mutationsOfPositiveFixtureAreRejectedByNamedCodes() {
        assertNamedRejection(
                mutate("gits:authorityEntity \"Leibniz-KERT L1 A-Box Authority\"",
                        "gits:authorityEntity \"Leibniz-KERT\""),
                "ONTOLOGY_AUTHORITY_ENTITY_CONFLATION");
        assertNamedRejection(
                mutate("    gits:authorizationBasis \"OWNER_OVERRIDE_20261216 + OWNER_CONTINUE_20261216 (Owner 邵钟飞点名决议)\" ;\n", ""),
                "MISSING_SOURCE_IDENTIFIER");
        assertNamedRejection(
                mutate("gits:authorityLevel \"INTERNAL\"", "gits:authorityLevel \"PUBLIC_PLUS\""),
                "ONTOLOGY_AUTHORITY_LEVEL_INVALID");
        assertNamedRejection(
                mutate("gits:status \"CANDIDATE\"", "gits:status \"ACTIVE\""),
                "ONTOLOGY_STATUS_VOCABULARY_VIOLATION");
        assertNamedRejection(
                mutate("gits:hostingRepo \"Leibniz-KERT\"", "gits:hostingRepo \"gits-cbanking\""),
                "ONTOLOGY_HOSTING_REPO_OUT_OF_OPTION_B");
        assertNamedRejection(
                mutate("    gits:evidenceId \"EVID-ONTO1-T8-001\" ;\n", ""),
                "ONTOLOGY_EVIDENCE_REF_INCOMPLETE");
    }

    @Test
    void vacuousDataGraphCannotClaimConformance() {
        Graph empty = graph(turtle("@prefix gits: <" + GITS + "> ."));
        assertEquals(0, targetNodeCount(empty), "空数据图目标数必须为 0");
        assertTrue(validate(turtle("@prefix gits: <" + GITS + "> .")).conforms(),
                "空图 conforms 只证明无违规，不证明形状有判别力（R4）");
        assertTrue(targetNodeCount(graph(resource(POS_TTL))) > 0,
                "非空洞判定必须同时给出目标数 > 0");
    }
}
