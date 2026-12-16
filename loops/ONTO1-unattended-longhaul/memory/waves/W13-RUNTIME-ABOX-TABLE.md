# W13｜运行时 A-Box 加载/计数/形状验证证据载体表（开发侧 Proposal，不代替独立 QA 判定）

> 依据：`../Leibniz-KERT/specs/ontology/PROVENANCE.md:66`（运行时 A-Box 个体为 0）；架构 Finding P5（授权文档 §7）；`W13-PLAN.md`；`JenaOntologyAdapter.java:70-105`、`OntologyPort.java:93-118`、`JenaSemanticRepositoryAdapter.java:20-55`。
> 本表由实现侧（`adapter-engineer`）建立**可复现证据载体**，**不代替独立 QA 判定**、不充当 S5 语义验收、不宣称消费切换或选项 B 生效。
> 口径：`NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_EFFECTIVE` / `NOT_MET` / `BLOCKED` **一律不得当通过**；INCONCLUSIVE 表示当前环境不具备验证条件，不计为通过、不得在汇报中计为通过。

## 1. 执行链与可判定结果

| 项 | 值 / 回源 |
|---|---|
| 测试 | `adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1L1AboxRuntimeLoadingTest.java`（4 项） |
| 绿测留证 | `evidence/W13-ITER-green-junit-20261216T143140Z.log`（`BUILD SUCCESS`、`Tests run: 4, Failures: 0`、`ABOX_INDIVIDUAL_COUNT=2`） |
| 命令证据 | `evidence/W13-check-20261216T143149Z.log`（`make check` exit 0，22/23 通过 + 1 项 INCONCLUSIVE） |
| 候选数据图 | `adapters/semantic-jena/src/test/resources/onto1-l1-abox/l1-abox-{positive,negative}.ttl`（W11 落地、W12 补 `a gits:EvidenceRefTarget`，与 `specs/ontology/examples/*.json` 逐字段一致） |
| 权威形状 | `specs/ontology/shapes/l1-abox-authority.shacl.ttl`（W12 合同先行修复后，sha256 `071c066b…`） |

| 判据 | 结果 | 说明 |
|---|---|---|
| `JenaOntologyAdapter.load()` 读候选数据图 | `loaded` | `failureCode=null`、`OntologySnapshot` 非空 |
| 个体计数 | **`ABOX_INDIVIDUAL_COUNT=2`** | `countIndividuals` 只计非 schema 类型主语；`evidence()` 含 `individuals=2`，非空转 |
| 版本派生与变异复验 | PASS | `CTR-ONTO1-ABOX-001@sha256:<16hex>`；内容改一个注释 ⇒ 版本变，同内容重放版本不变（V2 判据的机械保障） |
| fail-closed 两类失败态 | PASS | 文件不可达 → `ONTOLOGY_MISSING`；空文件 / 语法错 Turtle → `ONTOLOGY_MALFORMED`，均不抛异常、不给快照 |
| `JenaSemanticRepositoryAdapter` 形状验证 | PASS | 候选正例 `conforms=true`；负例 `conforms=false` 且 `reportText` 含 `ONTOLOGY_AUTHORITY_LEVEL_INVALID`（W12 修复后具名码可见） |

## 2. 口径区分（关键，防止外推）

- 本波证明：**受控候选 L1 A-Box 数据图**可由既有运行时 Port/Adapter 加载、计数（2 个个体）、按 W12 修复后形状验证；未新增接口、字段、端点或业务副作用。
- 本波**未**证明、也不宣称：生产运行时已加载这些个体。`apps/api` 的 `SemanticQueryPort` 仍由 `SemanticQueryConfig` 装配为 `FailClosedSemanticQueryGuard`，shadow 阶段仍返回基于查询 ID 长度的确定性占位计数；故 `PROVENANCE.md:66` 口径的**运行时 A-Box 个体仍为 0**，如实登记为未闭合。
- 候选数据图的 2 个个体为「L1 A-Box 权威定义实例 + EvidenceRef 目标节点」，是形状验证夹具，**不是** L1 权威承诺的业务客户/法人/集团/产品身份个体；不得以此宣称 A-Box 权威迁入已生效或消费链已打通。

## 3. 就绪度与无法判定披露（不得计为通过）

| 事项 | 现状 | 归属 |
|---|---|---|
| `semantic-consumption` | `NOT_MET`（独立执行者真实 LLM 观测判定 S3/S5 = FAIL；G-1 不得代判、不得改写 `evidence/gk-ke-semantic-consumption/`） | 独立执行者判定 |
| `gate-injection-tests` | `INCONCLUSIVE`（`scripts/gate_injection_tests.py:799-813`；`make check` 口径 22/23 + 1 无法判定） | 独立验证条件 |
| CQ1~CQ6 / R1~R9 共 15 项 | 仍 `NOT_EVALUATED`（`W5-ACCEPTANCE-TABLE.md` 判定列未改） | S5 独立 QA 判定 |
| 投影 / KERT 侧权威实例生效 | `NOT_EFFECTIVE` | `HUMAN_GATE`（S4） |
| `e2e-owner` 回滚预案复核 | `NOT_EVALUATED` | 独立复核角色 |
| `forbidden_now` / `wave_unlock` / `owner_activated` | 仍 `BLOCKED` | 人类门 |
| 生产运行时 A-Box 个体 | 仍为 0（口径见 §2） | 未闭合 |

## 4. 非声明

本表不新增状态词汇、不改合同 SSOT、不改治理判据、不代签、不作独立 QA 签署、不把候选数据图的加载/计数/形状验证外推为 CQ/R 验收通过或消费切换生效、不提升 `gate_state.current`、不宣称选项 B 已生效或生产就绪；不手改 `generated/`、不启用隔离资产、不填任何人类签名字段、不记 `QA_PASS`。
