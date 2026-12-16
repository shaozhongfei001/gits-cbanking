# ADR｜选项 B：L1 A-Box 权威正式迁入 Leibniz-KERT

| 项 | 值 |
|---|---|
| 状态 | `APPROVED_BY_OWNER_POINT_NAME`（`OWNER_OVERRIDE_20261216_FINAL`：Owner 会话点名批准，采纳 `ONTO1-FINAL-TARGET-EFFECTIVITY-AUTH-01` 最小采纳组合；**批准方式=会话点名，非签署页**；签署栏仍空，AI 不代签、不代填 `signedBy`） |
| 批准登记 | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §10；`loops/ONTO1-unattended-longhaul/memory/authorization-receipt.FINAL-TARGET.json`（F-01 `GRANTED`） |
| 决定人 | 邵钟飞（Owner，最终裁决权） |
| 权威 | `AI_GUIDE.md:3-11`、`specs/BASELINE_INDEX.yaml:6-13` 权威级 1；`OWNER_OVERRIDE_20261216`、`OWNER_CONTINUE_20261216` |
| 索引新鲜度 | `INDEX_ABSENT`（`make index-status` WARN F1/F2；索引未覆盖，全部回源 `文件:行`） |

## 决策

采用**选项 B**：L1 A-Box 权威（客户/法人/集团/产品身份）正式迁入 Leibniz-KERT；KERT 由单向钉值消费方变为权威持有方，GITS 只持授权投影。取代 `Leibniz-KERT/specs/ontology/PROVENANCE.md:66` 的「独立受保护语义契约库、GITS/KERT 均为单向钉值消费方」旧目标形态；**历史文本保留**，仅以本 ADR 声明覆盖关系。

四层发布边界：L1 公共（含 SKOS `TaskTypeScheme`）/ L2 KERT 元模型 / L3 GITS 运行本体 / L4 注册表 + 兼容性集；各层独立版本线、Owner、ACL、流水线。权威链路为 `SourceIdentifier` 六必填 → `EvidenceSpan`/`EvidenceRef` → `FieldAssertion`（九态）→ `ConflictCase` → `ProductKnowledgeRelease`；投影合同含 `EndpointBinding`/`ConsumerBinding` 与 `authority.crossRepoAuthorization`。

合同先行：`specs/CONTRACT_INDEX.yaml` 源变更 → `make generate` → `make check` → 实现；`generated/` 只读。

## 已落地的受控合同与制品

| 合同 | 权威源 / 制品 |
|---|---|
| `CTR-ONTO1-ABOX-001` | `specs/ontology/l1-abox-authority.schema.json` → `generated/ontology/l1-abox-authority.schema.json` |
| `CTR-ONTO1-LAYERS-001` | `specs/ontology/layer-publication.schema.json` → `generated/ontology/layer-publication.schema.json` |
| `CTR-ONTO1-SKOS-001` | `specs/semantic/task-type-scheme.ttl`（turtle，无归一化目标） |
| 四层实例 | `specs/ontology/instances/layer-L{1,2,3,4}.json` |
| KERT 侧落地 | `../Leibniz-KERT/specs/ontology/l1-abox-authority/L1-ABOX-AUTHORITY.json` + `LANDING.md` |

## 已知架构冲突（供 Owner 裁决，非停工理由）

P1 scope 白名单（`OWNER_CONTINUE_20261216` 已裁定扩展）· P2 落地态词汇（AI 主导设计裁定采用出口①复用 `status: CANDIDATE`）· P3 选项 B 与五条件 ①③⑤ 及 `PROVENANCE.json` 双字段非同一值· P4 跨仓自授权环（`三方评审:83`）· P5 运行时 A-Box 个体 0、`SemanticQueryPort` 无 bean、`READINESS NOT MET: semantic-consumption`· P6 阶段 Gate 无机读命令（已由 `W2-S15-GATE-TABLE.md` 判定表处置）。

## 非声明

不代签、不记 `QA_PASS`、不提升 `gate_state.current`、不改治理判据、不手工编辑 `generated/`、不启用隔离资产、不签发国标符合性表述；hard veto 条目 `ONTO1-三方评审召集规则-DRAFT.md:36,62,79` 不删除、不静默改写。**在 ADR 正式批准签名、S1.5 Gate 判定与独立 QA/四 Owner 分域签署齐备前，不得宣称 L1 A-Box 权威已迁入 KERT 或投影合同生效。**

## 签署栏（由 Owner 具名，AI 不代签）

| 角色 | 姓名 | 日期 | 签名 |
|---|---|---|---|
| Owner | （空） | （空） | （空） |
