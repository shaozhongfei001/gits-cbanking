
# ONTO1-unattended-longhaul｜索引依据（代码事实索引与检索底座）

> 流程依据：`docs/governance/CODE-FACT-INDEX-PROCESS.md`（GOV-CFI-001）
> 约束：索引是 **DERIVED 派生视图**，只给线索；下表"回源结论"必须带 `文件:行` 才可被引用。

| 项 | 值 |
|---|---|
| **索引版本** | `.ua/knowledge-graph.json` 缺失；`.ua/merge-meta.json` 未记录 `kertCommit`，gits 侧工作区提交 `b72b8bb2` |
| **新鲜度声明** | `INDEX_ABSENT`（2026-12-16 R2 启动会话，开工与收工一致） |
| **门禁** | `make index-status` → **WARN**（RC=0；F1 索引产物缺失、F2 `kertCommit` 未记录 ⇒ KERT 侧漂移不可判定）；`nodes=None, drift={}, kert_drift=N/A` |

## 候选影响面（来自索引 L0/L1/L2，**未回源前不得作为事实**）

| # | 候选对象（模块 / 文件 / 类） | 索引来源 | 回源结论（`文件:行`） | 判定 |
|---|---|---|---|---|
| 1 | 无索引候选面 | `INDEX_ABSENT`，L0/L1/L2 均不可用（F1） | 依 `code-fact-index` 规则"索引未覆盖，全部回源"；改以 `specs/CONTRACT_INDEX.yaml:132-134,176-178,194-196,212-214` 与治理文档建立影响面 | 待定（不升格为事实） |

**回源替代清单（本批次实际使用，非索引产物）**

| # | 回源位置 | 确认的事实 |
|---|---|---|
| 1 | `specs/CONTRACT_INDEX.yaml:132-134` | CTR-DATA-002 已登记 `migration_target: Leibniz-KERT` / `migration_adr: ADR-0018` / `migration_status: pending_kert_landing` |
| 2 | `specs/CONTRACT_INDEX.yaml:176-178` | CTR-MAP-001 同一迁移登记与待落地状态 |
| 3 | `specs/CONTRACT_INDEX.yaml:194-196` | CTR-DATA-003 同一迁移登记与待落地状态 |
| 4 | `specs/CONTRACT_INDEX.yaml:212-214` | CTR-DATA-004 同一迁移登记与待落地状态（2505 条 Oracle 元数据种子 Claim） |
| 5 | `docs/governance/ONTO1-三方评审召集规则-DRAFT.md:36,62,79` | 数据平台方覆盖 L1 A-Box 权威与投影；T-8 为数据投影合同生效触发；L1 实例权威/投影生效由数据平台方持 hard veto |
| 6 | `docs/governance/ONTO1-三方评审召集规则-DRAFT.md:86` | veto 须具名、书面、给理由与解除条件；沉默不得视为同意 |
| 7 | `loops/ONTO1-ontology-split/LOOP.yaml:18-19,55-62` | `gate_state.current=RETURN_TO_HLD`；`wave_1/2/3`、`owner_activated` BLOCKED |
| 8 | `loops/ONTO1-ontology-split/memory/OWNER-DECISIONS-2026-09-21-LANDING.md:342-348` | 选项 B 为目标态登记、非生效声明；S1.5 五项合法前置 |
| 9 | `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md:39,140,189,194,262,264` | S1.5 Gate 定义、HUMAN_GATE、模型档位、S1 及以后开发需另行点名 |
| 10 | `loops/ONTO1-unattended-longhaul/LOOP.yaml:22-47` | 三门禁命令源、`max_attempts_per_gate=5`、`record_before_fix=true` |
| 11 | `scripts/record_gate.py:63-117` / `scripts/onto1_wave0_readiness.py:9-12,34-35` | ITER 计数与失败先登记机制；`--gate` 在 G-1 前期望 exit=2，R6/R7 为 HUMAN_GATE 型 NOT_READY |
| 12 | `AI_GUIDE.md:13-22` / `.codebuddy/rules/workspace/RULE.mdc` §2-3 | 合同 SSOT、`generated/` 只读、AI 只产候选 Claim/Proposal |

## 索引未覆盖、必须回源的盲区（本轮实际踩到的）

| # | 问题 | 索引为何答不了 | 回源位置（`文件:行`） |
|---|---|---|---|
| 1 | T-8 数据平台方书面同意回执是否存在、hard veto 是否完好 | 索引无治理文档语义、无跨仓边、无回执级解析 | `docs/governance/ONTO1-三方评审召集规则-DRAFT.md:36,62,79,86`；`loops/ONTO1-unattended-longhaul/evidence/W0-ITER-red-S15-preconditions-20261216T020711Z.log` |
| 2 | 四条 KERT 迁移合同的 `migration_status` 字段现状 | 索引无合同字段级解析 | `specs/CONTRACT_INDEX.yaml:134,178,196,214` |
| 3 | `gate_state.current` 与波次解锁状态 | 索引无 Loop 状态机语义 | `loops/ONTO1-ontology-split/LOOP.yaml:18-19,55-62` |
| 4 | `.ua/merge-meta.json` 的 KERT 侧漂移 | `make index-status` F2：`kertCommit` 未记录 | `make index-status` 输出（WARN F2） |

## 本批次新增的可复用结论（供下一 holder 免于重复通读源码）

| # | 结论 | 出处（`文件:行`） | 落地位置 |
|---|---|---|---|
| 1 | 选项 B 目标态 ≠ 生效；前置须 ADR + T-8 书面同意回执 + 合同源变更 + 数据所有者授权 | `OWNER-DECISIONS-2026-09-21-LANDING.md:342-348`；R2 `:39,140` | `memory/BLOCKED.md` 本会话段 |
| 2 | 四条 KERT 迁移合同仍 `pending_kert_landing`，未发生权威条目变更 | `specs/CONTRACT_INDEX.yaml:134,178,196,214` | `memory/waves/W0-PLAN.md` 合同影响面清单 |
| 3 | `--gate` 的 R6/R7 是人类动作型 NOT_READY，AI 无法在权限内修绿 | `scripts/onto1_wave0_readiness.py:9-12,34-35`；`evidence/W0-ITER-red-wave0-readiness-20261216T020654Z.log` | `FAILURES.md` |
| 4 | `make check` 的 `READINESS NOT MET` 与 `INCONCLUSIVE` 不得计为通过 | `evidence/contract_check-20261216T020736Z.log` | `EVIDENCE.md` 如实声明段 |
| 5 | 五条件独立性与选项 B 冲突：条件 ⑤ 不随 KERT 节奏、`authorityEntity`/`hostingRepo` 分列非同一值、发布门硬约束 | `docs/architecture/ONTO1-Wave1独立语义契约库五条件落地方案-DRAFT.md:89-97,121,154` | 授权文档 §7 P3；ADR 候选草案 §3 |
| 6 | `crossRepoAuthorization` 由 Owner 授予全局 TL；被授权方不得由授权方单方声明已授权 ⇒ 自授权环 | `specs/knowledge-architecture/registry/provider-bindings.json:7`；`三方评审:83` | 授权文档 §7 P4 |
| 7 | `record_gate.py` 只接受 `LOOP.yaml.gates` 中的 id，阶段 Gate 无机读命令 | `scripts/record_gate.py:50-52`；`loops/ONTO1-unattended-longhaul/LOOP.yaml:22-41` | 授权文档 §7 P6；`memory/waves/W2-S15-GATE-TABLE.md` |
| 8 | `ADR-0018` 状态 `ACCEPTED_PENDING_CROSS_REPO_EXECUTION`，对象是 Oracle 数据理解能力迁出，非目标形态变更 ADR | `docs/architecture/ADR-0018-oracle-data-understanding-migration-to-kert.md:1-6` | `memory/authorization-receipt.CANDIDATE.json.adr_0018_note` |
| 9 | 材料包须冻结哈希；决议最小字段含 `decisionId`/`subjectRef`/`trigger`/`verdict`/`attendees[]`/`artifacts[]`/`vetoes[]` | `ONTO1-三方评审召集规则-DRAFT.md:137-151` | `memory/waves/W2-artifacts.json`；合同差分文档 §4 |

## W2 索引声明补记

- 开工与收工均为 `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；索引未覆盖，本波 9 条新增可复用结论全部回源 `文件:行` 后落本文件与候选制品，未升格为权威事实。

## W5 索引声明补记（开工/收工一致：`INDEX_ABSENT`）

- `make index-status` 复核：RC=0、WARN F1（`.ua/knowledge-graph.json` 缺失）/ F2（`.ua/merge-meta.json` 未记录 `kertCommit`）；`nodes=None, drift={}, kert_drift=N/A`。索引未覆盖，本波结论全部回源 `文件:行`，未升格为权威事实、未入 `evidence/`、未进 Gate 判定。

| # | 回源位置 | 本波确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `scripts/contract_pipeline.py:104-109,242-243,277-287` | `turtle` 类合同只做基本 Turtle 校验、`generated=[]` 不产物化；源哈希入 `manifest.source_hashes`、条目入 `contract-catalog.json` | `specs/ontology/shapes/l1-abox-authority.shacl.ttl`；`CTR-ONTO1-SHACL-001` |
| 2 | `specs/ontology/l1-abox-authority.schema.json:6-96` | `additionalProperties:false`、七必填、SourceIdentifier 六必填、knowledgeState 九态、`status` 仅 `CANDIDATE` | 形状 `sh:closed`/`sh:minCount`/`sh:in`；正负例夹具 |
| 3 | `docs/review/ARCH-ONTO-2026-001-rereview-package/08-CQ语义验收矩阵.md` §CQ1~CQ6 | 六类 Competency Questions 的冻结判据与变异用例，夹具落地为实施阶段工作 | `memory/waves/W5-ACCEPTANCE-TABLE.md` §1（15 项判定中的 6 项） |
| 4 | `docs/architecture/ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:1-6,35-45` | R1~R9 为 DRAFT 内部规则；R4 废止「每类一 Shape」，要求场景清单 + 覆盖矩阵、空转不得给绿 | `W5-ACCEPTANCE-TABLE.md` §2/§3 |
| 5 | `loops/ONTO1-unattended-longhaul/memory/waves/W2-S15-GATE-TABLE.md:12` | S5 判定角色为 `independent-qa`，开发侧不得记验收签署 | `W5-ACCEPTANCE-TABLE.md` 表头与 §6 |
| 6 | `scripts/run_gates.py` / `evidence/W5-check-20261216T133523Z.log` | `semantic-consumption` NOT_MET 与 `gate-injection-tests` INCONCLUSIVE 不计入门禁失败、也不得计为通过 | `W5-ACCEPTANCE-TABLE.md` §5；`EVIDENCE.md` |
| 7 | `.venv` 依赖实测（`rdflib=True`、`pyshacl=False`） | 本机只能用 `rdflib` 解析形状 Turtle，Jena `ShaclValidator` 正反例不可执行 | `W5-ACCEPTANCE-TABLE.md` §3；`W5-acceptance-test.py` |

- 候选影响面（无索引派生，仅回源范围）：`specs/CONTRACT_INDEX.yaml`、`generated/manifest.json`、`generated/contract-catalog.json`、`specs/ontology/**`、`loops/ONTO1-unattended-longhaul/memory/waves/**`。

## W6 索引声明补记（开工/收工一致：`INDEX_ABSENT`）

- `make index-status` 复核：RC=0、WARN F1/F2；`nodes=None, drift={}, kert_drift=N/A`。索引未覆盖，本波结论全部回源 `文件:行`，未升格为权威事实。

| # | 回源位置 | 本波确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `specs/ontology/l1-abox-authority.schema.json:85-95` | `projection` 只含 `consumerBinding`/`endpointBinding`/`asOf`；GITS 侧只持授权投影 | `specs/ontology/l1-abox-projection.schema.json` 的绑定字段 |
| 2 | `specs/ontology/layer-publication.schema.json:17-32`；`specs/ontology/instances/layer-L1.json:3-5` | `versionIRI` + `contentHash` 为双侧钉值，`latest` 不作生产钉值；L1 候选钉值具体值 | `W6-S4-CONSUMPTION-TABLE.md` §1；投影夹具 `contentHash` |
| 3 | `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md:144,247` | S4 产物与 Gate（回滚预案可复现）、`owner_activated` 仍 BLOCKED；未取得 T-8 与已批准 ADR 前不得宣称权威迁入或投影生效 | `W6-S4-CONSUMPTION-TABLE.md` §1-3 |
| 4 | `scripts/gk_ke_semantic_consumption.py:264-287`；`scripts/gate_injection_tests.py:141` | 语义消费判定由独立执行者作出（G-1），采集器只汇总；`gate-injection-tests` 口径不得代判 | `W6-S4-CONSUMPTION-TABLE.md` §3 |
| 5 | `modules/semantic-runtime/src/main/java/com/gien/gits/semantic/SemanticQueryPort.java:3-8`；`FailClosedSemanticQueryGuard.java:8-25` | P20/SEC-005 只允许注册查询 ID，任意 SPARQL fail-closed；`modules/` 不在 Loop scope | `W6-S4-CONSUMPTION-TABLE.md` §4（只登记消费边界） |
| 6 | `loops/ONTO1-unattended-longhaul/LOOP.yaml:11-24` | `scope.include` 五项；`exclude` 含 `quarantined_assets` 等 | `W6-consumption-test.py` 的 scope 不变式断言 |

- 候选影响面（无索引派生，仅回源范围）：`specs/CONTRACT_INDEX.yaml`、`specs/ontology/**`、`generated/manifest.json`、`generated/contract-catalog.json`、`loops/ONTO1-unattended-longhaul/memory/waves/**`。

## W7 索引声明补记（开工/收工一致：`INDEX_ABSENT`）

- `make index-status` 复核：RC=0、WARN F1/F2；`nodes=None, drift={}, kert_drift=N/A`。索引未覆盖，本波结论全部回源 `文件:行`。

| # | 回源位置 | 本波确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md:144` | S4 Gate 判据为「回滚预案可复现」，`owner_activated` 仍 BLOCKED | `W7-S4-REHEARSAL-TABLE.md` §1 |
| 2 | `loops/ONTO1-unattended-longhaul/memory/waves/W2-S15-GATE-TABLE.md:11` | S4 判定角色 `e2e-owner`，记录类型为证据登记 | `W7-S4-REHEARSAL-TABLE.md` 表头与 §1 末行 |
| 3 | `specs/ontology/instances/layer-L1.json:3-5`；`specs/ontology/instances/projection-L1-GITS.json:4-7` | 候选 `versionIRI`/`contentHash`/`consumerBinding`/`endpointBinding` 唯一取值来源 | `W7-rollback-rehearsal.py.pins()` |
| 4 | `scripts/gk_ke_semantic_consumption.py:264-287` | 采集器只汇总不代判（G-1）；语义消费判定属独立执行者 | `W7-S4-REHEARSAL-TABLE.md` §2 |
| 5 | `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md:189` | 无人值守遇 `HUMAN_GATE` 写 `memory/BLOCKED.md` 停在合法状态，不向人类提问 | `memory/BLOCKED.md` 末段、`memory/ORCHESTRATOR.md` Tick 8 |

- 候选影响面（无索引派生，仅回源范围）：`loops/ONTO1-unattended-longhaul/memory/waves/**`、`evidence/W7-*`、`specs/ontology/instances/**`（只读输入）。

## W8~W10 索引声明补记（开工/收工一致：`INDEX_ABSENT`）

- `make index-status` 复核：RC=0、WARN F1/F2；`nodes=None, drift={}, kert_drift=N/A`。索引未覆盖，本批次结论全部回源 `文件:行`，未升格为权威事实。

| # | 回源位置 | 确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §9；`memory/authorization-receipt.CANDIDATE.json.scope_qa_override_record` | Owner 点名授权扩 scope 与独立智能体角色判定；覆盖 §3.2(1)/§6/§8 与 `agent_must_not` 两条 | `W8-PLAN.md`、`W8-scope-override-test.py` |
| 2 | `scripts/qa_attest.py:20-56`；`scripts/loop_guard.py:144-148,255-263` | 回执仅 `ready_for_independent_qa` + 独立 actor + 仓内证据 + `loop_guard --evidence-only` PASS 可写 | `W10-PLAN.md`、`W10-independent-test.py` |
| 3 | `modules/semantic-runtime/src/main/java/com/gien/gits/semantic/RegisteredSemanticQueryCatalog.java:14-27`；`specs/knowledge-architecture/activations/AC-PREVISIT-001.json:24` | 9 个登记 ID 与 5 条 P20 声明查询；守卫 shadow 阶段确定性占位计数 | `SemanticQueryConfig.java`、`SemanticQueryConfigTest.java` |
| 4 | `apps/api/pom.xml:8`；`../Leibniz-KERT/specs/ontology/PROVENANCE.md:66` | `apps/api` 已依赖 `semantic-runtime`；生产装配无 bean 与 5 条查询从未执行是已登记缺口 | `SemanticQueryConfig.java` 类注释、`W9-PLAN.md` |
| 5 | `loops/ONTO1-ontology-split/LOOP.yaml:18-19,55-76` | `gate_state.current` 提升入口、A-09 上限条件、`wave_unlock`/`owner_activated` BLOCKED | `W10-INDEPENDENT-AGENT-DECISION.md` |
| 6 | `loops/ONTO1-unattended-longhaul/memory/waves/W2-artifacts.json.artifact_revisions` | 材料 revision 追加登记（旧冻结哈希不动），防事后改材料 | `W2-readiness-test.py` 的 revision 链校验 |

- 候选影响面（无索引派生，仅回源范围）：`apps/api/**`、`modules/semantic-runtime/**`（只读）、`loops/ONTO1-ontology-split/LOOP.yaml`、`loops/ONTO1-unattended-longhaul/**`。

## 非声明

- 本文件是**派生线索 + 回源结论**的记录，不是权威职责定义；与 `specs/` 冲突时以 `specs/` 为准。
- 本文件不构成 `QA_PASS`，不作为 Gate/ADR 依据。

## W11 索引声明补记（开工/收工一致：`INDEX_ABSENT`）

- 开工/收工均声明 `INDEX_ABSENT`；索引未覆盖，W11 结论全部回源 `文件:行`，未升格为权威事实，未写入 `evidence/`、未进 Gate 判定、未作 ADR 依据。

| # | 回源位置 | 确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `specs/ontology/shapes/l1-abox-authority.shacl.ttl`；`specs/CONTRACT_INDEX.yaml:1122-1134` | 4 个 `sh:NodeShape`、`sh:targetClass gits:L1AboxAuthorityDefinition`、`sh:closed` / `sh:disjoint` / `sh:in` / `sh:message`；`CTR-ONTO1-SHACL-001` 为 `kind=turtle`、`generated=[]`、`CANDIDATE` | `W11-PLAN.md`、`Onto1L1AboxShapeValidationTest.java` |
| 2 | `adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1SimShapeValidationTest.java:20-30,135-165`；`adapters/semantic-jena/pom.xml:8-9` | 同模块已用 Jena 6.2.0 `ShaclValidator` / `targetNodeCount` / `assertNamedRejection`；`jena-arq` / `jena-shacl` 依赖在册 | `W11-PLAN.md`、`Onto1L1AboxShapeValidationTest.java` |
| 3 | `specs/ontology/examples/l1-abox-{positive,negative}.json` | 负例同时违反权威/承载仓混同、六必填、`authorityLevel` 越界、自造字段 | `l1-abox-{positive,negative}.ttl`、`W11-shacl-native-test.py` |
| 4 | `W5-ACCEPTANCE-TABLE.md` §3/§4/§6 | R4 目标数=0 不得给绿；判定表不代替独立 QA；15 项 `NOT_EVALUATED` | `W11-SHACL-NATIVE-TABLE.md` |
| 5 | `scripts/gate_injection_tests.py:799-813`；`scripts/gk_ke_semantic_consumption.py:258-287` | 覆盖不完整 ⇒ INCONCLUSIVE；消费脚本只汇总独立判定（G-1） | `W11-SHACL-NATIVE-TABLE.md` §3 |

- 候选影响面（无索引派生，仅回源范围）：`adapters/semantic-jena/src/test/**`、`specs/ontology/shapes/**`（只读）、`loops/ONTO1-unattended-longhaul/**`。

## W12 索引声明补记（开工/收工一致：`INDEX_ABSENT`）

- 索引未覆盖（`make index-status` RC=0 + WARN F1/F2）；W12 结论全部回源 `文件:行`，未升格为权威事实、未进 `evidence/`、未进 Gate 判定、未作 ADR 依据。

| # | 回源位置 | 确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `AI_GUIDE.md:16`；`.codebuddy/rules/workspace/RULE.mdc` §2-3 | 合同变化先改合同源 → `make generate` → `make check` → 最后写实现；`generated/` 只读 | `W12-PLAN.md`、`W12-CONTRACT-FIRST-TABLE.md` §1 |
| 2 | `W11-SHACL-NATIVE-TABLE.md` §2；`FAILURES.md` W11 段 | Jena 6.2.0 对 `sh:node` 只生成父级违规，`ONTOLOGY_AUTHORITY_LEVEL_INVALID` 被遮蔽；报告谓词为 `sh:resultMessage` | `W12-PLAN.md`、`Onto1L1AboxShapeValidationTest.java` |
| 3 | `specs/CONTRACT_INDEX.yaml:1122-1134`；`generated/manifest.json.source_hashes` | `CTR-ONTO1-SHACL-001` 的 `kind=turtle` / `generated=[]` / `CANDIDATE`；源哈希随 `make generate` 更新 | `W12-contract-first-test.py` |
| 4 | `W5-ACCEPTANCE-TABLE.md` §3/§6；`scripts/gate_injection_tests.py:799-813` | 15 项判定列不代替独立 QA；覆盖不完整 ⇒ INCONCLUSIVE | `W12-CONTRACT-FIRST-TABLE.md` §4 |

- 候选影响面（无索引派生，仅回源范围）：`specs/ontology/shapes/**`、`specs/CONTRACT_INDEX.yaml`、`generated/manifest.json` / `contract-catalog.json`（只经 make）、`adapters/semantic-jena/src/test/**`、`loops/ONTO1-unattended-longhaul/**`。

## W13 索引声明补记（开工/收工一致：`INDEX_ABSENT`）

- 索引未覆盖；W13 结论全部回源 `文件:行`，未升格为权威事实、未进 `evidence/`、未进 Gate 判定、未作 ADR 依据。

| # | 回源位置 | 确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `adapters/semantic-jena/src/main/java/com/gien/gits/adapter/jena/JenaOntologyAdapter.java:70-105`；`modules/semantic-runtime/src/main/java/com/gien/gits/semantic/OntologyPort.java:93-118` | `load()` 按内容 `sha256:16hex` 派生版本、非 schema 主语计个体、`evidence()` 输出 `individuals=N`、两类 fail-closed 失败态 | `W13-PLAN.md`、`Onto1L1AboxRuntimeLoadingTest.java` |
| 2 | `adapters/semantic-jena/src/main/java/com/gien/gits/adapter/jena/JenaSemanticRepositoryAdapter.java:20-55` | `SemanticPackage` 加载 + `ShaclValidator` 验证；`ValidationResult.reportText` 携带报告文本 | `Onto1L1AboxRuntimeLoadingTest.java` |
| 3 | `../Leibniz-KERT/specs/ontology/PROVENANCE.md:66`；授权文档 §7（Finding P5） | 运行时 A-Box 个体 0、消费链未打通即宣告权威迁入则不可执行不可验证 | `W13-RUNTIME-ABOX-TABLE.md` §2-3 |
| 4 | `apps/api/src/main/java/com/gien/gits/api/config/SemanticQueryConfig.java`；`modules/semantic-runtime/src/main/java/com/gien/gits/semantic/FailClosedSemanticQueryGuard.java:60-80` | 生产装配仍为守卫、shadow 阶段按 ID 长度给占位计数 | `W13-RUNTIME-ABOX-TABLE.md` §2 |

- 候选影响面（无索引派生，仅回源范围）：`adapters/semantic-jena/src/test/**`（新增测试）、`modules/semantic-runtime/**` / `apps/api/**`（只读）、`loops/ONTO1-unattended-longhaul/**`。

## W14 索引声明补记（开工/收工一致：`INDEX_ABSENT`）

- `make index-status` RC=0 + WARN F1/F2；索引未覆盖，W14 独立复核结论全部回源 `文件:行`，未升格为权威事实、未进 `evidence/`、未进 Gate 判定、未作 ADR 依据。

| # | 回源位置 | 确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:155-167`（§9 `:164,167`） | 独立智能体以自身身份出具判定/回执、不冒充人类；§9 不等于选项 B 生效或已批准 ADR | `W14-PLAN.md`、`W14-INDEPENDENT-DECISION.md` |
| 2 | `../Leibniz-KERT/specs/ontology/PROVENANCE.md` §4 | 生效路径需已批准 ADR、`authority_source`/`migration_status` 变更、独立 QA 与消费方钉值重钉、方向冲突裁决 | `W14-INDEPENDENT-REVIEW-REPORT.md` §3 |
| 3 | `scripts/qa_attest.py:20-56`；`scripts/loop_guard.py:144-148,255-263` | 回执仅 `ready_for_independent_qa` + 独立 actor + 仓内证据 + `loop_guard --evidence-only` PASS 可写 | `W14-independent-review-test.py`（哈希守卫） |
| 4 | `scripts/gate_injection_tests.py:799-813`；`scripts/gk_ke_semantic_consumption.py:258-287` | 覆盖不完整 ⇒ INCONCLUSIVE；消费脚本只汇总独立判定（G-1） | `W14-INDEPENDENT-REVIEW-REPORT.md` §4 |
| 5 | `loops/ONTO1-ontology-split/LOOP.yaml:18-19,55-76` | `gate_state.current` A-09 上限、`wave_unlock`/`owner_activated` BLOCKED、`agent_must_not` 原文 | `W14-INDEPENDENT-REVIEW-REPORT.md` §2 |

- 候选影响面（无索引派生，仅回源范围）：`loops/ONTO1-unattended-longhaul/evidence/W1x-*`、`memory/waves/W1x-*`、`specs/CONTRACT_INDEX.yaml` / `generated/manifest.json`（只读）、`loops/ONTO1-ontology-split/LOOP.yaml`（只读）。

## W15 索引声明补记（开工/收工一致：`INDEX_ABSENT`）

- 索引未覆盖；W15 建议页与回执候选的每条事实陈述均回源 `文件:行`，索引未升格为权威事实、未进 `evidence/`、未进 Gate 判定、未作 ADR 依据。

| # | 回源位置 | 确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `evidence/W14-INDEPENDENT-REVIEW-REPORT.md` §3/§4；`../Leibniz-KERT/specs/ontology/PROVENANCE.md` §4 | 6 项生效前置中 5 项未达成；生效路径需 ADR、合同源变更、独立 QA 与钉值重钉、四 Owner 签署、方向冲突裁决 | 建议页 §1/§3 |
| 2 | `scripts/gate_injection_tests.py:135-150,799-813`；`scripts/gk_ke_semantic_consumption.py:105-112,264-287` | INCONCLUSIVE 结构性不可解锁；G-1 只汇总不代判且需真实 LLM 配置 | 建议页 P7/P8、F-05/F-08 |
| 3 | `loops/ONTO1-ontology-split/LOOP.yaml:18-19,55-76,719`；`scripts/qa_attest.py:20-56` | A-09 上限、6 项 BLOCKED、`forbidden_now` 8 条、`agent_must_not` 5 条；回执通道前置 | 建议页 P11/P12、F-06/F-07 |
| 4 | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §1.1/§1.2/§6/§7/§9 | 授权项清单格式、回执最小字段、落盘覆盖方式、Findings 口径、独立智能体口径 | 建议页全文格式与回执候选字段 |

- 候选影响面（无索引派生，仅回源范围）：`docs/dispatch/`（新增建议页）、`loops/ONTO1-unattended-longhaul/memory/`（回执候选、波次与交接）、`evidence/W15-*`；其余权威源只读。

## W21 收口索引声明（20261216T152805Z）

- `INDEX_ABSENT`：`make index-status` RC=0 + WARN F1（`.ua/knowledge-graph.json` 缺失）/ F2（无 `kertCommit`）；本批次全部结论按 L4 回源到 `文件:行`，未使用 DERIVED 派生视图作为事实或 Gate 判定依据，`.ua/` 未入库。
- 回源结论已落盘：`EVIDENCE.md` W16~W21 段、`SHARED_MEMORY.md` W16~W21 段、`NEXT_SESSION.md` W20/W21 段、`memory/BLOCKED.md` W21 段、`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §10、`evidence/W21-FINAL-INDEPENDENT-REVIEW.md`。
- 授权后受影响范围（回源）：`specs/CONTRACT_INDEX.yaml`（4 条 `authority_source` / 4 条 `migration_status` / ABOX note）、`generated/contract-catalog.json`（仅经 make）、`docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md`、`../Leibniz-KERT/specs/ontology/OWNER-AUTHORIZATION-LANDING.md`、`l1-abox-authority/LANDING.md`、`loops/ONTO1-unattended-longhaul/{memory,evidence}` 与各波次载体表；KERT 45 份只读副本、`MANIFEST.json`、`PROVENANCE.md` 原文未改。

## W22 索引声明（20261216T153702Z，开工/收工一致：`INDEX_ABSENT`）

- `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）：本批次全部结论按 L4 回源到 `文件:行`，未使用 DERIVED 派生视图作为事实或 Gate 判定依据，`.ua/` 未入库、未写入 `evidence/` 判定链。

| # | 回源位置 | 确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `loops/ONTO1-ontology-split/LOOP.yaml:53-60,67-75,719`；`docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md:62,77` | F-06 = 四 Owner 分域激活签署 + `owner_activated` 解锁 + `wave_unlock` 逐项点名；6 项 BLOCKED、`agent_must_not` 五条、四域 `exit_criteria.owner` | 建议页 §1/§2.1/§2.2 |
| 2 | `../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77`；`memory/authorization-receipt.FINAL-TARGET.json.conditions[0]` | D4 四项解锁前置；§9 点名覆盖为独立智能体判定记录但「不等于人类签署页」 | 建议页 §2.1/§3 路线 ②、回执候选 `conditions[]` |
| 3 | `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:133`；`docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md:10,26,46` | V1~V9 实际闭环**状态不清**：一处写「受理判定未执行」，一处写「综合 `ACCEPTED`（受理判定）」且明确不是 Gate 结论/签署/`QA_PASS` | 建议页 §2.3、回执候选 `conditions[0].releaseCondition` |
| 4 | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:155-172,181`；`:40-44` | §9 独立智能体口径与落盘覆盖方式；回执最小字段与不接受的授权形式；§10 授权范围 F-06 `DEFERRED` | 建议页 §3/§6/§6.1、回执候选字段结构 |
| 5 | `loops/ONTO1-unattended-longhaul/evidence/W21-CLOSURE-REGISTRATION.md:10-35`；`W21-FINAL-INDEPENDENT-REVIEW.md` | 授权范围内生效侧已落盘、F-06 边界未解锁、`FINAL_REVIEW_VERDICT` 终态口径 | 建议页 §1/§2.4、`SHARED_MEMORY.md` W22 段 |

- 候选影响面（无索引派生，仅回源范围）：`docs/dispatch/`（新增建议页）、`loops/ONTO1-unattended-longhaul/{memory,memory/waves,evidence}`（回执候选、PLAN/测试、红绿与命令证据、交接/证据/索引依据追加）；`STATE.json` / `ROLE_BOARD.yaml` / `LOOP.yaml` / `specs/` / `generated/` / 既有回执 / KERT 侧只读副本**未改**。
- 回源结论已落盘：`EVIDENCE.md` W22 段、`SHARED_MEMORY.md` W22 段、`NEXT_SESSION.md` W22 段、`memory/BLOCKED.md` W22 段、`memory/ORCHESTRATOR.md` Tick 23、建议页 §9 回源索引。

## W23 索引声明（20261216T154320Z，开工/收工一致：`INDEX_ABSENT`）

- `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）：本批次按 L4 全部回源到 `文件:行`，未使用 DERIVED 派生视图作为事实或 Gate 判定依据，`.ua/` 未入库。

| # | 回源位置 | 确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:2,9,29,131,133` | 记录类型 `OWNER_REVIEW`、四席同一自然人（不声称独立性成立）、签署表由秘书处代填、`PASS_WITH_REQUIRED_CHANGES` + 1a 条件、V1~V9 受理判定未执行 | 登记载体 §3 GAP-2/GAP-3；缺口复核 §1/§2 |
| 2 | `loops/ONTO1-ontology-split/evidence/review-submission-verdict.json`；`docs/governance/ONTO1-三方评审召集规则-DRAFT.md:134` | 机读载体仅 `signers=["邵钟飞"]`；`APPROVE_WITH_CONDITIONS` 条件未全关不得计为通过 | 缺口复核 GAP-2；W23 波次不变式 |
| 3 | `docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md:10,26,46`；`../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77` | 受理 `ACCEPTED` 不是 Gate 结论/签署/`QA_PASS`、不构成 Wave 0 解锁；D4 四项前置才重新讨论解锁 | 登记载体 §3；缺口复核 §2 对照表 |
| 4 | `docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md` §5/§6.1/§7 | 7 项逐项点名模板、空白授权不接受、步骤 2/3 需逐项点名值 | 登记载体 §2；`NEXT_SESSION.md` W23 段 |
| 5 | `memory/authorization-receipt.FINAL-TARGET.json.artifacts[1]`；实测 `c091ed3b…4e` | 授权文档哈希已登记在正式回执，追加新段会致权威制品哈希漂移 ⇒ 改用独立登记载体 | 登记载体 §4；`W23-PLAN.md` 落盘载体选择 |

- 候选影响面（无索引派生，仅回源范围）：`docs/dispatch/`（新增登记载体）、`loops/ONTO1-unattended-longhaul/{evidence,memory,memory/waves}`（缺口复核、候选回执字段、PLAN/测试、红绿与命令证据、交接/证据/阻塞/索引依据追加）；`loops/ONTO1-ontology-split/LOOP.yaml`、`specs/`、`generated/`、授权文档、冻结包 14、归档签署件、`STATE.json`、`ROLE_BOARD.yaml`、既有正式回执**未改**（哈希级不变式已由 W23 波次测试覆盖）。
- 回源结论已落盘：`EVIDENCE.md` W23 段、`SHARED_MEMORY.md` W23 段、`NEXT_SESSION.md` W23 段、`memory/BLOCKED.md` W23 段、`memory/ORCHESTRATOR.md` Tick 24、登记载体 §6 回源索引、缺口复核 §1/§2。

## W24 索引声明（20261216T155106Z，开工/收工一致：`INDEX_ABSENT`）

- `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）：本批次按 L4 全部回源到 `文件:行`，未使用 DERIVED 派生视图作为事实或 Gate 判定依据，`.ua/` 未入库。

| # | 回源位置 | 确认的事实 | 落地位置 |
|---|---|---|---|
| 1 | `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:9,131` | 签署表五行「已按 Owner 点名授权由秘书处代填（姓名/签字『邵钟飞』、日期 2026-12-16，均为 Owner 指定值）」；记录类型 `OWNER_REVIEW`、四席同一自然人 | 二次登记载体 §1.1；`authorization-receipt.F-06.json.signatureTranscription` |
| 2 | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:155-172`；`:181`（§10 红线） | §9 独立智能体不填人类姓名口径；§10「不填 `signedBy`/`signedAt`」 | 二次登记载体 §1.1 覆盖对象/限界 |
| 3 | `docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md` §5/§6.1/§7 | 7 项点名模板、空白授权不接受、步骤 2/3 需逐项点名值 | 二次登记载体 §2 GAP-1；`NEXT_SESSION.md` W24 段 |
| 4 | `loops/ONTO1-ontology-split/memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:30-45`；归档件 `:29,31,95,105-111,133`；`docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md:10,26,46` | V1~V9 文本判据与在册实测；受理 `ACCEPTED` 不是 Gate 结论/签署/`QA_PASS`、不构成 Wave 0 解锁；V1~V9 实际闭环状态不清 | `evidence/W24-F06-V1-V9-ITEMIZED-REVIEW.md` §1 |
| 5 | `memory/authorization-receipt.FINAL-TARGET.json.granted_scope_detail.F-08`；`scripts/gate_injection_tests.py:799-813`；`scripts/gk_ke_semantic_consumption.py:264-287` | F-08「如实披露、不计入生效判据」；INCONCLUSIVE 结构性不可解锁、G-1 需真实 LLM 观测且独立执行者重判 | 逐项核对 §2；正式授权回执 `blockingMissing[3]` |

- 候选影响面（无索引派生，仅回源范围）：`docs/dispatch/`（新增二次登记载体）、`loops/ONTO1-unattended-longhaul/{memory,memory/waves,evidence}`（正式授权回执、PLAN/测试、逐项核对、红绿与命令证据、交接/证据/阻塞/索引依据追加）；授权文档、`LOOP.yaml`、`FINAL-TARGET` 正式回执、F-06 候选回执、冻结包 14、归档签署件、`STATE.json`、`ROLE_BOARD.yaml`、`specs/`、`generated/` **未改**（哈希级不变式由 W24 波次测试覆盖）。
- 回源结论已落盘：`EVIDENCE.md` W24 段、`SHARED_MEMORY.md` W24 段、`NEXT_SESSION.md` W24 段、`memory/BLOCKED.md` W24 段、`memory/ORCHESTRATOR.md` Tick 25、二次登记载体 §6 回源索引、逐项核对 §1/§2。
