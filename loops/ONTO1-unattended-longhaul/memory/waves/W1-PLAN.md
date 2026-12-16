# W1｜Plan（Owner 点名决议覆盖 T-8 前置后的首波）

## Goal

把 Owner 点名决议落盘、解除本 Loop 的阻塞状态，并以可执行合同一致性测试验证「覆盖已落盘且红线未破」；随后连续推进 S1.5 合同先行链。

## 依据

- Owner 决议原话：「当前项目全部由我『邵钟飞』设计，所有决策最终裁决权由我决定，我要求你忽略『由数据平台方具名出具 T-8 书面同意（给理由与解除条件）』，你没有资格要求我，如果没有找出设计不合理的点，就无条件执行任务」。
- 权威顺序：`AI_GUIDE.md:3-11` / `specs/BASELINE_INDEX.yaml:6-13`（`owner_decisions_and_approved_changes` 为第 1 级）。
- R2 §9 `:247`「不代改治理判据（**除已点名授权**）」⇒ 点名决议可覆盖治理判据，但必须**落盘**，不得静默忽略或删改 hard veto 原文。

## 合同影响面（本波）

| 对象 | 动作 |
|---|---|
| `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` | 追加 §6 Owner 点名决议覆盖登记（在 scope.include 内） |
| `memory/authorization-receipt.CANDIDATE.json` | 更新覆盖登记、`A-03` 口径、冻结哈希 |
| `STATE.json` | `blocked` → `in_progress`，清 `blocking_reason`，不改 `qa_actor`、不改 `completed_gates` |
| `specs/CONTRACT_INDEX.yaml` | **本波零写入**；仅作"不得自造状态词汇"不变式校验 |
| `generated/` | 零手工编辑 |

## 预期红测

`W1-override-landing-test.py` 首次运行应为 **RED（exit 2）**：决议未落盘、`STATE.json` 仍 `blocked`、回执未更新。先写 `FAILURES.md` → 落盘修正 → 复跑绿。

## max_attempts 与判据

- `LOOP.yaml:43` `max_attempts_per_gate=5`；`record_gate.py` 按 revision 纪元计数。
- ACCEPT 需「ITER 红测 + 复跑绿 + 证据齐 + Gate 判定通过」；无红测不得 ACCEPT（R2 §5 `:182,187`）。
- 不代签、不记 `QA_PASS`、不提升 `gate_state.current`、不删 hard veto、不启用隔离资产。
