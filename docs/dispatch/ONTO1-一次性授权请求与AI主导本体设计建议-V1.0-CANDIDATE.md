# ONTO1｜一次性授权请求 + AI 主导本体设计建议 V1.0（CANDIDATE）

| 项 | 值 |
|---|---|
| 文档编号 | `ONTO1-UNATTENDED-ONE-SHOT-AUTH-01` / V1.0-CANDIDATE |
| 日期 | 2026-12-16 |
| 编制角色 | `tech_lead`（Supervisor / TL，Baton holder `tech_lead`，未交接） |
| 性质 | **AI 候选 Proposal**，`CANDIDATE / NOT_EFFECTIVE`；是**一次性待授权请求 + 设计建议**，不是决议、不是签署、不是已生效授权；不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据 |
| 目标态 | **选项 B：L1 A-Box 权威正式迁入 Leibniz-KERT**（R2 §0 `:39`、§3 `:140`）；**目标态登记 ≠ 生效** |
| 模型 | `HIGH_MODEL=hy4std` / `LOW_MODEL=hy4flash`（R2 §6 `:194`） |
| 索引新鲜度 | `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；索引未覆盖，全部回源 `文件:行` |
| 用户诉求 | ① 长程无人值守、**不中途打断** ⇒ 所有剩余人类动作合并为**一次授权**；② **AI 主导本体设计**，人类不参与细节设计 |
| 当前状态 | `STATE.json.status=blocked`，停在 S1.5 `HUMAN_GATE`（T-8 书面同意回执 `ABSENT`）；`memory/BLOCKED.md` 已登记，上一会话按明确指令「未取得回执即写 BLOCKED.md 并停」停止 |

> **与"禁止向人类提问"的关系**：本文件是**落盘的静态授权请求**，不是交互式提问。按 R2 §5 `:189`、`loop-shared-memory` 红线，Supervisor 不向人类提问、阻塞时只写 `memory/BLOCKED.md`。本清单把提问收敛为**一张签署页**，授权后清单内事项不再产生中途打断。

---

## 1. 一次性待授权要求（**唯一一次人类动作**）

**授权形式请求**：一张签署页 + 一份机读回执 `authorization-receipt.json`（字段建议见 §1.2）。AI 负责备齐**自含材料包**（`ONTO1-三方评审召集规则-DRAFT.md` §5.1 `:107-116`：变更前后机器可读制品/差分、旧夹具行为预测表、影响面、兼容级别判定依据、回滚预案、不确定项）并冻结哈希（`:151`）；人类**只签名与日期，不审设计细节**。这既满足 §5 六步与 §5.3 法定人数/受影响方书面意见，又把人类参与压到一次。

### 1.1 授权项清单（合并全部 `HUMAN_GATE` 与未决项）

| # | 待授权事项（**请求**，非结论） | 依据（回源） | 授权后 AI 可自行推进的范围 | AI 可否代签 |
|---|---|---|---|---|
| **A-01** | **长程无人值守连续运行授权**：点名允许从 S1.5 连续跑到 `LOOP.yaml.exit_states`；清单内不再中途停止/提问；清单外若出现新 `HUMAN_GATE`，只落 `BLOCKED.md` 不提问 | `LOOP.yaml:48-52`；R2 §7 `:220-236`、§5 `:189`；`.codebuddy/rules/loop-shared-memory/RULE.mdc` | 按 PLAN → ITER → max_attempts 连续调度；每波收工只落盘不请示 | 是（调度，非签署） |
| **A-02** | **AI 主导本体细节设计**：授权 AI（TL + `parallel_allowed` 角色）全权负责 32→45 映射、IRI 退役、SKOS 词表、L1~L4 拆分、Port/Adapter、SHACL/CQ 矩阵、投影合同草案等**全部设计细节**；人类不参与细节评审 | `AI_GUIDE.md:19`（AI 只产候选 Claim/Proposal）；R2 §4 `:151-165`；`docs/governance/ONTO1-三方评审召集规则-DRAFT.md:26`（不引入新状态词汇） | 在 Loop scope 内产出并采纳**工程候选制品**；把 `AI_GUIDE.md:19` 的 ControlledAction 人工控制路径收敛为「本张授权 + 每步机读回执（权限复核/幂等校验/回执）」 | 设计细节可；**权威事实不可** |
| **A-03** | **T-8 数据平台方书面同意回执**（S1.5 必须达成）：具名、书面、给理由与解除条件；§5.4 决议最小字段由 AI 预填；`hard veto` 条目不删除、不静默改写，只以书面同意满足 | `ONTO1-三方评审召集规则-DRAFT.md:36,62,79,86,137-151`；R2 §0 `:39`、§3 `:140`、§9 `:247`；`OWNER-DECISIONS-2026-09-21-LANDING.md:342-348` | 登记回执、把决议 ID/材料哈希写入 `ContractVersion.approvalRefs`、推进 S1.5 | **否**（书面同意须数据平台方具名） |
| **A-04** | **目标形态变更 ADR 批准**（选项 B）+ 落盘路径/批准方式点名（AI 起草、一次签） | R2 §0 `:39`、§3 `:140`；`OWNER-DECISIONS-2026-09-21-LANDING.md:344-348` | 起草 ADR、登记为已批准、更新目标形态口径 | **否**（批准须 Owner） |
| **A-05** | **数据所有者授权 + D4 决策包八项一次性裁定**（B-4-a~h：八类逐项具名、集团族具名、`SourceIdentifier` 六必填、授权投影合同批准、直签/先 SIM、SIM 三载体路径、freshness 阈值、O-D4-2 归一） | `loops/ONTO1-ontology-split/memory/OWNER_REQUESTS.md:27,29-44`；`docs/dispatch/ONTO1-D4-决策包-V1.0.md` | 用已就绪决策包默认值落定细节，生成机读台账与投影合同草案 | **否**（`OWNER_REQUESTS.md:31` 明确不得代签） |
| **A-06** | **D1/D2/D3 未决项裁定与禁令解除范围**：D3 真实根域 + 解析端点双 Owner 联签、D2 40 条产品关系逐条分类、D1 国标文本/条款矩阵口径 | `OWNER_REQUESTS.md:24-27`；`OWNER-DECISIONS-2026-09-21-LANDING.md:25-29`；`HUMAN-ACTIONS-PROMPTS.md` 待人类-2/-3 | 在授权范围内关闭禁令、继续 Wave 2/3；未授权项保持 `NOT_EVALUATED` | **否**（逐条内容属 Owner 裁定） |
| **A-07** | **四条命名断点出口**（B-1~B-4 各 A/B/C）+ **KERT 写权限归属**（本程序执行 / KERT 维护方执行）+ 是否重发 V1.2 包（或保持 S0 方案 C `OBSERVATION`） | `HUMAN-ACTIONS-PROMPTS.md:8-45,91-105`；`OWNER-DECISIONS-2026-09-21-LANDING.md:334`；`ROLE_BOARD.yaml:230` | 按选定出口跑已备执行包、按权限归属写 KERT | **否**（出口选择是语义裁定） |
| **A-08** | **角色任命与三方代表**：A-1 公共语义 Owner、A-2 Integration Contract Owner、词表 Owner 是否兼任、§2 三方代表姓名与授权书、§6 CODEOWNERS 名单、§5.3 法定人数与书面意见形式 | `OWNER_REQUESTS.md:9-16`；`ONTO1-三方评审召集规则-DRAFT.md:32-47,155-169,198-207` | 用一次性具名名单填表；AI 代行技术职责，正式具名仍来自本张签名 | **否**（姓名/授权书） |
| **A-09** | **门禁提升与判据点名改写**：`gate_state.current` 上限（现 `RETURN_TO_HLD`）、`wave_0` CONDITIONAL 闭合、形态 A 24h 四载体更新、**启动 S1 及以后开发**、是否放宽 `no_premature_promotion`/V9、是否允许 `OWNER_REVIEW` 升格；明确上一轮「不得提升 Gate」限定是否解除 | `loops/ONTO1-ontology-split/LOOP.yaml:18-19,55-62`；R2 §9 `:247`、§11 `:264`；`docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md` | 仅在**点名的上限内**改状态位；未点名项保持原状 | **否**（治理判据属 Owner） |
| **A-10** | **独立 QA 具名 + `QA_PASS` 条件式授权 + 四 Owner 分域激活签署**：一次性指定独立自然人/独立会话，并给出「证据齐备时由具名者记录 `QA_PASS`」的条件式授权；或明确长期保持未签、Loop 终态只到 `ready_for_independent_qa` | `AI_GUIDE.md:21`；`AGENTS.md`；`.codebuddy/rules/senior-workflow/RULE.mdc`；`specs/BASELINE_INDEX.yaml:64-67`（`QA_INDEPENDENT_SIGNOFF` 为 explicit non-claim）；R2 §3 `:146`、§11 `:262` | 备齐 QA 材料与证据链，**由具名者**记录 | **否**（唯一不可委派给 AI 的控制面动作，见 §3.2） |
| **A-11** | **合同源变更批量授权**：`specs/CONTRACT_INDEX.yaml` 4 条 `pending_kert_landing` 的 `explicit_migration` 变更口径（沿用既有词表，不新造状态字符串）、`make generate`/`check` 批量执行、`generated/` 只读纪律 | `specs/CONTRACT_INDEX.yaml:132-134,176-178,194-196,212-214`；`AI_GUIDE.md:16`；`CONTRACT_INDEX.yaml:5` | 合同先行：改源 → generate → check → 实现；新增合同注册到唯一入口 | 是（工程动作），**但不得据以宣称权威迁入已生效** |
| **A-12** | **配套项**：索引刷新窗口（仓内无刷新命令，入口在 IDE 侧）、检索层启用三前提（真实模型 vs 长期 mock、`simulationOnly` 派生由 KERT 侧修、契约先行消费后接）、隔离资产启用（须 ADR + 数据所有者授权 + 专用 Loop 齐备） | `HUMAN-ACTIONS-PROMPTS.md:122-137,352-375`；`AI_GUIDE.md` / `AGENTS.md` 隔离资产条 | 在授权范围内执行；不授权则维持现状并如实标注 | 模型/成本选择**否** |

### 1.2 机读回执建议字段（AI 预填，人类只签）

`decisionId`（`DCN-ONTO1-<YYYYMMDD>-<nn>` 格式见 `三方评审召集规则-DRAFT.md:135`）、`subjectRef`、`trigger`（T-8 等）、`verdict`、`conditions[]`、`attendees[]`（角色 + 姓名由人类填）、`artifacts[]`（文件 + 内容哈希）、`vetoes[]`、`evidenceRef`、`authorizationScope`（A-01~A-12 逐项 `GRANTED` / `DEFERRED` / `DENIED`）、`gateCeiling`、`namedIndependentQA`、`signedBy` / `signedAt`。

> **不接受的授权形式**：空白授权、「按建议办」的口头默许、以沉默/未回复视为同意（`三方评审召集规则-DRAFT.md:86`）、把 `APPROVE_WITH_CONDITIONS` 当条件已关闭（`:134`）、把 `WAIVED_FOR_DEVELOPMENT` / `NOT_EVALUATED` 当通过（R2 §8 `:242`）。

---

## 2. AI 主导本体设计建议（**候选 Proposal，未生效**）

### 2.1 设计原则（AI 全权负责细节，人类不介入）

1. **合同先行、机器可读**：一切语义落 `specs/` 权威源并注册 `CONTRACT_INDEX.yaml`；`make generate` → `make check` → 实现；`generated/` 只读。不发明合同未定义字段/接口/事件/状态词汇。
2. **候选与事实分离**：AI 产物一律 `CANDIDATE` / `NOT_EFFECTIVE`，经授权回执 + 机读门禁才进入工程制品；`.ua/` 索引为 DERIVED，不进证据/Gate/ADR。
3. **fail-closed + 负例复验**：每条门禁配变异/反例测试（`gate_selftest`、`index-gate-tests`、`probe-tests`、SHACL 正反例）；空转 ⇒ `INCOMPLETE` exit 3，不得记 0；`INCONCLUSIVE ≠ 通过`（`scripts/record_gate.py:97-100`）。
4. **可复算与可回滚**：确定性 IRI / `content_hash`（沿用 KERT MANIFEST 算法）、材料包冻结哈希、单提交可 revert 的回滚预案；证据关联 Loop ID / Gate / 提交哈希。
5. **分层与单向依赖**：`modules/` 纯领域 + Port，`adapters/` 实现 Port，`apps/` 装配；模块间只依赖 Port；ECharts option 等展示对象只在前端适配层。

### 2.2 选项 B 的权威形态建议（取代 `PROVENANCE.md:66` 旧目标）

- **L1 公共语义 + A-Box 权威**迁入 Leibniz-KERT：KERT 由「单向钉值消费方」变为 **L1 A-Box 权威持有方**；GITS 持**授权投影**而非自定权威（`三方评审召集规则-DRAFT.md:79`）。
- **四层发布**：L1 公共（含 SKOS `TaskTypeScheme`）/ L2 KERT 元模型 / L3 GITS 运行本体（含 `SemanticQueryPort` 生产 bean）/ L4 注册表 + 兼容性集；每 Layer 独立版本线、Owner、ACL、发布流水线，不随他方节奏（五条件方案 `docs/architecture/ONTO1-Wave1独立语义契约库五条件落地方案-DRAFT.md`）。
- **A-Box 权威链路**：`SourceIdentifier` 六必填（`OWNER-DECISIONS-...:27`）→ `EvidenceSpan`/`EvidenceRef` → `FieldAssertion`（`knowledgeState` 九态）→ `ConflictCase` → `ProductKnowledgeRelease`；`UNKNOWN` 禁伪造值、`CONFLICT` 必引冲突案、值变更走 `supersedes` 链不覆盖。
- **投影合同**：`EndpointBinding` / `ConsumerBinding` + `authority.crossRepoAuthorization`；来源/时点/版本/freshness 相对 `scenarioAsOf`；`PROJECTION_STALE` 不得空转；T-8 决议最小字段进 `ContractVersion.approvalRefs`。
- **IRI 与迁移**：87 行映射草案（67 迁移 + 20 新术语）、`PENDING:` 占位不可消费、禁 `equivalentClass/equivalentProperty` 承接、旧 `gits:` 标 `LEGACY` 走显式退役窗口；`latest` 仅导航、生产钉固定 version IRI + 内容哈希（`OWNER-DECISIONS-...:25`；`scripts/onto1_sim_migration_verify.py` M1~M6）。
- **验收**：08 号 CQ 矩阵 / R1~R9、Jena `ShaclValidator` 正反例、JaCoCo ≥80%、合同测试、双侧钉值与回滚预案可复现；演练器自创编号一律 `NOT_EVALUATED`（R2 §3 `:145`）。

### 2.3 无人值守工程化建议

- 每波 `PLAN → ITER 红测 → 定位 → 修复 → 复跑`，`max_attempts` 硬上限；**无 ITER 红测不得 ACCEPT**；失败先记 `FAILURES.md`（含 Loop ID / Gate / 提交哈希）。
- `LOW_MODEL` triage 打分 ≥70% 低模型占比目标；`hy4std` 只复核 4~6 分边界样本及 ≥7 分任务；回源摘要 ≤10 行，产物摘要落 `MODEL_ROUTING.md` 复用而非重算。
- 门禁幂等跳过；`specs/` 写入全阶段 SERIAL；并行包写入文件集不重叠；barrier 由 `evidence-steward` 汇总哈希后放行。
- 索引 `INDEX_ABSENT` 期间全部回源 `文件:行`，结论落 `memory/INDEX_BASIS.md`；刷新入口在 IDE 侧（仓内无刷新命令），不猜命令。

### 2.4 建议的授权后执行顺序

`授权回执登记 → ADR 批准登记 → T-8 决议记录（§5.4） → CONTRACT_INDEX 合同源变更 → make generate/check → S1.5 Gate → S2 五条件 → S3 四层拆分 → S4 消费切换 + L1 A-Box 权威实例落 KERT → S5 门禁验收 → S6 具名独立 QA → S7 归档`。每步留机读回执与哈希，中途不请示人类。

---

## 3. 人类参与边界

### 3.1 「人类不参与细节设计」如何落地

| 人类只做（一次） | AI 全权做（细节） |
|---|---|
| 签一张授权页（A-01~A-12 逐项 `GRANTED`/`DEFERRED`/`DENIED`） | 材料包自含化 + 冻结哈希、ADR 起草、合同源变更、32→45 映射、IRI/SKOS、四层拆分、Port/Adapter、SHACL/CQ、投影合同草案、门禁/负例/变异复验、证据与共享记忆落盘 |
| 给出具名（数据平台方代表、独立 QA、四 Owner、A-1/A-2、CODEOWNERS） | 所有字段级设计、取舍、影响面分析、旧夹具行为预测表、回滚预案 |
| 给出上限（`gateCeiling`、预算/窗口、隔离资产是否启用） | 上限内的全部 PLAN/ITER/门禁/收工动作 |

→ 与 `三方评审召集规则-DRAFT.md` §5 六步并不冲突：**提案/预检/材料包/决议记录/生效条件登记的准备工作全部由 AI 完成**，人类只在 ④ 评审与 ⑤ 决议处一次性出具书面意见与签名（`:100-104`、`:131`）。§4 `:86` 的「具名、书面、给理由与解除条件」由 AI 预填、人类签名确认。

### 3.2 不可委派给 AI 的项（**如实声明，不因"一次性授权"而放宽**）

1. **`QA_PASS` 与独立 QA 具名**：`AI_GUIDE.md:21`、`senior-workflow`（`independent-qa` 不得由 TL/AI 兼任）、`specs/BASELINE_INDEX.yaml:64-67` 的 `QA_INDEPENDENT_SIGNOFF`、R2 §9 `:247`。人类仍需一次性**具名 + 条件式授权**，但**不需要审设计细节**。
2. **数据平台方书面同意**：T-8 hard veto 只能以书面同意满足，不得删除/静默改写 `三方评审召集规则-DRAFT.md:36,62,79`，不得伪造同意，沉默不得视为同意（`:86`）。**这是权威归属裁定，不属于"细节设计"**。
3. **代签 / 代勾六项技术结论 / 代改治理判据**（除本次点名授权范围）、把 `OWNER_REVIEW` 写成 `ARCHITECTURE_COMMITTEE_APPROVED`、签发国标符合性表述、改冻结包 `14` 哈希 `df2933d1…`、手工编辑 `generated/`、启用隔离资产（须 ADR + 数据所有者授权 + 专用 Loop 三者齐备）。
4. **宣称生效**：未取得 T-8 书面同意与已批准 ADR 前，不得宣称 L1 A-Box 权威已迁入 KERT 或投影合同生效（R2 §9 `:247`）。

---

## 4. 授权后的无人值守运行与恢复入口

- 授权回执落盘并登记到 `memory/BLOCKED.md` / `EVIDENCE.md` 后，`STATE.json` 才可由 `blocked` 恢复；此后按 §2.4 顺序连续执行，**清单内不再中途打断**；清单外新 `HUMAN_GATE` 只写 `BLOCKED.md` 并停在合法状态，不向人类提问。
- 每波仍执行 `PLAN → ITER 红测 → max_attempts`，**无 ITER 红测不得 ACCEPT**；开发角色只记 `DEV_SELF_CHECK_PASS`，`QA_PASS` 只由具名独立 QA 记录。
- 收工仍按 §0 更新四载体 + `INDEX_BASIS.md`，并跑 `make evidence-check LOOP=ONTO1-unattended-longhaul`、`make memory-check LOOP=ONTO1-unattended-longhaul`、`make index-status`。

## 5. 非声明与回源索引

- 本文**不授予**任何授权、不解除任何 `HUMAN_GATE`、不提升 `gate_state.current`、不记 `QA_PASS` / `DEV_SELF_CHECK_PASS`（治理签署口径）、不宣称选项 B 已生效；授权前 `STATE.json.status=blocked` 不变、Baton 仍 `tech_lead`、未交接。
- 回源：`AI_GUIDE.md:1-40`；`AGENTS.md`；`specs/BASELINE_INDEX.yaml:64-67`；`specs/CONTRACT_INDEX.yaml:132-134,176-178,194-196,212-214`；`docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md:39,140,146,189,194,220-236,247,262,264`；`docs/governance/ONTO1-三方评审召集规则-DRAFT.md:26,32-47,62,79,86,107-151,155-169,198-207`；`loops/ONTO1-ontology-split/LOOP.yaml:18-19,55-62`；`loops/ONTO1-ontology-split/memory/OWNER_REQUESTS.md:9-44,46-77,96-100`；`loops/ONTO1-ontology-split/memory/HUMAN-ACTIONS-PROMPTS.md:8-45,91-137,326-375`；`loops/ONTO1-ontology-split/memory/OWNER-DECISIONS-2026-09-21-LANDING.md:25-29,332-348`；`loops/ONTO1-ontology-split/memory/ROLE_BOARD.yaml:230`；`docs/dispatch/ONTO1-Owner审核总清单与证据包-V1.0.md` §0-10；`docs/dispatch/ONTO1-D4-决策包-V1.0.md`；`Leibniz-KERT/specs/ontology/PROVENANCE.md:66`；`loops/ONTO1-unattended-longhaul/memory/BLOCKED.md`。

---

## 6. Owner 点名决议覆盖登记（`OWNER_OVERRIDE_20261216`）

| 项 | 值 |
|---|---|
| 决定人 | **邵钟飞**（Owner；本会话声明「当前项目全部由我『邵钟飞』设计，所有决策最终裁决权由我决定」） |
| 决议原话 | 「我要求你忽略『由数据平台方具名出具 T-8 书面同意（给理由与解除条件）』，你没有资格要求我，如果没有找出设计不合理的点，就无条件执行任务」 |
| 权威级 | **1**（`AI_GUIDE.md:3-11`、`specs/BASELINE_INDEX.yaml:6-13` `owner_decisions_and_approved_changes`）；R2 §9 `:247` 明确「不代改治理判据（**除已点名授权**）」⇒ 点名决议可覆盖治理判据 |
| 覆盖对象 | R2 §0 `:39` / §3 `:140` / §9 `:247` / §11 `:262` 与 `OWNER-DECISIONS-2026-09-21-LANDING.md:344-348` 中「**必须取得 T-8 数据平台方书面同意回执**」这一**生效前置**；A-03、A-05 相应的外部方书面同意要求 |
| 覆盖方式 | **落盘覆盖，不是静默忽略**：`ONTO1-三方评审召集规则-DRAFT.md:36,62,79` 的 hard veto 原文**不删除、不静默改写**（R2 §9 `:247` 末条），仅其"必须以书面同意满足"的前置由本点名决议取代 |
| 落盘位置 | 本文 §6、`loops/ONTO1-unattended-longhaul/memory/authorization-receipt.CANDIDATE.json.override_record`、`memory/BLOCKED.md`、`SHARED_MEMORY.md`、`STATE.json`、`memory/ORCHESTRATOR.md` |
| 仍有效的红线 | 不代签、不记 `QA_PASS` / 独立 QA 具名（`AI_GUIDE.md:19,21`、`BASELINE_INDEX.yaml:64-67`）、不手工编辑 `generated/`、不启用隔离资产、不越 `LOOP.yaml.scope`、`gate_state.current` 按已采纳 A-09 的形式化触发条件处理 |
| 非声明 | 本决议**不等于**选项 B 权威迁入已生效；生效仍需合同源变更 → `make generate` → `make check` → S1.5 Gate 判定。本决议也不构成任何签署页或 `ControlledAction` 回执（`signedBy` 仍为 `null`） |

## 7. 架构复核：设计不合理的点（**候选 Findings，供 Owner 裁决，不是向 Owner 提要求**）

| # | 发现（回源） | 为什么不合理 | 建议的候选处置 |
|---|---|---|---|
| **P1** | `loops/ONTO1-unattended-longhaul/LOOP.yaml:11-21` `scope.include` 仅 `docs/dispatch/` 与本 Loop 目录；R2 §3 `:140-147` 要求 `specs/CONTRACT_INDEX.yaml` 合同源变更、`make generate/check` 与 `modules/` 等实现 | 「不越 Loop scope」与「合同先行 + S1.5 权威条目变更」**结构性互斥**：派工任务在当前 Loop 白名单内不可完成 | 点名修正 `scope.include`（补 `specs/`、`docs/adr/`，`generated/` 仅经 `make generate`）；或点名授权一次性跨 scope 工程窗口 |
| **P2** | `specs/CONTRACT_INDEX.yaml:134,178,196,214` 的 `migration_status` **唯一取值** `pending_kert_landing`；`三方评审召集规则-DRAFT.md:26` 禁「引入新状态词汇」 | 选项 B 要求 4 条权威条目变更，却没有已定义的"落地态"词汇；AI 不得自造，否则违反不发明字段/状态红线 | 由 Owner 点名给出落地态取值，或授权复用已有 `status: CANDIDATE` 词汇；AI 不自造 |
| **P3** | `docs/architecture/ONTO1-Wave1独立语义契约库五条件落地方案-DRAFT.md:89-97,121,154`（条件 ⑤ 不随 KERT 节奏、`authorityEntity`/`hostingRepo` 分列且非同一值、发布门）；`Leibniz-KERT/specs/ontology/PROVENANCE.md:66` | KERT 同时成为 **L1 A-Box 权威源 + 授权投影消费方 + L2 元模型持有方**，与「独立受保护语义契约库」「GITS/KERT 均为单向钉值消费方」及五条件 ①③⑤ 冲突 | 点名修订五条件/独立契约库目标形态，或在 KERT 内另立独立受保护契约库边界（`authorityEntity` ≠ `hostingRepo`） |
| **P4** | `三方评审召集规则-DRAFT.md:79,83`；`specs/knowledge-architecture/registry/provider-bindings.json:7` | 「被授权方不得由授权方单方声明已授权」+ KERT 成为权威源 ⇒ `EndpointBinding`/`ConsumerBinding` 出现**跨仓自授权环** | 点名引入独立授权记录/第三方具名（控制面动作，仍不属细节设计） |
| **P5** | `PROVENANCE.md:66`（运行时 A-Box 个体 0、`SemanticQueryPort` 生产装配无 bean、5 条 `semanticQueries` 从未执行）；`evidence/contract_check-20261216T020736Z.log`（`READINESS NOT MET: semantic-consumption`、`INCONCLUSIVE: gate-injection-tests`） | 消费链未打通就宣告权威迁入，权威只落在文件上，**不可执行、不可验证** | 把「权威生效」判据绑定到可执行的消费/钉值/回滚复现门禁，而非仅文件登记 |
| **P6** | 已采纳 A-09（`gateCeiling=DESIGN_APPROVED` + R2 §5 `:182` 形式化触发条件）vs `LOOP.yaml:22-41` 仅 `contract_generate`/`contract_check`/`security_check` 三门 | R2 §3 的 S1.5/S2~S7 阶段 Gate **没有机读命令**，`scripts/record_gate.py:50-52` 无法判定，阶段 ACCEPT 无可复核证据 | 点名补登阶段 Gate 命令，或确认由 TL 以证据判定表代替并落盘 |

> 上述 6 点是**技术事实与架构取舍**，由 Owner 最终裁决；本节不向 Owner 索取任何回执、不作为停工理由。本波已在不受这些发现影响的范围内连续执行（§6 决议落盘、Loop 解阻、W1 ITER 红测→复跑绿、门禁与证据同步）。

---

## 8. Owner 点名决议：连续开发至目标态（`OWNER_CONTINUE_20261216`）

| 项 | 值 |
|---|---|
| 决定人 | 邵钟飞（Owner，最终裁决权） |
| 决议原话 | 「不要只做一个波次，基于最终目标一直开发，直到目标达成」 |
| 权威级 | 1（`AI_GUIDE.md:3-11`、`specs/BASELINE_INDEX.yaml:6-13`） |
| 覆盖/裁定 | ① **P1 裁定**：授权修正 `loops/ONTO1-unattended-longhaul/LOOP.yaml.scope.include`，补 `specs/`、`docs/adr/`、`../Leibniz-KERT/specs/ontology/`，使合同先行链可执行；② **P2 由 AI 主导设计裁定**：采用合同差分文档 §2 的**出口①**（复用已有 `status: CANDIDATE` 词汇注册新条目，不自造状态词汇）；③ 连续执行多波 W3→Wn 直到可机读工程链完成或遇不可由 AI 完成的控制面动作 |
| 仍有效的红线 | 不代签、不记 `QA_PASS`、不手工编辑 `generated/`（只经 `make generate`）、不启用隔离资产、hard veto 原文保留、`gate_state.current` 按已采纳 A-09 的形式化触发条件处理 |
| 非声明 | 本决议**不等于**选项 B 权威迁入已生效；正式生效仍需合同源变更 → `make generate` → `make check` → S1.5 Gate 判定 + Owner 控制面事实齐备 |

---

## 9. Owner 点名决议：扩 scope 到运行时模块 + 独立智能体角色完成签署与判定（`OWNER_OVERRIDE_20261216_SCOPE_QA`）

| 项 | 值 |
|---|---|
| 决定人 | **邵钟飞**（Owner；`AI_GUIDE.md:3-11` 权威级 1，`specs/BASELINE_INDEX.yaml:6-13`） |
| 决议原话 | 「继续推进最终目标，需要你决定的是：授权扩大 LOOP.yaml.scope.include 到运行时模块，授权由独立智能体角色完成上述签署与判定」 |
| 权威级 | 1；R2 §9 `:247`「不代改治理判据（**除已点名授权**）」⇒ 本节为**点名覆盖**，沿用 §6 的落盘覆盖方式 |
| 覆盖对象 | ① 本文 §3.2(1)（`QA_PASS` 与独立 QA 具名不可委派给 AI）、§6 与 §8 的「仍有效的红线：不代签、不记 `QA_PASS`」；② `loops/ONTO1-ontology-split/LOOP.yaml:70-76` `owner_final_resolution_20260921.agent_must_not` 中「充当独立 QA」「代替 Owner 或委员会签署」两条（**仅限**以独立智能体自身身份出具判定/回执，不改变 `role_holders` 中 PSO/ICO 正式 holder = 项目 Owner）；③ `LOOP.yaml.scope.include` 扩到运行时模块与门禁提升的可执行入口 |
| 覆盖方式 | **落盘覆盖，不是静默忽略**：上述原条款文本不删除、不改写；本节与 `memory/authorization-receipt.CANDIDATE.json.scope_qa_override_record` 显式登记覆盖关系，既有 `override_record`（`OWNER_OVERRIDE_20261216`）保持不动 |
| 独立智能体口径 | 独立智能体角色 = 与 `implementation_actor` 不同的独立会话/独立身份；以其**自身角色身份**出具判定与回执，**不冒充**人类、委员会或四 Owner，**不填人类姓名**、不伪造签署页签名（`signedBy`、`attendees[].name` 仍为 `null`）。`scripts/qa_attest.py:20-56` 的机读通道不放宽：`state=ready_for_independent_qa`、`--actor != implementation_actor`、证据文件在仓内、`loop_guard --evidence-only` 通过 |
| 仍有效的红线 | `ONTO1-三方评审召集规则-DRAFT.md:36,62,79` hard veto 原文 **PRESERVED**；`agent_must_not` 五条原文 PRESERVED；`generated/` 只读、不启用隔离资产、不发明状态词汇、不单人将候选资产提升为 ACTIVE、`no_premature_promotion` 与非声称 `ARCHITECTURE_COMMITTEE_APPROVED`、不签发国标符合性表述 |
| 门禁提升口径 | `gate_state.current` 提升仍须满足已采纳 A-09 的形式化触发条件（ITER 红测 + 复跑绿 + 证据齐 + 独立角色 Gate 判定），由独立智能体判定后按 R2 §5 `:182` 执行；不得因自检或 Owner 发函提前提升 |
| 非声明 | 本节**不等于**选项 B 权威迁入或投影合同已生效，也不构成已批准的 ADR、委员会批准、生产激活或任何人类签署页；`QA_PASS` 的实际写入须由独立智能体经 `qa_attest.py` 完成 |

---

## 10. Owner 点名决议：最终目标生效一次性授权（`OWNER_OVERRIDE_20261216_FINAL`）

| 项 | 值 |
|---|---|
| 决定人 | **邵钟飞**（Owner；最终裁决权，`AI_GUIDE.md:3-11`、`specs/BASELINE_INDEX.yaml:6-13` 权威级 1） |
| 决议原话 | 「我同意授权，完成生效侧的全部内容」（2026-12-16 Owner 会话，采纳 `ONTO1-FINAL-TARGET-EFFECTIVITY-AUTH-01` §4.1 **最小采纳组合**与 §4.2 点名授权句式） |
| marker | `OWNER_OVERRIDE_20261216_FINAL`（建议页 §4.2 提供的命名，本节点名启用） |
| 权威级 | 1；R2 §9 `:247`「不代改治理判据（**除已点名授权**）」⇒ 本节为**点名覆盖**，沿用 §6 / §9 的落盘覆盖方式 |
| 覆盖对象 | ① `../Leibniz-KERT/specs/ontology/PROVENANCE.md` §4 的「Owner 另行点名授权」与「需先解决『独立契约库』方向与 KERT『不建立第二份本体权威』冲突」前置；② `knowledge_sources.json:35`「KERT 不建立第二份本体/语义权威」声明的**方向裁决**（**选项 B 优先**）；③ 建议页 §3 的 F-01~F-05、F-07、F-08 所对应的批准/裁决/合同源变更/钉值重钉/独立判定/门禁上限/判据处置限制；④ 建议页 §5 的 W16~W21 执行顺序由「草案、本波不执行」转为**授权后连续无人值守执行** |
| 覆盖方式 | **落盘覆盖，不是静默忽略**：`ONTO1-三方评审召集规则-DRAFT.md:36,62,79` hard veto 三行、`forbidden_now` 八条、`agent_must_not` 五条、`role_holders`、`no_premature_promotion`、`PROVENANCE.md` 与 KERT 侧 45 份只读副本原文 **PRESERVED**，本节与 `memory/authorization-receipt.FINAL-TARGET.json` 显式登记覆盖关系；既有 `override_record`（§6）与 `scope_qa_override_record`（§9）保持不动 |
| 点名范围 | `authorizationScope`：F-01/F-02/F-03/F-04/F-05/F-07/F-08 = `GRANTED`；**F-06 = `DEFERRED`**（四 Owner 分域激活签署与 `owner_activated` 解锁属人类签署，Owner 本次未点名 §9 方式覆盖为独立智能体判定记录）；建议页 §3 的 DEFERRED 项保持 `DEFERRED`（真实 LLM 凭据/观测、隔离资产、索引刷新、生产激活、国标符合性声明） |
| F-07 / F-08 口径 | 不新设门禁上限，`gateCeiling=DESIGN_APPROVED`（A-09）；`INCONCLUSIVE` / `NOT_MET` 取「如实披露、不计入生效判据」，**不得刷成 PASS**、不得改写独立判定载体 |
| 落盘位置 | 本文 §10；`loops/ONTO1-unattended-longhaul/memory/authorization-receipt.FINAL-TARGET.json`（正式回执，候选文件保留）；`docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md`（批准方式登记）；`../Leibniz-KERT/specs/ontology/OWNER-AUTHORIZATION-LANDING.md`（KERT 侧裁决登记）；`memory/BLOCKED.md`、`SHARED_MEMORY.md`、`EVIDENCE.md`、`STATE.json`、`memory/NEXT_SESSION.md`、`memory/ORCHESTRATOR.md` |
| 仍有效的红线 | 不代签、不冒充人类/委员会/四 Owner，**不填** `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA`，不伪造签署页 14，不记 `ARCHITECTURE_COMMITTEE_APPROVED`，不放宽 `scripts/qa_attest.py:20-56` 通道，不手改 `generated/`，不启用隔离资产，不发明状态词汇，不签发国标符合性表述，不用 `git add .` |
| 非声明 | 本节是**授权与方向裁决登记**，不等于四 Owner 签署页、`owner_activated` 解锁、生产激活或生产就绪；也不把 `NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 计为通过。生效仍按 §5 顺序执行合同源变更 → `make generate` → `make check` → 独立判定 → 生效登记，逐波 ITER 红测 + 复跑绿 + 证据齐后方可 ACCEPT |
