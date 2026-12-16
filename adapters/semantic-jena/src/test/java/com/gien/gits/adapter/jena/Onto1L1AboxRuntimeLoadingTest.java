package com.gien.gits.adapter.jena;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.gien.gits.semantic.OntologyPort;
import com.gien.gits.semantic.SemanticPackage;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

/**
 * 用既有 Port/Adapter 验证候选 L1 A-Box 数据图的「可加载、可计数、可验证」。
 *
 * <p>复用 {@link JenaOntologyAdapter}（{@code OntologyPort.load()} 按内容哈希派生版本并统计
 * 非 schema 个体）与 {@link JenaSemanticRepositoryAdapter}（{@code load}/{@code validate}），
 * 数据图为 W11/W12 已落地的候选资源，形状为 W12 合同先行修复后的权威源。
 * 本测试不改生产装配、不连接真实语义端点、不新增接口或合同字段，只建立开发侧证据载体。</p>
 *
 * <p><b>口径区分</b>：证明的是受控候选数据图可由运行时 adapter 加载且个体数 >0；
 * {@code apps/api} 的 {@code SemanticQueryPort} 仍为 shadow 阶段守卫，生产运行时 A-Box 个体仍为 0。</p>
 */
class Onto1L1AboxRuntimeLoadingTest {

    private static final String RES_REL =
            "adapters/semantic-jena/src/test/resources/onto1-l1-abox";
    private static final String SHAPE_REL =
            "specs/ontology/shapes/l1-abox-authority.shacl.ttl";
    private static final String POS = "l1-abox-positive.ttl";
    private static final String NEG = "l1-abox-negative.ttl";

    private static Path root() {
        Path here = Path.of("").toAbsolutePath();
        for (Path p = here; p != null; p = p.getParent()) {
            if (Files.isRegularFile(p.resolve(SHAPE_REL))) {
                return p;
            }
        }
        throw new IllegalStateException("authoritative shape source not found: " + SHAPE_REL);
    }

    private static byte[] read(String relative) {
        try {
            return Files.readAllBytes(root().resolve(relative));
        } catch (java.io.IOException error) {
            throw new IllegalStateException("cannot read " + relative, error);
        }
    }

    private static byte[] resource(String name) {
        return read(RES_REL + "/" + name);
    }

    private static byte[] shape() {
        return read(SHAPE_REL);
    }

    @Test
    void candidateDataGraphLoadsWithNonZeroIndividualCount() throws Exception {
        Path data = root().resolve(RES_REL).resolve(POS);
        OntologyPort.OntologyLoadResult result =
                new JenaOntologyAdapter(data, "CTR-ONTO1-ABOX-001").load();

        assertNull(result.failureCode(), "候选数据图应成功加载");
        assertNotNull(result.snapshot());
        int individuals = result.snapshot().individualCount();
        assertTrue(individuals > 0, "候选 L1 A-Box 数据图个体数必须 >0（非空转）");
        assertTrue(result.snapshot().evidence().contains("individuals=" + individuals),
                "evidence() 必须给出可复核的个体计数");
        assertTrue(result.snapshot().ontologyVersion().startsWith("CTR-ONTO1-ABOX-001@sha256:"),
                "版本由内容哈希派生");
        System.out.println("ABOX_INDIVIDUAL_COUNT=" + individuals);
    }

    @Test
    void contentMutationChangesOntologyVersion(@TempDir Path tempDir) throws Exception {
        byte[] original = resource(POS);
        Path a = tempDir.resolve("a.ttl");
        Path b = tempDir.resolve("b.ttl");
        Files.write(a, original);
        Files.write(b, (new String(original, StandardCharsets.UTF_8)
                + "\n# content mutation for V2-style version derivation\n")
                .getBytes(StandardCharsets.UTF_8));

        String versionA = new JenaOntologyAdapter(a, "CTR-ONTO1-ABOX-001").load()
                .snapshot().ontologyVersion();
        String versionB = new JenaOntologyAdapter(b, "CTR-ONTO1-ABOX-001").load()
                .snapshot().ontologyVersion();
        assertFalse(versionA.equals(versionB), "内容变 ⇒ 版本必变（V2 判据的机械保障）");
        assertEquals(versionA, new JenaOntologyAdapter(a, "CTR-ONTO1-ABOX-001").load()
                .snapshot().ontologyVersion(), "同内容可重放");
    }

    @Test
    void missingAndMalformedInputsAreFailClosed(@TempDir Path tempDir) throws Exception {
        OntologyPort.OntologyLoadResult missing =
                new JenaOntologyAdapter(tempDir.resolve("absent.ttl"), "CTR-ONTO1-ABOX-001").load();
        assertEquals(OntologyPort.OntologyLoadResult.CODE_MISSING, missing.failureCode());
        assertNull(missing.snapshot());

        Path empty = tempDir.resolve("empty.ttl");
        Files.write(empty, new byte[0]);
        OntologyPort.OntologyLoadResult malformedEmpty =
                new JenaOntologyAdapter(empty, "CTR-ONTO1-ABOX-001").load();
        assertEquals(OntologyPort.OntologyLoadResult.CODE_MALFORMED, malformedEmpty.failureCode());

        Path broken = tempDir.resolve("broken.ttl");
        Files.writeString(broken, "@prefix gits: <https://gientech.com/gits/kno/> .\n"
                + "gits:x gits:p \"unterminated .\n", StandardCharsets.UTF_8);
        OntologyPort.OntologyLoadResult malformedSyntax =
                new JenaOntologyAdapter(broken, "CTR-ONTO1-ABOX-001").load();
        assertEquals(OntologyPort.OntologyLoadResult.CODE_MALFORMED, malformedSyntax.failureCode());
    }

    @Test
    void runtimeRepositoryValidatesCandidateAgainstW12Shapes() {
        byte[] positive = resource(POS);
        byte[] negative = resource(NEG);
        JenaSemanticRepositoryAdapter adapter = new JenaSemanticRepositoryAdapter();
        adapter.load(new SemanticPackage("onto1-l1-abox-runtime", "0.1.0-CANDIDATE",
                positive, shape()));

        assertTrue(adapter.validate(positive).conforms(), "候选正例数据图应满足 W12 修复后形状");
        com.gien.gits.semantic.SemanticRepositoryPort.ValidationResult negativeResult =
                adapter.validate(negative);
        assertFalse(negativeResult.conforms(), "候选负例数据图应被拒绝");
        assertTrue(negativeResult.reportText().contains("ONTOLOGY_AUTHORITY_LEVEL_INVALID"),
                "W12 修复后嵌套具名码应在报告文本中可见");
    }
}
