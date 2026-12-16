# W2｜阶段 Gate 证据判定表（架构 Finding P6 的候选处置：由 TL 落判定表代替新增门禁）

> 背景：`LOOP.yaml:22-41` 只登记 `contract_generate` / `contract_check` / `security_check` 三个机读门禁；`scripts/record_gate.py:50-52` 只接受 `LOOP.yaml.gates` 中的 id，故 R2 §3 的 S1.5/S2~S7 阶段 Gate **没有机读命令**。
> 处置：**不改 `LOOP.yaml.gates`、不新增治理判据**，改由本判定表逐阶段给出「可机读命令/证据路径/判据/判定角色/记录类型」，作为阶段 ACCEPT 的证据载体。本表是候选 Proposal，不构成 Gate 提升、不构成任何 PASS 签署。

| 阶段 | 可机读命令 / 证据路径 | 判据（回源） | 判定角色 | 记录类型 |
|---|---|---|---|---|
| `S1.5` | `make generate` / `make check` / `make contract-verify`；`memory/waves/W2-readiness-test.py`；`W2-artifacts.json`；`evidence/W2-ITER-*.log` | R2 §3 `:140`：已批准 ADR + T-8 记录（前置已由 `OWNER_OVERRIDE_20261216` 覆盖）+ `CONTRACT_INDEX` 变更 + generate/check；`AI_GUIDE.md:16` 合同先行 | `record_gate.py`（三门禁）+ `evidence-steward`（判定表） | `DEV_SELF_CHECK_PASS` 口径的开发侧记录，**不得记 `QA_PASS`** |
| `S2` | `make check`；`scripts/onto1_*` 五条件相关检查；`scripts/ua_index_gate.py`；`evidence/` 汇总 | R2 §3 `:142` 五条件 G5 模板 + T-1~T-10 hard veto 归属表；`ONTO1-Wave1独立语义契约库五条件落地方案-DRAFT.md` §9 | `evidence-steward` barrier 哈希汇总 | 证据登记（非 PASS 签署） |
| `S3` | `make backend-test` / 合同测试 / `make check` / `make index-status` / `make index-gate-tests` | R2 §3 `:143`；`.codebuddy/rules/backend-local/RULE.mdc:8` JaCoCo ≥80% | `feature-pilot` 自测 + `e2e-owner` 复核 | `DEV_SELF_CHECK_PASS` |
| `S4` | `make contract-verify`；双侧钉值与回滚预案复现日志；T-8 决议记录 / 投影生效登记 | R2 §3 `:144` 回滚预案可复现；`owner_activated` 仍 BLOCKED | `e2e-owner` | 证据登记 |
| `S5` | 08 号 CQ 矩阵 / R1~R9 判定表；Jena `ShaclValidator` 正反例；覆盖率证据 | R2 §3 `:145`；演练器自创编号一律 `NOT_EVALUATED` | `independent-qa`（仅独立角色） | `QA_PASS` **仅独立 QA 可记** |
| `S6` | 独立 QA 报告；四 Owner 分域激活材料汇总 | R2 §3 `:146`；`AI_GUIDE.md:21` | `independent_qa` / Owner | `QA_PASS` 由独立自然人；四 Owner 签署为 `HUMAN_GATE` |
| `S7` | `make evidence-check LOOP=..` / `make memory-check LOOP=..` / `make index-status`；归档清单 | R2 §3 `:147`；`AI_GUIDE.md:42-44` 收工协议 | `evidence-steward` + `tech-lead` | 收工声明 + Baton 交接 |

## 与 `record_gate.py` 的关系

- 三门禁仍由 `scripts/record_gate.py` 执行并写 `EVIDENCE.json` / `memory/waves/W0-ITER.md`；`max_attempts_per_gate=5`、失败自动先写 `FAILURES.md`、evidence 输出哈希由 `loop_guard.py` 校验（`scripts/record_gate.py:63-117`）。
- 本表**不**调用 `record_gate.py` 执行阶段 Gate（其 `--gate` 参数要求 id 存在于 `LOOP.yaml.gates`）；阶段 ACCEPT 以本表 + 证据哈希 + `make evidence-check`/`memory-check` 为准。
- 每波仍执行 `PLAN → ITER 红测 → 定位 → 修复 → 复跑`；**无 ITER 红测不得 ACCEPT**（R2 §5 `:182,187`）。
- 判定表不提升 `gate_state.current`；`gateCeiling=DESIGN_APPROVED` 与 A-09 形式化触发条件（ITER 红测 + 复跑绿 + 证据齐 + Gate 判定通过）另行适用。

## 非声明

本表不新增状态词汇、不改合同 SSOT、不改治理判据、不代签、不记 `QA_PASS`、不宣称选项 B 已生效；P6 的另一种处置（点名补登阶段 Gate 命令）仍保留为 Owner 裁决选项。
