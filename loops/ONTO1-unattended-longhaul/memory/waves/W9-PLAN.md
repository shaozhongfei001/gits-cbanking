# W9｜Plan（运行时消费侧：`SemanticQueryPort` 生产装配与已声明查询执行）

## Goal

在 W8 扩大的 scope 内闭合 `../Leibniz-KERT/specs/ontology/PROVENANCE.md:66` 的部分缺口：`SemanticQueryPort` 生产装配无 bean、5 条 `semanticQueries` 从未执行。按 TDD 先写 JUnit 红测（编译失败即红），再落 `apps/api` 配置类装配已有 Port/守卫/目录，不新造 Port 接口、不发明字段。

## 依据与回源

- Owner 点名授权 `OWNER_OVERRIDE_20261216_SCOPE_QA`（授权文档 §9）与 `LOOP.yaml.scope.include` 新增 `modules/semantic-runtime/**`、`apps/api/**`。
- R2 §3 `:143`（S3：`modules/` 领域逻辑、`adapters/` 实现、`apps/` 装配、`SemanticQueryPort` bean）；架构 Finding P5（授权文档 §7）。
- `modules/semantic-runtime/src/main/java/com/gien/gits/semantic/SemanticQueryPort.java:3-8`；`FailClosedSemanticQueryGuard.java:8-25`（P20/SEC-005 只允许注册查询 ID）；`RegisteredSemanticQueryCatalog.java:14-27`（9 个登记 ID）；`SemanticQueryId.java:8-14`（`SQ-[A-Z0-9-]+`）。
- 5 条声明查询：`specs/knowledge-architecture/activations/AC-PREVISIT-001.json:24` 与 `specs/knowledge-architecture/examples/AP-PREVISIT-GOLDEN.json:24`。
- `apps/api/pom.xml:8`（已依赖 `semantic-runtime`）、`spring-boot-starter-test`（`:36`）；`.codebuddy/rules/backend-local/RULE.mdc`（TDD、JUnit5 + AssertJ）；`AI_GUIDE.md:16` 合同先行（本波**不新增/修改合同**，故无需 `make generate`）。

## 产物

| 对象 | 动作 |
|---|---|
| `apps/api/src/test/java/com/gien/gits/api/config/SemanticQueryConfigTest.java` | TDD 红测：bean 存在、9 个登记 ID、5 条声明查询执行返回确定性 `QueryResult`、raw SPARQL/未登记 ID/空请求 fail-closed |
| `apps/api/src/main/java/com/gien/gits/api/config/SemanticQueryConfig.java` | `@Configuration` 装配 `RegisteredSemanticQueryCatalog` 与 `SemanticQueryPort`（`FailClosedSemanticQueryGuard`） |
| `memory/waves/W9-runtime-chain-test.py` / `W9-PLAN.md` / `evidence/W9-*` | 波次验收测试、JUnit 红/绿日志、`make check` 证据 |

## 预期红测与判据

`SemanticQueryConfigTest` 首跑因 `SemanticQueryConfig` 不存在而编译失败（exit≠0）；`W9-runtime-chain-test.py` 首跑 RED（exit 2）。先写 `FAILURES.md` → 落配置类 → 复跑 JUnit 绿 → `make check` → 波次测试复跑绿。max_attempts 取 3（严于 `LOOP.yaml:46` 的 5）；无 ITER 红测不得 ACCEPT。

## 边界

不新增/修改 `specs/` 合同源、不手改 `generated/`、不连接真实语义端点（shadow 阶段守卫返回确定性占位计数）、不改 `RegisteredSemanticQueryCatalog.REGISTERED`、不引入隔离资产、不记 `QA_PASS`、不提升 `gate_state.current`、不宣称选项 B 生效；运行时 A-Box 个体仍为 0，本波如实披露为未闭合。
