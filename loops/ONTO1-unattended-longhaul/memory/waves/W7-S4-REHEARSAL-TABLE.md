# W7｜S4 回滚预案演练判据对照表（候选 Proposal / NOT_EFFECTIVE）

> 依据：R2 §3 `:144`「回滚预案可复现；T-8 书面同意回执在场且投影生效；`owner_activated` 仍 BLOCKED」；`W2-S15-GATE-TABLE.md:11`（判定角色 `e2e-owner`，记录类型为证据登记）；`W6-S4-CONSUMPTION-TABLE.md` §2。
> 本表与演练均为**开发侧候选证据**，不构成 S4 Gate ACCEPT、不构成独立 QA 签署、不登记投影合同生效。`NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_EFFECTIVE` / `WAIVED_FOR_DEVELOPMENT` **不得当通过**；INCONCLUSIVE 表示当前环境不具备验证条件，**不计为通过**。

## 1. 判据 ↔ 证据对照

| 判据（回源） | 开发侧证据 | 判定 |
|---|---|---|
| 切换前记录双侧 `versionIRI` + `contentHash` 与 `EndpointBinding`/`ConsumerBinding` 基线（R2 §3 `:144`；`W6-S4-CONSUMPTION-TABLE.md` §2 步骤 1） | `W7-rollback-rehearsal.py` 只读 `specs/ontology/instances/layer-L1.json` 与 `projection-L1-GITS.json`，输出 `BEFORE_PIN_HASH` | `NOT_EVALUATED`（仅候选钉值，未投产） |
| 切换后按同一钉值重算，比对不一致即触发回滚（步骤 2） | 演练输出 `SWITCH_PIN_HASH`、`DRIFT_PIN_HASH`、`DRIFT_DETECTED=True`（注入漂移为 `"0"*64`） | `NOT_EVALUATED`（演练注入，非真实切换） |
| 回滚至切换前钉值，复算一致后出具可复现日志（步骤 3） | 演练输出 `ROLLBACK_PIN_HASH`、`ROLLBACK_CONSISTENT=True`、`REPLAY_DETERMINISTIC=True`、`TRACE_SHA256`；日志 `evidence/W7-rollback-rehearsal-*.log` | `NOT_EVALUATED`（`e2e-owner` 复核未发生） |
| 由 `e2e-owner` 复核「回滚预案可复现」判据（步骤 4） | 无独立角色复核记录 | `NOT_EVALUATED` |
| T-8 决议记录 / 投影生效登记 | `OWNER_OVERRIDE_20261216` 已覆盖 T-8 前置（授权文档 §6），但投影仍 `NOT_EFFECTIVE`；R2 §9 `:247` 禁止宣称生效 | `HUMAN_GATE` |
| `owner_activated` | 仍 BLOCKED（`W6-S4-CONSUMPTION-TABLE.md` §3） | `NOT_EVALUATED` |

## 2. 演练边界与红线

- `W7-rollback-rehearsal.py` 为 `SIMULATION_ONLY`：不连接任何端点、不产生业务副作用、不改 `specs/`、`generated/`、`modules/`、`adapters/`、`apps/`；钉值只作只读输入，不发明新取值。
- `semantic-consumption` 由独立执行者判定（G-1，`scripts/gk_ke_semantic_consumption.py:264-287`），AI 不代判、不改 `evidence/gk-ke-semantic-consumption/`；`gate-injection-tests` 为 `INCONCLUSIVE`（`make check` 口径），**不计为通过**。
- `W5-ACCEPTANCE-TABLE.md` 的 CQ1~CQ6 / R1~R9 共 15 项仍 `NOT_EVALUATED`；KERT 侧 L1 A-Box 权威实例生效、独立 QA 具名、四 Owner 分域签署、门禁提升均属 `HUMAN_GATE` / 独立角色。
- 不变式：`qa_actor=null`、`EVIDENCE.json.independent_qa=pending`、`gate_state.current=RETURN_TO_HLD`、hard veto 三行原文保留、scope 未私改、不作独立签署、未代签、不启用隔离资产。

## 3. 非声明

本表不新增状态词汇、不改合同 SSOT、不改治理判据、不代签、不作独立 QA 签署、不提升 `gate_state.current`、不宣称选项 B 已生效；「演练可重放」不等于「S4 消费切换已生效」或「回滚预案经独立复核」。
