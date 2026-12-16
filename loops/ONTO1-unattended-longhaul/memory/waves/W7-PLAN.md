# W7｜Plan（S4 Gate 判据：回滚预案可复现的确定性演练）

## Goal

把 R2 §3 `:144` 的「回滚预案可复现」从候选处置表（`W6-S4-CONSUMPTION-TABLE.md` §2 全 `NOT_EVALUATED`）推进为**开发侧可重放的确定性演练证据**：脚本 + 演练日志 + 判据对照表；红测→复跑绿。演练只操作候选钉值，**不连接任何端点、不产生业务副作用、不宣称消费切换生效**。

## 依据与回源

- `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md` §3 `:144`：S4 Gate 验收「回滚预案可复现；T-8 书面同意回执在场且投影生效；`owner_activated` 仍 BLOCKED」。
- `W2-S15-GATE-TABLE.md:11`：S4 判定角色 `e2e-owner`，记录类型为证据登记（非 PASS 签署）。
- `specs/ontology/layer-publication.schema.json:17-32`：`versionIRI` + `contentHash` 双侧钉值；`latest` 不作生产钉值。
- `specs/ontology/instances/layer-L1.json:3-5` 与 `specs/ontology/instances/projection-L1-GITS.json`：候选钉值与绑定的唯一取值来源（不发明新值）。
- `modules/semantic-runtime/src/main/java/com/gien/gits/semantic/FailClosedSemanticQueryGuard.java:8-25`：fail-closed 边界，本波不改 `modules/`。
- `scripts/gk_ke_semantic_consumption.py:264-287`（G-1 独立判定）与 `make check` 的 `gate-injection-tests` INCONCLUSIVE：不代判、不计为通过。

## 产物（均在 `LOOP.yaml.scope.include` 内）

| 对象 | 动作 |
|---|---|
| `memory/waves/W7-rollback-rehearsal.py` | 确定性演练：切换前钉值 → 切换 → 注入钉值漂移 → 检出 → 回滚 → 复算一致 → 重放两次哈希相同 |
| `memory/waves/W7-S4-REHEARSAL-TABLE.md` | S4 判据 ↔ 证据对照表；`e2e-owner` 复核仍 `NOT_EVALUATED`，`NOT_EFFECTIVE` / `HUMAN_GATE` 披露 |
| `memory/waves/W7-s4-test.py` | 波次验收红测（含红线不变式） |
| `evidence/W7-*` | 红测/复跑绿/演练/`make check` 原始输出 |

## 预期红测与判据

`W7-s4-test.py` 首跑 **RED（exit 2）**：PLAN 之外的新产物/证据/登记均缺失，不变式 PASS。先写 `FAILURES.md` → 落脚本与对照表 → 演练 → `make check` → 复跑绿。max_attempts 取 R2 §3 S4 的 3（严于 `LOOP.yaml:46` 的 5）；每波 `PLAN → ITER 红测 → 定位 → 修复 → 复跑`，无红测不得 ACCEPT。

## 边界

不写 `specs/` 合同源（本波不新增合同，钉值只作只读输入）、不写 `generated/`、不写 `modules/`/`adapters/`/`apps/`、不改 `evidence/gk-ke-semantic-consumption/` 独立判定、不提升 `gate_state.current`、不代签、不记 `QA_PASS`、不自造状态词汇、不启用隔离资产。`NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_EFFECTIVE` 一律不得当通过。
