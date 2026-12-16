# W6｜S4 消费切换候选处置表（候选 Proposal / NOT_EFFECTIVE）

> 依据：R2 §3 `:144`（S4 产物与 Gate：回滚预案可复现、T-8 决议记录 / 投影生效登记、`owner_activated` 仍 BLOCKED）、§9 `:247`；`W2-S15-GATE-TABLE.md:11`（判定角色 `e2e-owner`，记录类型为证据登记）；`specs/ontology/l1-abox-authority.schema.json:85-95`；`specs/ontology/layer-publication.schema.json:17-32`。
> 本表由开发侧（tech_lead）建立候选证据载体，**不是** S4 验收结论、不是投影合同生效登记、不作任何签署类判定。`NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_EFFECTIVE` / `WAIVED_FOR_DEVELOPMENT` **不得当通过**；INCONCLUSIVE 表示当前环境不具备验证条件，**不计为通过**。

## 1. 双侧钉值与绑定候选登记

| 项 | 候选值 / 来源 | 判定 |
|---|---|---|
| `EndpointBinding` | `KERT-L1-ABOX-PROJECTION-CANDIDATE`（`l1-abox-authority.schema.json:89` 的 `projection.endpointBinding`；`CTR-ONTO1-PROJECTION-001` 实例同值） | `NOT_EVALUATED`（端点未实际可调用） |
| `ConsumerBinding` | `GITS-ONTO1-L3-CONSUMER-CANDIDATE`（同上 `:88`；GITS 侧只持授权投影） | `NOT_EVALUATED`（消费方未实际切换） |
| `versionIRI` | `https://gientech.com/gits/kno/ontology/l1/0.1-candidate`（`specs/ontology/instances/layer-L1.json`；不可变版本 IRI，`latest` 不作生产钉值） | `NOT_EVALUATED`（只登记候选钉值，未投产） |
| `contentHash` | `38de1594530d…12502e`（`layer-L1.json` 的 `contentHash`；`CTR-ONTO1-PROJECTION-001` 夹具引用同一值） | `NOT_EVALUATED`（未做双侧一致性复现） |
| 权威责任实体 / 承载仓 | `Leibniz-KERT L1 A-Box Authority` / `Leibniz-KERT`（定义侧）；投影实例 `hostingRepo=gits-cbanking` | `NOT_EVALUATED`（权威未生效） |

## 2. 回滚预案（候选步骤，未演练）

| 步骤 | 动作 | 证据状态 |
|---|---|---|
| 1 | 记录切换前双侧 `versionIRI` + `contentHash` 与 `EndpointBinding`/`ConsumerBinding` 基线 | `NOT_EVALUATED` |
| 2 | 消费切换后按同一钉值重算，比对不一致即触发回滚 | `NOT_EVALUATED` |
| 3 | 回滚至切换前钉值，复算一致后出具可复现日志 | `NOT_EVALUATED` |
| 4 | 由 `e2e-owner` 复核「回滚预案可复现」判据（R2 §3 `:144`） | `NOT_EVALUATED` |

## 3. 人类门与就绪度披露（不得计为通过）

| 事项 | 现状 | 归属 |
|---|---|---|
| 投影合同生效登记 / KERT 侧 L1 A-Box 权威实例生效 | `NOT_EFFECTIVE`；仅 `CANDIDATE` 定义与投影实例落盘 | `HUMAN_GATE`（R2 §9 `:247`；`owner_activated` 仍 BLOCKED） |
| `semantic-consumption` 就绪缺口 | `NOT_MET`，由独立执行者已作出的判定汇总而成；`scripts/gk_ke_semantic_consumption.py:264-287` 只汇总不代判（G-1） | 独立执行者判定，AI 不得代判、不得改写 `evidence/gk-ke-semantic-consumption/` |
| `gate-injection-tests` | `INCONCLUSIVE`（`make check` 口径），**不计为通过** | 独立验证条件 |
| 独立 QA 具名、四 Owner 分域激活签署、门禁提升 | 未发生；`qa_actor=null`、`gate_state.current=RETURN_TO_HLD` | `HUMAN_GATE` |

## 4. 消费侧边界（回源）

- `modules/semantic-runtime/src/main/java/com/gien/gits/semantic/SemanticQueryPort.java:3-8` 与 `FailClosedSemanticQueryGuard.java:8-25`：P20 / SEC-005 只允许注册语义查询 ID，任意 SPARQL 或未登记 ID 一律 `DENY_ONLY_REGISTERED_QUERY_ID`。本波**不改** `modules/`/`adapters/`/`apps/`（不在 `LOOP.yaml.scope.include`），只登记消费边界。
- `specs/ontology/l1-abox-projection.schema.json` 的 `projectionOf` 恒定锚定 `CTR-ONTO1-ABOX-001`；`hostingRepo` 只允许 `gits-cbanking`；`additionalProperties=false` 拦截自造字段（如 `effective`）。
- 机读判定只覆盖候选合同的正负例与实例（`W6-projection-validator.py`），不得外推为 S4 消费切换已生效、不得充作 CQ/R 验收判定。

## 5. 非声明

本表不新增状态词汇、不改合同 SSOT、不改治理判据、不代签、不作独立 QA 签署、不提升 `gate_state.current`、不宣称选项 B 已生效、不把候选资产单人提升为 ACTIVE；`W5-ACCEPTANCE-TABLE.md` 的 CQ1~CQ6 / R1~R9 共 15 项仍为 `NOT_EVALUATED`。
