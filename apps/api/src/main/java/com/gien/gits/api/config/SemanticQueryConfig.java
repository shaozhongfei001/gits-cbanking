package com.gien.gits.api.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import com.gien.gits.semantic.FailClosedSemanticQueryGuard;
import com.gien.gits.semantic.RegisteredSemanticQueryCatalog;
import com.gien.gits.semantic.SemanticQueryPort;

/**
 * 语义查询生产装配（ONTO1 W9）：把已注册的目录与 fail-closed 守卫组装为 {@link SemanticQueryPort} bean。
 *
 * <p>闭合 {@code ../Leibniz-KERT/specs/ontology/PROVENANCE.md:66} 登记的「SemanticQueryPort 生产装配无 bean」
 * 缺口，使 P20 激活合同声明的语义查询 ID 可经 Port 执行。沿用既有 Port/守卫/目录，不新造接口、不发明字段。
 * shadow 阶段守卫仍返回确定性占位计数、不连接真实语义端点、不产生业务副作用；SEC-005 原始 SPARQL 与
 * 未登记 ID 一律 {@code DENY_ONLY_REGISTERED_QUERY_ID}。</p>
 */
@Configuration
public class SemanticQueryConfig {

    @Bean
    public RegisteredSemanticQueryCatalog registeredSemanticQueryCatalog() {
        return new RegisteredSemanticQueryCatalog();
    }

    @Bean
    public SemanticQueryPort semanticQueryPort(RegisteredSemanticQueryCatalog catalog) {
        return new FailClosedSemanticQueryGuard(catalog);
    }
}
