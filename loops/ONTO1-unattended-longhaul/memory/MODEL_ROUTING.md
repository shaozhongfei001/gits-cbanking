# ONTO1-unattended-longhaul｜模型路由仲裁（R2 §6/§7）

| 项 | 值 |
|---|---|
| 档位 | `HIGH_MODEL=hy4std`（Hy4）；`LOW_MODEL=hy4flash`（R2 §6 `:194`，Owner 2026-12-16 已点名，`hy4flash-free` 不选） |
| 评分维度 | 合同源变更 3 / 跨模块跨仓 2 / 不可逆或高权威写入 2 / 需多源推理或架构取舍 2 / 证据链与 Gate 判定 1；**≥5 → `hy4std`；<5 → `hy4flash`** |
| 协议 | 先由 `LOW_MODEL` triage 打分并给 ≤10 行回源摘要；`hy4std` 只复核 4~6 分边界样本及 ≥7 分任务；成本约束低模型占比 ≥70% |
| 索引新鲜度 | `INDEX_ABSENT`（索引未覆盖，回源摘要以 `文件:行` 给出） |

## W0 子任务 triage（本波）

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W0-01 开场三项命令 / Baton / STATE 核对 | 1 | `hy4flash` | 机械读取 | ~2k |
| W0-02 `make index-status` / 回源定位 / 命名格式检查 | 2 | `hy4flash` | 机械定位 | ~2k |
| W0-03 哈希清单 / 证据字段 / 清单勾选 | 1 | `hy4flash` | 机械填充 | ~1k |
| W0-04 `make generate` / `make check` / `memory-check` / `evidence-check` 执行与摘要 | 2 | `hy4flash` | 命令执行摘要 | ~3k |
| W0-05 测试日志摘要 / `FAILURES.md` 草稿 / 共享记忆机械追加 / 幂等跳过 | 2 | `hy4flash` | 机械追加 | ~3k |
| W0-06 PLAN / Mermaid / 产物清单排版 | 2 | `hy4flash` | 排版 | ~2k |
| W0-07 合同影响面清单与兼容级别判定（`CONTRACT_INDEX.yaml` 4 条 `pending_kert_landing`） | 6 | `hy4std` | 合同源变更 3 + 跨仓 2 + 证据 1；边界样本 | ~6k |
| W0-08 **S1.5 选项 B 权威迁移**：ADR / T-8 书面同意回执核验 / 目标形态取舍 | 9 | `hy4std` | 合同 3 + 跨仓 2 + 高权威写入 2 + 架构取舍 2；hard veto 不得改写 | ~8k |
| W0-09 Gate ACCEPT/REJECT 判定复核、复杂度仲裁 | 9 | `hy4std` | Gate 判定 + 多源推理 | ~5k |
| W0-10 ITER 红测根因分析（`wave0_readiness --gate` 期望 exit=2） | 8 | `hy4std` | 红测根因（仅 1 次尝试，未触发 >2 次重试） | ~4k |

- 低模型子任务 6/10 = 60%（**未达 ≥70% 目标**）；原因：本波含 S1.5 高权威前置核验与 Gate 复核，高模型任务占比结构性偏高，如实登记，不做降档凑数，也不把边界样本静默降级。
- **调用计数诚实性**：本会话由单一 Supervisor（`tech_lead`）执行，未派生具名子模型会话；上表为按 R2 §6 完成的 triage 分档与估算，**不是伪造的实际模型调用日志**。实际门禁/校验命令经本地 shell 执行，输出落 `evidence/`。

## W2 子任务 triage（本波）

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W2-01 开场三项 / Baton / STATE 核对 | 1 | `hy4flash` | 机械读取 | ~2k |
| W2-02 `make index-status` / 回源定位 / 格式检查 | 2 | `hy4flash` | 机械定位 | ~2k |
| W2-03 `sha256` 材料清单 / 证据字段 / 清单勾选 | 1 | `hy4flash` | 机械填充 | ~2k |
| W2-04 红测/复跑日志摘要 / `FAILURES.md` 草稿 / 共享记忆机械追加 | 2 | `hy4flash` | 机械追加 | ~3k |
| W2-05 判定表 / 差分文档排版 | 2 | `hy4flash` | 排版 | ~3k |
| W2-06 合同影响面与兼容级别（四条 `explicit_migration` + 精确差分） | 6 | `hy4std` | 合同源变更 3 + 跨仓 2 + 证据 1 | ~7k |
| W2-07 ADR 候选草案（选项 B 目标形态 + P1~P6 冲突处置） | 9 | `hy4std` | 合同 3 + 跨仓 2 + 高权威 2 + 架构取舍 2 | ~9k |
| W2-08 阶段 Gate 判定表（P6 处置）与 Gate ACCEPT 复核 | 9 | `hy4std` | Gate 判定 + 多源推理 | ~5k |

- 低模型子任务 5/8 = 62.5%（**仍未达 ≥70% 目标**）；原因同 W0：本波含 ADR / 合同源差分 / Gate 判定等高权威任务，如实登记，不降档凑数。
- 调用计数诚实性：本波同 W0/W1，由单一 Supervisor 执行，未派生具名子模型会话；上表为 triage 分档与估算，非伪造的模型调用日志。已完成 Gate 幂等跳过，未重复 `record_gate.py`。

## W5 子任务 triage（本波）

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W5-01 开场三项 / Baton / 载体状态复核 / `index-status` | 2 | `hy4flash` | 机械读取与定位 | ~3k |
| W5-02 `make generate` / `check` / `contract-verify` / `index-gate-tests` 执行与日志摘要 | 2 | `hy4flash` | 命令执行摘要 | ~4k |
| W5-03 夹具校验器 / 红绿日志摘要 / `FAILURES.md` 草稿 / 载体机械追加 | 2 | `hy4flash` | 机械追加 | ~4k |
| W5-04 判定表 / 波次证据导航排版 | 2 | `hy4flash` | 排版 | ~3k |
| W5-05 SHACL 形状合同源与 `CTR-ONTO1-SHACL-001` 注册、兼容级别 | 6 | `hy4std` | 合同源变更 3 + 跨仓 2 + 证据 1 | ~7k |
| W5-06 CQ/R 冻结判据映射与「不得当通过」口径裁定 | 9 | `hy4std` | 多源推理 + Gate 判定 + 高权威口径 | ~6k |

- 低模型子任务 4/6 = 66.7%（**仍未达 ≥70% 目标**）；原因同前几波：本波含形状合同注册与冻结判据映射，如实登记，不降档凑数。
- 调用计数诚实性：本波同 W0~W4，由单一 Supervisor（`tech_lead`）执行，未派生具名子模型会话；上表为 triage 分档与估算，**不是伪造的实际模型调用日志**。已完成 Gate 幂等跳过，未重跑 `record_gate.py`。

## W6 子任务 triage（本波）

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W6-01 开场 / 载体复核 / `index-status` / 查重 | 2 | `hy4flash` | 机械读取与定位 | ~3k |
| W6-02 `make generate` / `check` / `contract-verify` 执行与日志摘要 | 2 | `hy4flash` | 命令执行摘要 | ~3k |
| W6-03 夹具校验器 / 红绿日志摘要 / `FAILURES.md` 草稿 / 载体机械追加 | 2 | `hy4flash` | 机械追加 | ~4k |
| W6-04 处置表 / 证据导航排版 | 2 | `hy4flash` | 排版 | ~3k |
| W6-05 授权投影合同源与 `CTR-ONTO1-PROJECTION-001` 注册、兼容级别 | 6 | `hy4std` | 合同源变更 3 + 跨仓 2 + 证据 1 | ~7k |
| W6-06 S4 钉值/回滚/人类门口径裁定与 scope 边界判定 | 9 | `hy4std` | 多源推理 + Gate 判定 + 高权威口径 | ~6k |

- 低模型子任务 4/6 = 66.7%（**仍未达 ≥70% 目标**）；原因同前几波，如实登记，不降档凑数。
- 调用计数诚实性：本波同 W0~W5，由单一 Supervisor（`tech_lead`）执行，未派生具名子模型会话；上表为 triage 分档与估算，**不是伪造的实际模型调用日志**。

## W7 子任务 triage（本波）

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W7-01 开场 / 载体复核 / `index-status` / 只读钉值定位 | 2 | `hy4flash` | 机械读取与定位 | ~2k |
| W7-02 `make check` 执行与日志摘要 / 红绿日志 / `FAILURES.md` 草稿 | 2 | `hy4flash` | 命令执行与机械追加 | ~3k |
| W7-03 对照表 / 证据导航排版 / 载体机械同步 | 2 | `hy4flash` | 排版与追加 | ~3k |
| W7-04 回滚演练确定性设计（钉值、漂移注入、重放哈希） | 6 | `hy4std` | 多源推理 + 证据链（不写 scope 外代码） | ~6k |
| W7-05 S4 判据与 `HUMAN_GATE` 收口口径裁定 | 9 | `hy4std` | Gate 判定 + 高权威口径 | ~5k |

- 低模型子任务 3/5 = 60%（**未达 ≥70% 目标**）；本波含 Gate 收口裁定，如实登记，不降档凑数。
- 调用计数诚实性：本波同 W0~W6，由单一 Supervisor（`tech_lead`）执行，未派生具名子模型会话；上表为 triage 分档与估算，**不是伪造的实际模型调用日志**。

## W8~W10 子任务 triage

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W8/W9/W10 开场 / 载体复核 / 命令执行与日志摘要 / 载体机械同步 | 2 | `hy4flash` | 机械读取、执行与排版 | ~10k |
| W8 点名授权覆盖范围裁定（§3.2(1)、`agent_must_not`、scope 四项） | 9 | `hy4std` | 高权威治理口径 + 多源推理 | ~8k |
| W9 运行时装配边界（不新增合同、复用既有 Port/守卫/目录） | 6 | `hy4std` | 跨模块 + 证据链 | ~6k |
| W10 独立角色判定与回执通道、A-09 形式化触发条件复核 | 9 | `hy4std` | Gate 判定 + 高权威口径 | ~8k |

- 低模型占比因本批次以治理裁决与 Gate 判定为主，未达 ≥70% 目标，如实登记，不降档凑数。
- 调用计数诚实性：W8/W9 由单一 Supervisor 执行；**W10 实际派生了一个独立智能体会话**（`independent-qa-agent`，Agent ID `agent-bcc47a75-7b96-4a9e-857f-d1d3ea37bb60`）完成独立复核、报告、判定记录与 `qa_attest.py`，不是伪造的调用日志；其余行仍为 triage 分档与估算。

## 回源摘要（≤10 行，供高模型复核，不喂全仓）

1. `specs/CONTRACT_INDEX.yaml:132-134,176-178,194-196,212-214`：4 条合同已登记 `migration_target: Leibniz-KERT` / `migration_status: pending_kert_landing`。
2. `docs/governance/ONTO1-三方评审召集规则-DRAFT.md:36,62,79`：T-8 数据投影合同生效；数据平台方对 L1 实例权威/投影生效持 hard veto。
3. `loops/ONTO1-ontology-split/LOOP.yaml:18-19`：`gate_state.current=RETURN_TO_HLD`，`wave_1/2/3`、`owner_activated` BLOCKED。
4. `loops/ONTO1-ontology-split/memory/OWNER-DECISIONS-2026-09-21-LANDING.md:342-348`：选项 B 为目标态登记，非生效声明；生效前置五项。
5. `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md:39,140,189,262,264`：S1.5 定义、HUMAN_GATE、S1 及以后开发需另行点名。
6. `loops/ONTO1-unattended-longhaul/LOOP.yaml:22-47`：三门禁与 `max_attempts_per_gate=5`、失败先记录。
7. `scripts/record_gate.py:63-117`：ITER 计数、`FAILURES.md` 自动登记、证据哈希。
8. `scripts/onto1_wave0_readiness.py:9-12,34-35`：`--gate` 期望 exit=2，R6/R7 为 HUMAN_GATE 型 NOT_READY。
9. `AI_GUIDE.md:13-22` / `.codebuddy/rules/workspace/RULE.mdc` §2-3：合同 SSOT、生成物只读、AI 只产候选。
10. `loops/ONTO1-unattended-longhaul/memory/BLOCKED.md:18-27`：既有阻塞项与合法状态。

## W11 子任务 triage

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W11 开场 / 载体复核 / 命令执行与日志摘要 / 证据同步 | 2 | `hy4flash` | 机械读取、执行与排版 | ~12k |
| W11 SHACL 形状与 Jena 报告语义分析（`sh:node` / `sh:resultMessage` / 遮蔽判定） | 8 | `hy4std` | 跨引擎行为 + 合同语义推理 | ~9k |
| W11 设计不合理点裁定与 W12 合同先行候选边界 | 8 | `hy4std` | 高权威口径 + 影响面 | ~5k |

- 调用计数诚实性：W11 由单一 Supervisor 会话以 `adapter-engineer` 角色执行，**未**派生子智能体会话；上表为 triage 分档与估算，非伪造调用日志。低模型占比未达 ≥70% 目标，如实登记，不降档凑数。

## W12 子任务 triage

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W12 开场 / 生成链执行 / 日志与证据同步 / 12 波全量复跑 | 2 | `hy4flash` | 机械执行与排版 | ~10k |
| W12 合同先行顺序裁定（源 → generate → check → 实现）与 note 同步边界 | 9 | `hy4std` | 高权威合同 SSOT 口径 | ~7k |
| W12 遮蔽修复方案（`sh:targetClass` vs 属性路径提升）与 revision 口径 | 8 | `hy4std` | 跨引擎/合同推理 + 影响面 | ~7k |

- 调用计数诚实性：W12 由单一 Supervisor 会话以 `adapter-engineer` 角色执行，未派生子智能体会话；上表为 triage 分档与估算。低模型占比未达 ≥70% 目标，如实登记。

## W13 子任务 triage

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W13 开场 / 命令执行 / 日志与证据同步 / 13 波全量复跑 | 2 | `hy4flash` | 机械执行与排版 | ~10k |
| W13 运行时复用路径裁定（既有 OntologyPort/Adapter，不新增接口） | 8 | `hy4std` | 跨模块 + 合同/红线边界 | ~7k |
| W13 口径区分（受控候选数据图 vs 生产运行时个体仍 0） | 8 | `hy4std` | 防止证据外推为生效 | ~5k |

- 调用计数诚实性：W13 由单一 Supervisor 会话以 `adapter-engineer` 角色执行，未派生子智能体会话；上表为 triage 分档与估算。低模型占比未达 ≥70% 目标，如实登记。

## W14 子任务 triage

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W14 角色切换开场 / 复核命令执行 / 14 波全量复跑 / 证据同步 | 2 | `hy4flash` | 机械执行与排版 | ~10k |
| W14 独立复核裁定（W11~W13 证据链、生效条件核对、红线不变式） | 9 | `hy4std` | Gate 判定 + 高权威口径 | ~9k |
| W14 目标态未生效判定与剩余人类门清单 | 9 | `hy4std` | 治理边界 + 多源推理 | ~7k |

- 调用计数诚实性：W14 由单一独立智能体会话以 `independent-qa-agent` 身份执行（与 `implementation_actor` 及 W11~W13 实现角色分离），未派生其它子智能体；上表为 triage 分档与估算。低模型占比未达 ≥70% 目标，如实登记。

## W15 子任务 triage

| 子任务 ID | 分数 | 模型 | 理由 | token 估算 |
|---|---|---|---|---|
| W15 开场 / 命令执行 / 哈希同步 / 证据排版 | 2 | `hy4flash` | 机械执行与排版 | ~8k |
| W15 剩余 5 项生效前置的授权项设计（F-01~F-08）与覆盖边界 | 9 | `hy4std` | 高权威治理口径 + 多源推理 | ~9k |
| W15 架构 Findings P7~P12 与最小采纳组合、授权模板 | 9 | `hy4std` | 跨仓/跨门禁推理 + 红线约束 | ~10k |

- 调用计数诚实性：W15 由单一 `independent-qa-agent` 会话执行，未派生子智能体；上表为 triage 分档与估算。低模型占比未达 ≥70% 目标，如实登记。
