# ADR 候选草案｜选项 B：L1 A-Box 权威正式迁入 Leibniz-KERT（V1.0-CANDIDATE）

| 项 | 值 |
|---|---|
| 状态 | **`CANDIDATE` / `DRAFT`，未批准、未生效、不代签** |
| 目标形态 | `OPTION_B`：L1 A-Box 权威正式迁入 Leibniz-KERT |
| 决定人 | 邵钟飞（Owner；`OWNER_OVERRIDE_20261216` 见 `ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §6） |
| 起草 | `tech_lead`（A-02 授权 AI 主导设计细节）；正式批准签名与日期由 Owner 一次签署，AI 不代签 |
| 索引新鲜度 | `INDEX_ABSENT`（`make index-status` WARN F1/F2；索引未覆盖，全部回源 `文件:行`） |

> 本文是**AI 起草的候选 Proposal**，不是已批准 ADR，不作 Gate/证据/合同依据；与 `specs/` 冲突时以 `specs/` 为准。建议正式落盘路径 `docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md`，该路径不在 `LOOP.yaml.scope.include`（架构 Finding P1），故本波只落候选草案于 `docs/dispatch/`。

## 1. 背景（回源）

- `Leibniz-KERT/specs/ontology/PROVENANCE.md:66`：四层分层发布 + SKOS 词表尚未落地；磁盘仍是未拆开的 32 类单一本体；`TaskType` 仍是 `owl:Class`；`gits:customerId` 未退役；IRI 仍为 `https://gientech.com/gits/kno/` 且标 `PROVISIONAL_SIM_LEGACY_NAMESPACE`；**运行时 A-Box 个体为 0**，`SemanticQueryPort` 生产装配无 bean，5 条 `semanticQueries` 是合同声明值从未执行。
- 同处旧目标形态为**独立受保护语义契约库**（GITS/KERT 均为单向钉值消费方）；`docs/architecture/ONTO1-Wave1独立语义契约库五条件落地方案-DRAFT.md:89-97,121,154` 规定条件 ①③⑤、`authorityEntity`/`hostingRepo` 分列且非同一值、发布门硬约束。
- `specs/CONTRACT_INDEX.yaml:132-134,176-178,194-196,212-214`：CTR-DATA-002 / CTR-MAP-001 / CTR-DATA-003 / CTR-DATA-004 四条已登记 `migration_target: Leibniz-KERT`、`migration_adr: ADR-0018`、`migration_status: pending_kert_landing`。
- `docs/architecture/ADR-0018-oracle-data-understanding-migration-to-kert.md`：状态 `ACCEPTED_PENDING_CROSS_REPO_EXECUTION`，对象是 Oracle 数据理解能力迁出，**不是**本目标形态变更 ADR。
- Owner 2026-12-16 R2 决议：`loops/ONTO1-ontology-split/memory/OWNER-DECISIONS-2026-09-21-LANDING.md:336-348` 登记选项 B 为目标态（非生效声明）；`OWNER_OVERRIDE_20261216` 覆盖 T-8 书面同意回执前置。

## 2. 决策（候选）

1. 采用**选项 B**：L1 A-Box 权威（客户/法人/集团/产品身份）正式迁入 Leibniz-KERT；KERT 由「单向钉值消费方」变为 **L1 A-Box 权威持有方**，GITS 侧持**授权投影**而非自定权威。
2. 取代 `PROVENANCE.md:66` 的「独立受保护语义契约库 / GITS/KERT 均为单向钉值消费方」旧目标形态；**历史文本保留**，仅以本 ADR 声明覆盖关系，不改写归档事实。
3. 四层发布边界不变：L1 公共（含 SKOS `TaskTypeScheme`）/ L2 KERT 元模型 / L3 GITS 运行本体 / L4 注册表 + 兼容性集；每 Layer 独立版本线、Owner、ACL、发布流水线。
4. 权威链路：`SourceIdentifier` 六必填 → `EvidenceSpan`/`EvidenceRef` → `FieldAssertion`（`knowledgeState` 九态）→ `ConflictCase` → `ProductKnowledgeRelease`；`UNKNOWN` 禁伪造值、`CONFLICT` 必引冲突案、值变更走 `supersedes` 链。
5. 投影合同：`EndpointBinding` / `ConsumerBinding` + `authority.crossRepoAuthorization`；来源/时点/版本/freshness 相对 `scenarioAsOf`；`PROJECTION_STALE` 不得空转；T-8 决议最小字段进 `ContractVersion.approvalRefs`（`ONTO1-三方评审召集规则-DRAFT.md:137-151`）。
6. 合同先行顺序：`specs/CONTRACT_INDEX.yaml` 合同源变更 → `make generate` → `make check` → 实现（`AI_GUIDE.md:16`）；`generated/` 只读。

## 3. 影响与已知架构冲突（如实登记，供 Owner 裁决）

| # | 冲突 | 回源 | 候选处置 |
|---|---|---|---|
| P1 | `scope.include` 不含 `specs/`，合同先行不可执行 | `loops/ONTO1-unattended-longhaul/LOOP.yaml:11-21` | 点名修正白名单或授权跨 scope 窗口 |
| P2 | `migration_status` 唯一值 `pending_kert_landing`，且禁新状态词汇 | `specs/CONTRACT_INDEX.yaml:134,178,196,214`；`三方评审:26` | 复用已有 `status: CANDIDATE` 词汇注册新条目，或点名定义落地态 |
| P3 | KERT 同时为权威源/投影消费方/L2 元模型持有方，与五条件 ①③⑤ 及 `PROVENANCE.json` 双字段非同一值冲突 | `五条件方案-DRAFT.md:89-97,121,154`；`PROVENANCE.md:66` | 点名修订五条件目标形态，或在 KERT 内另立独立受保护契约库边界 |
| P4 | 被授权方不得由授权方单方声明已授权 ⇒ 跨仓自授权环 | `三方评审:79,83`；`provider-bindings.json:7` | 引入独立授权记录/第三方具名（控制面） |
| P5 | 权威只落文件、不可执行 | `PROVENANCE.md:66`；`evidence/contract_check-20261216T020736Z.log`（`READINESS NOT MET: semantic-consumption`、`INCONCLUSIVE: gate-injection-tests`） | 把"权威生效"绑定到可执行的消费/钉值/回滚复现门禁 |
| P6 | 阶段 Gate 无机读命令 | `LOOP.yaml:22-41`；`scripts/record_gate.py:50-52` | 由 TL 落阶段 Gate 证据判定表（`memory/waves/W2-S15-GATE-TABLE.md`） |

## 4. 生效前置与回滚

- 合法生效前置：**已批准 ADR + `CONTRACT_INDEX.yaml` 权威条目变更 + `make generate` / `make check` + S1.5 Gate 判定 + 数据所有者授权**；T-8 书面同意前置已由 `OWNER_OVERRIDE_20261216` 覆盖。
- 决议最小字段（AI 预填、Owner 签名）：`decisionId` / `subjectRef` / `trigger` / `verdict` / `conditions[]` / `attendees[]` / `artifacts[]`（含哈希）/ `vetoes[]` / `evidenceRef`。hard veto 条目 `三方评审:36,62,79` **不删除、不静默改写**。
- 回滚预案：合同源变更与实现按单提交可 revert 的具体 commit 范围登记；材料包冻结哈希（`三方评审:151`）防事后改材料；投影切换走 S4 串行原子窗口并备可复现回滚预案。
- 过渡：试点期按已采纳 A-05 走「先签 SIM 临时声明 → 正式接入后补确认」，`simulationOnly=true`，不得外推为生产权威。

## 5. 非声明

不代签、不记 `QA_PASS`、不提升 `gate_state.current`、不改治理判据、不手工编辑 `generated/`、不启用隔离资产、不签发国标符合性表述、不把 `OWNER_REVIEW` 写成委员会批准；**未取得已批准 ADR 与合同源变更 + generate/check 前，不得宣称 L1 A-Box 权威已迁入 KERT 或投影合同生效**。
