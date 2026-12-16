# W0｜Plan

## Goal

执行LOOP中受控门禁并保留可复核证据。

## Gates

以 `LOOP.yaml.gates` 为唯一命令源；禁止复制后漂移。

## W0 本波 loop engineering 计划（2026-12-16，R2 启动会话）

依据：R2 提示词 §0/§3/§5/§6/§7（`:175-236`）、`.codebuddy/rules/loop-shared-memory/RULE.mdc:78`（每波 PLAN → ITER → max_attempts，无 ITER 红测不得 ACCEPT）。

| 项 | 内容 |
|---|---|
| 角色 | `tech_lead`（Supervisor / TL）；本会话不切换 Feature Pilot / E2E Owner，秘书处动作限于记账 |
| Baton | `tech_lead`（`memory/ROLE_BOARD.yaml:8`、`NEXT_SESSION.md:6` 一致） |
| 权威/记忆 | 已读 `AI_GUIDE.md`、`specs/BASELINE_INDEX.yaml`、`specs/CONTRACT_INDEX.yaml`、`LOOP.yaml`、`STATE.json`、`EVIDENCE.md`、`NEXT_SESSION.md`、`ROLE_BOARD.yaml`、`BLOCKED.md`、R2 §0~§11 |
| 索引候选面 | `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；索引未覆盖，全部回源 `文件:行`，落 `memory/INDEX_BASIS.md` |
| 模型路由 | `HIGH_MODEL=hy4std`、`LOW_MODEL=hy4flash`（R2 §6 `:194`）；triage 明细落 `memory/MODEL_ROUTING.md` |
| 阶段顺序 | S0（已完成的幂等复核）→ S1（合同与基线冻结准备）→ S1.5（选项 B 权威迁移 Gate）；`for stage in [S0,S1,S1.5,S2,...]`（R2 §7 `:221`） |

### 合同影响面清单（contract-steward 口径，合同先行）

| 合同 / 权威源 | 现状（回源） | 本波动作 |
|---|---|---|
| `specs/CONTRACT_INDEX.yaml:132-134` CTR-DATA-002 | `migration_target: Leibniz-KERT` / `migration_adr: ADR-0018` / `migration_status: pending_kert_landing` | 只读核对，**零写入** |
| `specs/CONTRACT_INDEX.yaml:176-178` CTR-MAP-001 | 同上 | 只读核对，零写入 |
| `specs/CONTRACT_INDEX.yaml:194-196` CTR-DATA-003 | 同上 | 只读核对，零写入 |
| `specs/CONTRACT_INDEX.yaml:212-214` CTR-DATA-004 | 同上 | 只读核对，零写入 |
| 选项 B 权威迁移所需的合同源变更 | `explicit_migration`；前置为已批准 ADR + T-8 数据平台方书面同意回执（`ONTO1-三方评审召集规则-DRAFT.md:36,62,79`） | **不发起**：前置未齐，且 R2 §11 `:264` 要求 S1 及以后开发另行点名 |
| `generated/**` | 由 `make generate` 生成，哈希由 `make check` 校验 | 不手工编辑 |

### 预期红测（PLAN 阶段写明，ITER 阶段实测）

1. `python3 scripts/onto1_wave0_readiness.py --gate`：该门禁自述 `--gate` 在 G-1 前**期望 FAIL（exit 2）**，R6（D3 签署件）/ R7（`gate_state.current` 离开 `RETURN_TO_HLD`）必然 `NOT_READY`（`scripts/onto1_wave0_readiness.py:9-12,34-35`）。
2. S1.5 合法前置核验：ADR 批准、T-8 书面同意回执、`CONTRACT_INDEX.yaml` 权威条目变更、`make generate`/`check` 产物、数据所有者授权（R2 §3 `:140`、§0 `:39`）。预期结论 `NOT_EFFECTIVE` / `BLOCKED`。

### max_attempts 与 ACCEPT 判据

- 上限：`LOOP.yaml:43` `max_attempts_per_gate=5`；R2 §3 阶段上限 S0=3 / S1=3 / S1.5=4。超限或遇 `HUMAN_GATE` ⇒ `memory/BLOCKED.md` + 停止在合法状态（R2 §5 `:184-189`）。
- ACCEPT 仅当「本波存在 ITER 红测记录 + 复跑绿 + 证据齐 + Gate 判定通过」；**无 ITER 红测不得 ACCEPT**。
- 本波禁止：代签、提升 `gate_state.current`、记 `QA_PASS` / `DEV_SELF_CHECK_PASS`（治理签署口径）、宣称选项 B 已生效、伪造 T-8 同意、删除或改写 hard veto、手改 `generated/`、越 `LOOP.yaml.scope`。
