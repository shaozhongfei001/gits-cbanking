# W13｜Plan（运行时 A-Box 加载/计数/形状验证链的可判定证据载体）

## Goal

针对 `../Leibniz-KERT/specs/ontology/PROVENANCE.md:66` 与架构 Finding P5 登记的「运行时 A-Box 个体为 0」，在 W8 扩大的 `LOOP.yaml.scope.include`（`adapters/**`）内，用**既有** Port/Adapter 把候选 L1 A-Box 数据图的「可加载、可计数、可验证」变成可判定证据：复用 `JenaOntologyAdapter`（`OntologyPort.load()` → `OntologySnapshot.evidence()` 的 `individuals=N`）与 `JenaSemanticRepositoryAdapter`（`load`/`validate`），串上 W12 修复后的 `CTR-ONTO1-SHACL-001` 形状。不改生产装配、不连真实端点、不新增接口或字段。

## 依据与回源

- `adapters/semantic-jena/src/main/java/com/gien/gits/adapter/jena/JenaOntologyAdapter.java:31-46,70-105`（读真实文件、按内容 `sha256:16hex` 派生 `ontologyVersion`、schema 类型不算个体、`countIndividuals`）；`modules/semantic-runtime/src/main/java/com/gien/gits/semantic/OntologyPort.java:93-118`（`OntologySnapshot.evidence()` 输出 `individuals=`）。
- `adapters/semantic-jena/src/main/java/com/gien/gits/adapter/jena/JenaSemanticRepositoryAdapter.java:20-55`（`SemanticPackage` 加载 + `ShaclValidator` 验证）。
- 候选数据图：`adapters/semantic-jena/src/test/resources/onto1-l1-abox/l1-abox-{positive,negative}.ttl`（W11 落地、W12 补 `a gits:EvidenceRefTarget`，与 `specs/ontology/examples/*.json` 逐字段一致）。
- W12 合同先行结果：`ONTOLOGY_AUTHORITY_LEVEL_INVALID` 已进入顶层报告（`W12-CONTRACT-FIRST-TABLE.md` §2）。
- `LOOP.yaml.scope.include` 含 `adapters/**` / `modules/semantic-runtime/**` / `apps/api/**`；授权 `OWNER_OVERRIDE_20261216_SCOPE_QA`（授权文档 §9）；本波**不新增/修改 `specs/` 合同源**，故无需 `make generate`。

## 产物

| 对象 | 动作 |
|---|---|
| `adapters/semantic-jena/src/test/java/.../Onto1L1AboxRuntimeLoadingTest.java` | JUnit：`JenaOntologyAdapter` 加载候选数据图并给出 `ABOX_INDIVIDUAL_COUNT`、内容哈希派生版本与变异复验、fail-closed 两类失败态、生产 adapter 形状验证与具名拒绝码 |
| `memory/waves/W13-runtime-abox-test.py` / `W13-PLAN.md` | 波次 ITER 计划与验收红测 |
| `memory/waves/W13-RUNTIME-ABOX-TABLE.md` | 加载/计数/验证证据载体表（含「生产运行时 A-Box 个体仍 0」的如实披露） |
| `evidence/W13-*` | JUnit 绿测、波次红/绿、`make check` 命令证据 |

## 预期红测与判据

`W13-runtime-abox-test.py` 首跑 RED（exit 2）：JUnit 测试、`ABOX_INDIVIDUAL_COUNT` 绿测日志、`W13-check`、波次红测登记、证据载体表缺失；不变式（W12 合同源哈希/manifest、五合同、四条 `migration_status`、hard veto 三行、`agent_must_not`、人类签名字段、`gate_state.current`、`owner_activated`/`wave_0` BLOCKED、独立判定载体哈希、scope 白名单、`EVIDENCE.json.independent_qa`）已 PASS。先写 `FAILURES.md` → 落 JUnit 测试 → 复跑绿 → `make check` → 落载体表 → 原测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

**口径区分（关键）**：本波证明的是「受控候选 L1 A-Box 数据图可由既有运行时 adapter 加载、计数（>0）并通过 W12 修复后的形状验证」；**不等于**生产运行时已加载这些个体。`apps/api` 的 `SemanticQueryPort` 装配仍为 `FailClosedSemanticQueryGuard`、shadow 阶段仍返回确定性占位计数，故 `PROVENANCE.md:66` 口径的**运行时 A-Box 个体仍为 0**，如实披露为未闭合。

不新增/修改 `specs/` 合同源、不手改 `generated/`、不改 `SemanticQueryConfig` / `FailClosedSemanticQueryGuard` / `RegisteredSemanticQueryCatalog`、不新增 Port 接口或合同字段、不连接真实语义端点、不改 `evidence/gk-ke-semantic-consumption/` 独立判定、不改 `W5-ACCEPTANCE-TABLE.md` 的 15 项 `NOT_EVALUATED` 判定列、不提升 `gate_state.current`、不记 `QA_PASS`、不解锁 `owner_activated`、不宣称选项 B 生效或生产就绪。`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、投影 `NOT_EFFECTIVE`、`e2e-owner` 复核 `NOT_EVALUATED` 一律如实披露、不得计为通过。
