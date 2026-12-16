# W2｜Plan（S1.5 合同先行链的可机读前置）

## Goal

在不越 `LOOP.yaml.scope.include`、不代签、不改 `specs/` 的前提下，把 S1.5 合同先行链的**可机读前置**做实：ADR 候选草案、合同影响面与合同源差分（候选、未应用）、阶段 Gate 判定表、材料哈希清单；以红测→复跑绿验证。

## 依据

- `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §6（Owner 点名决议覆盖 T-8 前置）、§7（架构 Findings P1~P6）。
- R2 §0 `:31`、§3 `:140-141`、§5 `:175-190`、§6 `:194-215`、§7 `:220-236`；`.codebuddy/rules/loop-shared-memory/RULE.mdc:78`。
- `AI_GUIDE.md:16,19`；`ONTO1-三方评审召集规则-DRAFT.md:26,137-151`（不引入新状态词汇、决议最小字段）。

## 合同影响面（本波）

| 对象 | 动作 | scope |
|---|---|---|
| `docs/dispatch/ONTO1-S1.5-ADR候选草案-V1.0-CANDIDATE.md` | 新建候选 ADR 草案（AI 起草，非已批准） | `docs/dispatch/` ✓ |
| `docs/dispatch/ONTO1-S1.5-合同影响面与合同源差分-V1.0-CANDIDATE.md` | 新建候选影响面 + 精确差分（**不应用**） | `docs/dispatch/` ✓ |
| `memory/waves/W2-S15-GATE-TABLE.md` | 阶段 Gate 判定表（P6 的"由 TL 以证据判定表代替"口径） | Loop 目录 ✓ |
| `memory/waves/W2-artifacts.json` | 材料 `sha256` 冻结清单 | Loop 目录 ✓ |
| `specs/CONTRACT_INDEX.yaml` | **零写入**（P1 scope 白名单 + P2 落地态词汇缺口未裁决） | 不在白名单 |
| `generated/` | 零手工编辑 | 只读 |

## 预期红测

`W2-readiness-test.py` 首次运行应为 **RED（exit 2）**：三份候选制品、阶段判定表、材料清单缺失，角色板仍 `BLOCKED`。先写 `FAILURES.md` → 落盘制品与四载体同步 → 复跑绿。

## max_attempts 与判据

- `LOOP.yaml:43` `max_attempts_per_gate=5`；R2 §3 阶段上限 S1.5=4。
- ACCEPT 需「本波 ITER 红测 + 复跑绿 + 证据齐 + Gate 判定通过」；无红测不得 ACCEPT。
- 不变式：不代签、不记 `QA_PASS`、不提升 `gate_state.current`、不删 hard veto 原文、不自造状态词汇、不越 scope、不启用隔离资产。
