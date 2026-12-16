package com.gien.gits.api.config;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import java.util.Map;

import org.junit.jupiter.api.Test;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

import com.gien.gits.semantic.FailClosedSemanticQueryGuard;
import com.gien.gits.semantic.RegisteredSemanticQueryCatalog;
import com.gien.gits.semantic.SemanticQueryId;
import com.gien.gits.semantic.SemanticQueryPort;
import com.gien.gits.semantic.SemanticQueryRequest;
import com.gien.gits.semantic.SemanticQueryResult;

/** ONTO1 W9：语义查询生产装配与 P20 已声明查询的可执行性（合同测试 + fail-closed 负例）。 */
class SemanticQueryConfigTest {

    private static final List<String> PREVISIT_SEMANTIC_QUERIES = List.of(
            "SQ-CUSTOMER-RELATIONSHIP",
            "SQ-RELATED-LEGAL-ENTITIES",
            "SQ-KYC-GAPS",
            "SQ-OPEN-COMMITMENTS",
            "SQ-ACTIVE-PRODUCT-VERSIONS");

    @Test
    void registersPortAndExecutesDeclaredQueries() {
        try (AnnotationConfigApplicationContext context =
                     new AnnotationConfigApplicationContext(SemanticQueryConfig.class)) {
            SemanticQueryPort port = context.getBean(SemanticQueryPort.class);
            RegisteredSemanticQueryCatalog catalog = context.getBean(RegisteredSemanticQueryCatalog.class);
            assertThat(port).isInstanceOf(FailClosedSemanticQueryGuard.class);
            assertThat(catalog.registeredIds()).hasSize(9);
            assertThat(catalog.registeredIds()).containsAll(PREVISIT_SEMANTIC_QUERIES);
            for (String id : PREVISIT_SEMANTIC_QUERIES) {
                SemanticQueryResult result = port.execute(
                        SemanticQueryRequest.of(new SemanticQueryId(id), Map.of("customerId", "CUST-001")));
                assertThat(result).isInstanceOf(SemanticQueryResult.QueryResult.class);
                SemanticQueryResult.QueryResult queryResult = (SemanticQueryResult.QueryResult) result;
                assertThat(queryResult.queryId().value()).isEqualTo(id);
                assertThat(queryResult.rowCount()).isEqualTo(id.length());
            }
        }
    }

    @Test
    void rejectsRawSparqlUnknownIdAndNullRequest() {
        try (AnnotationConfigApplicationContext context =
                     new AnnotationConfigApplicationContext(SemanticQueryConfig.class)) {
            SemanticQueryPort port = context.getBean(SemanticQueryPort.class);
            SemanticQueryResult raw = port.execute(new SemanticQueryRequest(
                    new SemanticQueryId("SQ-CUSTOMER-RELATIONSHIP"), Map.of(), "SELECT * WHERE { ?s ?p ?o }"));
            SemanticQueryResult unknown = port.execute(SemanticQueryRequest.of(
                    new SemanticQueryId("SQ-NOT-REGISTERED"), Map.of()));
            SemanticQueryResult empty = port.execute(null);
            for (SemanticQueryResult denied : List.of(raw, unknown, empty)) {
                assertThat(denied).isInstanceOf(SemanticQueryResult.Denied.class);
                assertThat(((SemanticQueryResult.Denied) denied).decisionCode())
                        .isEqualTo(FailClosedSemanticQueryGuard.DENY_CODE);
            }
        }
    }
}
