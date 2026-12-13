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
 * 用项目真实引擎 Jena 6.2.0 的 ShaclValidator 验证 ONTO1 SIM 候选形状。
 *
 * 测试形状为**本模块测试资源**（src/test/resources/onto1-sim/shapes.sim.ttl），
 * 不依赖未入库的候选目录；资源头注释记录来源路径与源 sha256，正文逐字复制自源形状。
 * 本测试不改 specs/、generated/、LOOP.yaml，也不登记任何 Gate 结论。
 */
class Onto1SimShapeValidationTest {

    private static final String SHAPE_REL =
            "src/test/resources/onto1-sim/shapes.sim.ttl";
    private static final String SOURCE_REL =
            "docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1/tbox/shapes.sim.ttl";
    /** 候选形状的 sha256；测试资源头注释必须写明该值，保证可追溯。 */
    private static final String SOURCE_SHA256 =
            "cd0a584af86c721b80e7f13f5794e1f301d9e3c75a1c5bc012affb60d44ddb3f";
    /** 测试资源文件（含 3 行来源注释）的 sha256；防止资源被静默改动。 */
    private static final String RESOURCE_SHA256 =
            "d637f36a83ebac24baef3061db51b2dd228d7abd70841f038387031e3de14876";
    private static final String SIM = "https://onto1.sim.invalid/";
    private static final Node TARGET_CLASS = NodeFactory.createURI(SIM + "l1#SourceIdentifier");
    private static final byte[] ONTOLOGY = turtle(
            "@prefix owl: <http://www.w3.org/2002/07/owl#> .",
            "@prefix siml1: <" + SIM + "l1#> .",
            "<" + SIM + "l1> a owl:Ontology .");
    private static final String LEGAL = String.join("\n",
            "@prefix siml1: <" + SIM + "l1#> .",
            "@prefix simcust: <" + SIM + "abox/customer/> .",
            "@prefix simfield: <" + SIM + "fields/> .",
            "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
            "simcust:SID-001 a siml1:SourceIdentifier ;",
            "  simfield:sourceSystem \"EDWCRM\" ;",
            "  simfield:objectType \"CustomerRole\" ;",
            "  simfield:originalId \"CUST-CORP-001\" ;",
            "  simfield:validFrom \"2026-01-01\"^^xsd:date ;",
            "  simfield:extractedAt \"2026-01-01T00:00:00\"^^xsd:dateTime ;",
            "  simfield:authorizationBasis \"OWNER-SIM-AUTH-001\" .");

    private static byte[] turtle(String... lines) {
        return String.join("\n", lines).getBytes(StandardCharsets.UTF_8);
    }

    private static Path shapePath() {
        Path here = Path.of("").toAbsolutePath();
        for (Path p = here; p != null; p = p.getParent()) {
            Path resource = p.resolve(SHAPE_REL);
            if (Files.isRegularFile(resource)) {
                return resource;
            }
            Path moduleResource = p.resolve("adapters/semantic-jena").resolve(SHAPE_REL);
            if (Files.isRegularFile(moduleResource)) {
                return moduleResource;
            }
        }
        throw new IllegalStateException("ONTO1 SIM test resource not found: " + SHAPE_REL);
    }

    private static byte[] shapeBytes() {
        try {
            return Files.readAllBytes(shapePath());
        } catch (java.io.IOException error) {
            throw new IllegalStateException("cannot read test resource shape", error);
        }
    }

    private static String sha256(byte[] bytes) {
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(bytes));
        } catch (NoSuchAlgorithmException error) {
            throw new IllegalStateException(error);
        }
    }

    private static Model model(byte[] ttl) {
        Model m = ModelFactory.createDefaultModel();
        RDFDataMgr.read(m, new ByteArrayInputStream(ttl), Lang.TURTLE);
        return m;
    }

    private static Graph graph(byte[] ttl) {
        return model(ttl).getGraph();
    }

    private static Shapes shapes() {
        return Shapes.parse(graph(shapeBytes()));
    }

    /** 形状图中声明的 sh:targetClass 集合（Jena 6.2.0 的 Shapes.getTargets() 不直接暴露它）。 */
    private static Set<Node> targetClasses() {
        Node predicate = NodeFactory.createURI("http://www.w3.org/ns/shacl#targetClass");
        Set<Node> classes = new java.util.HashSet<>();
        ExtendedIterator<Triple> it = graph(shapeBytes()).find(Node.ANY, predicate, Node.ANY);
        try {
            while (it.hasNext()) {
                classes.add(it.next().getObject());
            }
        } finally {
            it.close();
        }
        return classes;
    }

    /** sh:targetClass 命中数据图中的节点数；为 0 说明校验空转，不得据此称 conforms。 */
    private static int targetNodeCount(Graph data) {
        Set<Node> classes = targetClasses();
        int n = 0;
        ExtendedIterator<Triple> it = data.find(Node.ANY, RDF.type.asNode(), Node.ANY);
        try {
            while (it.hasNext()) {
                if (classes.contains(it.next().getObject())) {
                    n++;
                }
            }
        } finally {
            it.close();
        }
        return n;
    }

    private static ValidationReport validate(String dataTtl) {
        return ShaclValidator.get().validate(graph(shapeBytes()), graph(turtle(dataTtl)));
    }

    private static Set<String> messages(ValidationReport report) {
        return report.getEntries().stream().map(e -> e.message()).collect(Collectors.toSet());
    }

    private static void assertNamedRejection(String dataTtl, String expectedCode) {
        Graph data = graph(turtle(dataTtl));
        assertTrue(targetNodeCount(data) > 0, "target node count must be > 0 (no vacuous validation)");
        ValidationReport report = ShaclValidator.get().validate(graph(shapeBytes()), data);
        assertFalse(report.conforms(), "expected non-conforming: " + dataTtl);
        assertTrue(messages(report).contains(expectedCode),
                () -> "expected named code " + expectedCode + ", got " + messages(report));
        assertTrue(report.getEntries().stream().anyMatch(e -> e.focusNode() != null),
                "report must name a focus node");
    }

    @Test
    void testResourceShapeIsTraceableAndDeclaresSourceIdentifierTarget() {
        byte[] bytes = shapeBytes();
        assertEquals(RESOURCE_SHA256, sha256(bytes),
                "测试资源已改动：请同步资源头注释、本常量与守卫 C14");
        String header = new String(bytes, StandardCharsets.UTF_8).lines()
                .limit(3).collect(Collectors.joining("\n"));
        assertTrue(header.contains(SOURCE_REL), "资源头注释必须写明来源路径");
        assertTrue(header.contains(SOURCE_SHA256), "资源头注释必须写明来源 sha256");
        Shapes parsed = shapes();
        assertEquals(1, parsed.numRootShapes());
        assertTrue(targetClasses().contains(TARGET_CLASS));
        Model m = model(bytes);
        assertEquals(6, m.listObjectsOfProperty(
                m.createProperty("http://www.w3.org/ns/shacl#", "property")).toSet().size());
    }

    @Test
    void legalSixFieldSourceIdentifierConformsWithNonEmptyTargets() {
        Graph data = graph(turtle(LEGAL));
        assertTrue(targetNodeCount(data) > 0, "target node count must be > 0");
        ValidationReport report = ShaclValidator.get().validate(graph(shapeBytes()), data);
        assertTrue(report.conforms(), () -> report.getModel().toString());
        assertTrue(report.getEntries().isEmpty());

        JenaSemanticRepositoryAdapter adapter = new JenaSemanticRepositoryAdapter();
        adapter.load(new SemanticPackage("onto1-sim-shapes", "0.1.0-SIM", ONTOLOGY, shapeBytes()));
        assertTrue(adapter.validate(turtle(LEGAL)).conforms(), "production adapter path must agree");
    }

    @Test
    void missingAuthorizationBasisGetsNamedRejection() {
        assertNamedRejection(
                LEGAL.replace(" ;\n  simfield:authorizationBasis \"OWNER-SIM-AUTH-001\" .", " ."),
                "MISSING_AUTHORIZATION_BASIS");
    }

    @Test
    void missingValidityWindowGetsNamedRejection() {
        assertNamedRejection(
                LEGAL.replace("  simfield:validFrom \"2026-01-01\"^^xsd:date ;\n", ""),
                "MISSING_VALIDITY_WINDOW");
    }

    @Test
    void emptyOriginalIdGetsNamedRejection() {
        assertNamedRejection(LEGAL.replace("\"CUST-CORP-001\"", "\"\""), "MISSING_ORIGINAL_ID");
    }

    @Test
    void numericOriginalIdIsRejectedByPattern() {
        assertNamedRejection(LEGAL.replace("\"CUST-CORP-001\"", "\"42\""), "MISSING_ORIGINAL_ID");
    }

    @Test
    void nonDateValidFromIsRejectedByDatatype() {
        assertNamedRejection(LEGAL.replace("\"2026-01-01\"^^xsd:date", "42"),
                "MISSING_VALIDITY_WINDOW");
    }

    @Test
    void nonDateTimeExtractedAtIsRejectedByDatatype() {
        assertNamedRejection(LEGAL.replace("\"2026-01-01T00:00:00\"^^xsd:dateTime", "\"yesterday\""),
                "MISSING_EXTRACTED_AT");
    }
}
