# ONTO1 S1.5｜合同影响面清单与合同源精确差分（V1.0-CANDIDATE，**未应用**）

| 项 | 值 |
|---|---|
| 性质 | `contract-steward` 候选 Proposal，CANDIDATE / NOT_EFFECTIVE；**未修改 `specs/CONTRACT_INDEX.yaml`** |
| 依据 | R2 §1 `:41-53`、§3 `:140-141`；`AI_GUIDE.md:16`；`ONTO1-三方评审召集规则-DRAFT.md:26,137-151` |
| 兼容级别 | `explicit_migration`（四条受影响条目均为 `versioned_mapping` / `explicit_migration` 口径） |
| 应用前提 | P1（`LOOP.yaml.scope.include` 不含 `specs/`）与 P2（落地态词汇缺口）的裁决值；本波零应用、零写入 |

## 1. 合同影响面清单

| 合同 ID | 权威源 | 现状（回源） | 变更影响 | 兼容级别 |
|---|---|---|---|---|
| `CTR-DATA-002` | `specs/data/src-edwcrm-cust-base.v0.1.json` | `CONTRACT_INDEX.yaml:132-134` `migration_target=Leibniz-KERT` / `migration_adr=ADR-0018` / `migration_status=pending_kert_landing` | 权威条目归属口径 | `explicit_migration` |
| `CTR-MAP-001` | `specs/data/customer-source-mapping.r2rml.ttl` | `:176-178` 同上 | R2RML 映射随权威迁入 | `explicit_migration` |
| `CTR-DATA-003` | `specs/data/src-oracle-metric-ontology.v0.1.json` | `:194-196` 同上 | 指标本体口径 | `explicit_migration` |
| `CTR-DATA-004` | `specs/data/oracle-seed-claims.v0.1.json` | `:212-214` 同上（2505 条种子 Claim） | 种子 Claim 权威归属 | `explicit_migration` |
| L1 A-Box 权威定义（待注册） | KERT 侧权威定义草案 | 尚未注册 | 新增受控合同条目 | `explicit_migration` |
| SKOS `TaskTypeScheme` / IRI 退役映射 | `specs/semantic/**` | `TaskType` 仍 `owl:Class`（`PROVENANCE.md:66`） | T-9 / T-4 触发 | `explicit_migration` |
| 投影合同 / `EndpointBinding` / `ConsumerBinding` | `specs/knowledge-architecture/**` | `provider-bindings.json:7` | T-5 / T-6 / T-8 触发 | `explicit_migration` |

消费者影响面（回源 `evidence/W0-ITER-red-wave0-readiness-20261216T020654Z.log`）：`consumer-scan-obligations.csv` 1052 行、`consumer-scan-summary.csv` 1406 行、`PENDING_TRIAGE=0`；归因矩阵 87 行（39 OWL / 1 SKOS / 5 Schema 可复算）。合同源变更后须重跑兼容级别判定与消费者影响面，不得静默沿用旧台账。

## 2. 精确差分草案（**仅文本，未应用**）

```text
FILE: specs/CONTRACT_INDEX.yaml
# 出口①（AI 建议，不引入新状态词汇）：不改动既有 4 条 migration_status，
# 在 contracts[] 末尾新增一条受控合同条目，复用已存在的 status: CANDIDATE 词汇：
+ {
+   "id": "CTR-ONTO1-ABOX-001",
+   "kind": "json_schema",
+   "authority_source": "<KERT 侧 L1 A-Box 权威定义草案，路径待点名>",
+   "owner": "knowledge_architecture_owner",
+   "compatibility": "explicit_migration",
+   "consumers": ["operational_ontology", "semantic_runtime", "kert_release_consumer"],
+   "generated": [],
+   "status": "CANDIDATE",
+   "note": "选项 B：L1 A-Box 权威迁入 KERT 的受控登记；生效前置见 S1.5 ADR 候选草案 §4"
+ }
# 四条既有条目的 migration_status 保持 pending_kert_landing，
# 待 Owner 点名定义"落地态"后再按 versioned_mapping 口径统一迁移。
```

**P2 落地态词汇缺口（`ONTO1-三方评审召集规则-DRAFT.md:26` 不引入新状态词汇）**，候选出口对比：

| 出口 | 说明 | 代价 |
|---|---|---|
| ① 复用 `status: CANDIDATE` 注册新条目（**AI 建议**） | 不造新状态词；合同 SSOT 唯一入口；`CANDIDATE` → 审批后生效 | 需给出 `authority_source` 真实路径（KERT 侧） |
| ② Owner 点名定义"落地态"取值 | 可直接迁移 4 条 `migration_status` | 需扩充既有词汇，属裁决值 |
| ③ 保持 4 条 `pending_kert_landing` 不变，仅登记决议 | 零合同源写入 | 选项 B 权威条目变更不落地，S1.5 Gate 不可判通过 |

## 3. 合同先行顺序（应用时必须遵守）

`specs/CONTRACT_INDEX.yaml` 合同源变更 → `make generate` → `make check` → `make contract-verify` → 最后写实现（`AI_GUIDE.md:16`、R2 §1 `:45-49`）；`generated/` 只读、禁止手工编辑；新增/变更条目必须注册到唯一入口 `CONTRACT_INDEX.yaml`。

## 4. §5.4 决议最小字段预填（AI 预填，Owner 签名）

| 字段 | 候选值 |
|---|---|
| `decisionId` | `DCN-ONTO1-20261216-01` |
| `subjectRef` | `OPTION_B_L1_ABOX_AUTHORITY_MIGRATION_TO_LEIBNIZ_KERT` |
| `trigger` | `T-8`（`三方评审:62`；前置已由 `OWNER_OVERRIDE_20261216` 覆盖） |
| `verdict` | `PENDING_HUMAN_SIGNATURE`（不得由 AI 预填为 `APPROVED`） |
| `conditions[]` | 空；`APPROVED_WITH_CONDITIONS` 会使 S1.5 永不生效（`三方评审:134`） |
| `attendees[]` | 角色已列，姓名由人类填（`三方评审:146`） |
| `artifacts[]` | 本文、ADR 候选草案、阶段判定表、材料哈希清单（哈希见 `memory/waves/W2-artifacts.json`） |
| `vetoes[]` | 空并注明需具名书面意见确认；hard veto 条目 `三方评审:36,62,79` 不删除、不静默改写 |
| `evidenceRef` | `loops/ONTO1-unattended-longhaul/evidence/` |

## 5. 回滚预案与不确定项

- 回滚：合同源差分与后续实现按单提交可 revert 的 commit 范围登记；材料包冻结哈希（`三方评审:151`）防事后改材料；投影切换走 S4 串行原子窗口。
- 不确定项（`NOT_EVALUATED`，不得写成通过）：`authority_source` 的 KERT 侧真实路径；落地态裁决值；`LOOP.yaml.scope.include` 是否扩展；`make check` 仍 `READINESS NOT MET: semantic-consumption` 与 `INCONCLUSIVE: gate-injection-tests`；独立 QA 具名与四 Owner 分域签署。
- 非声明：不代签、不记 `QA_PASS`、不提升 `gate_state.current`、不宣称选项 B 权威迁入已生效或投影合同已生效。
