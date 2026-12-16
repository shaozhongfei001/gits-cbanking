# W11｜Jena SHACL 原生验证证据载体表（开发侧 Proposal，不代替独立 QA 判定）

> 依据：`W5-ACCEPTANCE-TABLE.md` §3（`publication-intake` 场景、`目标数未采集` / `NOT_EVALUATED`）；`CTR-ONTO1-SHACL-001`（`specs/CONTRACT_INDEX.yaml:1122-1134`）；`W11-PLAN.md`。
> 本表由实现侧（`adapter-engineer`）建立**可复现证据载体**，**不代替独立 QA 判定**、不充当 S5 语义验收、不改 `W5-ACCEPTANCE-TABLE.md` 的判定列、不提升 `gate_state.current`、不宣称选项 B 已生效。
> 口径：`NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_EFFECTIVE` / `NOT_MET` / `BLOCKED` **一律不得当通过**；INCONCLUSIVE 表示当前环境不具备验证条件，不计为通过、不得在汇报中计为通过。

## 1. 场景与执行链（回源）

| 项 | 值 / 回源 |
|---|---|
| 验证场景 | 发布前摄取 `publication-intake`（`W5-ACCEPTANCE-TABLE.md` §3） |
| 权威形状源 | `specs/ontology/shapes/l1-abox-authority.shacl.ttl`，sha256 `7c551289f67c754d2cdef29b8ef2479d7f81f4d6ff27ca814622aa50d977da39` |
| 合同注册 | `CTR-ONTO1-SHACL-001`（`kind=turtle`、`generated=[]`、`status=CANDIDATE`） |
| 正/负例权威夹具 | `specs/ontology/examples/l1-abox-{positive,negative}.json` |
| 数据图资源 | `adapters/semantic-jena/src/test/resources/onto1-l1-abox/l1-abox-{positive,negative}.ttl`（头注释记录来源路径与源 sha256；波次测试用 `rdflib` 逐字段比对一致） |
| 原生引擎 | Jena 6.2.0 `ShaclValidator` + `Shapes.parse`（`adapters/semantic-jena/pom.xml:8-9`）；范式回源 `Onto1SimShapeValidationTest.java:20-30,135-165` |
| 执行测试 | `Onto1L1AboxShapeValidationTest.java`（5 项）；命令 `./mvnw -o -batch-mode --no-transfer-progress -pl adapters/semantic-jena -am -Dtest=Onto1L1AboxShapeValidationTest -Dsurefire.failIfNoSpecifiedTests=false test` |
| 绿测留证 | `evidence/W11-ITER-green-junit-20261216T141953Z.log`（`BUILD SUCCESS`、`Tests run: 5, Failures: 0`、`EXIT_CODE=0`） |
| 命令证据 | `evidence/W11-check-20261216T142011Z.log`（`make check` exit 0） |

## 2. 可判定结果（开发侧自检）

| 判据 | 结果 | 说明 |
|---|---|---|
| 形状源 sha256 守卫 | PASS | `7c551289…` 未漂移；4 个 `sh:NodeShape`、1 个 root shape、`sh:targetClass gits:L1AboxAuthorityDefinition` |
| 目标节点数 `targetNodeCount`（正例） | **1** | 非空转（R4「实际目标数=0 不得给绿」适用：本场景目标数已采集且 =1） |
| 正例 `conforms()` | true，`getEntries()` 空 | 顶层 8 字段、`SourceIdentifierShape` 6 字段、`EvidenceRefShape` 4 字段、`ProjectionShape` 3 字段均满足形状 |
| 生产 adapter 路径 | 一致 | `JenaSemanticRepositoryAdapter.load/validate`（`SemanticPackage("onto1-l1-abox-shapes","0.1.0-CANDIDATE",…)`）正例 conforms / 负例不 conforms |
| 负例 `conforms()` | false | 顶层具名码：`ONTOLOGY_AUTHORITY_ENTITY_CONFLATION`、`MISSING_SOURCE_IDENTIFIER`、`ONTOLOGY_EVIDENCE_REF_INCOMPLETE`、`Closed[…]`（`sh:closed` 拦截自造 `migration_status`） |
| 变异复验（6 项） | 6/6 具名检出 | 权威混同 / 缺授权依据 / `authorityLevel` 越界 / `status` 越界 / `hostingRepo` 越界 / 缺 `evidenceId`，逐项注入已知故障要求判 FAIL |
| 空图空转 | 如实判定 | 空数据图 `targetNodeCount=0` 且 `conforms=true`，只证明无违规、不证明形状有判别力 |

### 具名拒绝码分层（如实披露引擎行为）

| 层 | 读取方式 | 得到的码 |
|---|---|---|
| 顶层 `ValidationReport.getEntries()[].message()` | `messages()` | 父属性形状/节点形状级码（如 `ONTOLOGY_AUTHORITY_ENTITY_CONFLATION`、`ONTOLOGY_EVIDENCE_REF_INCOMPLETE`） |
| 报告模型全部 `sh:resultMessage` | `reportMessages()` | 与顶层一致；Jena 6.2.0 对 `sh:node` **不生成 `sh:detail` 结果** |

**发现的设计不合理点（本波只披露、不改合同源）**：`EvidenceRefShape` 内 `gits:authorityLevel` 的 `sh:in` 违规声明了 `sh:message "ONTOLOGY_AUTHORITY_LEVEL_INVALID"`，但父属性形状 `gits:evidenceRef` 的 `sh:node` 只产出父级码 `ONTOLOGY_EVIDENCE_REF_INCOMPLETE`；嵌套具名码未进入报告。即 R6 期望的「fail-closed 具名拒绝」在该场景退化为笼统节点级码。该缺陷已在 JUnit 中用 `assertFalse` 显式钉住，留作 W12 合同先行链候选（`specs/` 源 → `make generate` → `make check` → 实现），W11 不越界修复。

## 3. 就绪度与无法判定披露（不得计为通过）

| 事项 | 现状 | 归属 |
|---|---|---|
| `semantic-consumption` | `NOT_MET`（独立执行者真实 LLM 观测判定 S3/S5 = FAIL）；`scripts/gk_ke_semantic_consumption.py:258-287` 只汇总不代判（G-1） | 独立执行者判定，AI 不得代判、不得改写 `evidence/gk-ke-semantic-consumption/` |
| `gate-injection-tests` | `INCONCLUSIVE`（`make check` 口径；`scripts/gate_injection_tests.py:799-813` 覆盖不完整不得判 PASS） | 独立验证条件 |
| CQ1~CQ6 / R1~R9 共 15 项 | 仍 `NOT_EVALUATED`（`W5-ACCEPTANCE-TABLE.md` §1/§2 判定列未改） | S5 独立 QA 判定 |
| 运行时 A-Box 个体 | 仍为 0 | 未闭合 |
| 投影 / KERT 侧权威实例生效 | `NOT_EFFECTIVE` | `HUMAN_GATE`（S4） |
| `e2e-owner` 回滚预案复核 | `NOT_EVALUATED` | 独立复核角色 |
| `forbidden_now` / `wave_unlock` / `owner_activated` | 仍 `BLOCKED` | 人类门（四 Owner 分域激活签署未发生） |

## 4. 非声明

本表不新增状态词汇、不改合同 SSOT、不改治理判据、不代签、不作独立 QA 签署、不把 SHACL 原生结果外推为 CQ/R 验收通过、不提升 `gate_state.current`、不宣称选项 B 已生效或生产就绪；不手改 `generated/`、不启用隔离资产、不填任何人类签名字段。本波结果只证明「权威形状在本机 Jena 引擎上有判别力且目标数非空转」，属开发侧证据载体。
