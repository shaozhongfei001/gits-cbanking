# ONTO1-unattended-longhaul｜独立智能体复核报告

`INDEPENDENT_QA_AGENT_VERDICT=PASS`
`ACTOR=independent-qa-agent`
`SESSION=W10-INDEPENDENT-AGENT-SESSION-20261216`

- 判定角色：与 `implementation_actor=tech_lead` 完全不同的独立智能体会话，持 `independent_qa` Baton。
- 授权依据：`OWNER_OVERRIDE_20261216_SCOPE_QA`，见 `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:155-167`（§9）与 `loops/ONTO1-unattended-longhaul/memory/authorization-receipt.CANDIDATE.json` 的 `scope_qa_override_record`。
- 判定范围：只判「证据链完整性与独立角色 Gate 判定」，不判业务语义验收、不判投影生效、不判人类签署页。

> 本报告所有事实结论均回源到 `文件:行`（文件路径:行号）形式；未落盘到 `文件:行` 的推断一律不写入结论。

## 1. 实际执行的命令与退出码（本会话独立执行）

| # | 命令 | 退出码 | 关键输出 |
|---|---|---|---|
| 1 | `git status --short` / `git branch --show-current` / `git rev-parse HEAD` | 0 | `main`，`b72b8bb2775237a3237346122cde28ebe790fbf7` |
| 2 | `make evidence-check LOOP=ONTO1-unattended-longhaul` | 0 | `loop-guard: PASS` |
| 3 | `make memory-check LOOP=ONTO1-unattended-longhaul` | 0 | `loop-guard: PASS` |
| 4 | `make index-status` | 0 | `WARN F1 索引产物缺失`、`WARN F2 未记录 kertCommit`；`ua_index_gate: WARN`（`INDEX_ABSENT`，检索协议不可用，全部回源） |
| 5 | `.venv/bin/python loops/ONTO1-unattended-longhaul/memory/waves/W9-runtime-chain-test.py` | **2** | `W9-runtime-chain-test: FAIL (35/36)`；`FAILED_CHECKS=Loop 仍 in_progress 未阻塞` |
| 6 | `make check` | 0 | `gk-ke-gates: 22/23 通过（其中 1 项无法判定）`；`READINESS NOT MET: ['semantic-consumption']`；`INCONCLUSIVE: ['gate-injection-tests']` |
| 7 | `.venv/bin/python scripts/qa_attest.py --loop ONTO1-unattended-longhaul --actor independent-qa-agent --session W10-INDEPENDENT-AGENT-SESSION-20261216 --decision pass --evidence loops/ONTO1-unattended-longhaul/evidence/INDEPENDENT-QA-AGENT-REPORT.md` | 0 | 机读回执写入 `EVIDENCE.json.independent_qa.status=pass`、`STATE.json.status=qa_pass`、`qa_actor=independent-qa-agent`；留证 `evidence/W10-qa-attest-*.log` |
| 8 | `make check`（门禁提升后复验） | 0 | 留证 `evidence/W10-check-*.log` |

命令 5 的 exit 2 是本次独立复核**实际发现的问题**，见 §6.1：该波次测试断言 `STATE.json` 仍为 `in_progress`（`loops/ONTO1-unattended-longhaul/memory/waves/W9-runtime-chain-test.py:28`），而角色交接后状态已为 `ready_for_independent_qa`（`loops/ONTO1-unattended-longhaul/STATE.json:4`），属**状态口径未同步**，不是实现回归（35/36 项 PASS，含 33 项不变式与全部 W9 证据断言）。按本次授权边界，独立智能体不得修改任何 `W*test.py` 波次测试，故如实披露为待同步项，不自行修复。

命令 6 的 `semantic-consumption` 与 `gate-injection-tests` 口径按 `scripts/run_gates.py` 不计入 `make check` 门禁失败，但**不得计为通过**。

## 2. 逐项复核结论（回源到 `文件:行`）

| 复核项 | 结论 | 回源 |
|---|---|---|
| W1~W9 每波 ITER 红测（exit 2）与复跑绿（exit 0） | 齐备，见 §3 | `loops/ONTO1-unattended-longhaul/FAILURES.md:39-136`；`loops/ONTO1-unattended-longhaul/evidence/W*-ITER-*.log` |
| `FAILURES.md` 是否先登记 | 是：各波红测段与红测日志同时间戳，复跑绿时间戳均晚于红测段，且原记录保留不覆盖 | `loops/ONTO1-unattended-longhaul/FAILURES.md:3`（append-only / record-before-fix）、`:48-49,59,70,80-81,91,102,113,124,136` |
| `generated/` 是否只经 make | 是：仅 `generated/contract-catalog.json` 与 `generated/manifest.json` 两处增量，对应 5 条 `CTR-ONTO1-*` 与 3 个归一化制品；`make check` 的 `contract-check` exit 0、`contract_diff.py` 哈希一致 | `generated/manifest.json:40-42,108-112`；`Makefile:60`；`loops/ONTO1-unattended-longhaul/EVIDENCE.md:43,64` |
| hard veto 三行原文保留 | 是，逐行原文与 `W10-independent-test.py` 期望值一致 | `docs/governance/ONTO1-三方评审召集规则-DRAFT.md:36,62,79`；`loops/ONTO1-unattended-longhaul/memory/waves/W10-independent-test.py:23-27` |
| 四条 `migration_status` 未改 | 是，4 条均 `pending_kert_landing` | `specs/CONTRACT_INDEX.yaml:134,178,196,214` |
| 回执前 `qa_actor` 仍 null | 是（回执前状态） | `loops/ONTO1-unattended-longhaul/STATE.json:8` |
| 回执前 `EVIDENCE.json.independent_qa.status` 为 pending | 是 | `loops/ONTO1-unattended-longhaul/EVIDENCE.json:36-43` |
| 5 个 `CTR-ONTO1-*` 合同在册 | 是，且 `manifest.source_hashes` 与 `generated_hashes` 均有对应项 | `specs/CONTRACT_INDEX.yaml:1073,1090,1108,1122,1137`；`generated/manifest.json:40-42,108-112` |
| Baton 与角色板合规 | 是，`holder=independent_qa`，`parallel_allowed` 含 `independent-qa-agent`，`roles.independent_qa_agent.status=active` | `loops/ONTO1-unattended-longhaul/memory/ROLE_BOARD.yaml:8-9,20-33`；`memory/NEXT_SESSION.md:5` |
| `qa_attest.py` 机读通道未放宽 | 是，四项前置不变 | `scripts/qa_attest.py:30-43,47-54`；授权文档 §9 `:164` |
| 人类签名字段未伪造 | 是，`signedBy=null`、`attendees[].name` 5 项全 null、`namedIndependentQA=null` | `loops/ONTO1-unattended-longhaul/memory/authorization-receipt.CANDIDATE.json`；`scripts/onto1_signature_verify.py` 口径 |

## 3. W1~W9 ITER 红测 / 复跑绿清单（逐波核对日志首行与 `EXIT_CODE`）

| 波次 | 红测日志（exit 2） | 复跑绿日志（exit 0） | `FAILURES.md` 段 |
|---|---|---|---|
| W1 | `W1-ITER-red-override-landing-20261216T034919Z.log`（8/14） | `W1-ITER-green-override-landing-20261216T035058Z.log`（14/14） | `:39-48` |
| W2 | `W2-ITER-red-readiness-20261216T125514Z.log`（10/30） | `W2-ITER-green-readiness-20261216T125711Z.log`（35/35） | `:50-59` |
| W3 | `W3-ITER-red-contract-chain-20261216T131405Z.log`（13/19） | `W3-ITER-green-contract-chain-20261216T131511Z.log`（29/29） | `:61-70` |
| W4 | `W4-ITER-red-layered-20261216T131605Z.log`（11/24） | `W4-ITER-green-layered-20261216T131805Z.log` | `:72-80` |
| W5 | `W5-ITER-red-acceptance-20261216T133359Z.log`（11/24） | `W5-ITER-green-acceptance-20261216T133627Z.log`（65/65） | `:82-91` |
| W6 | `W6-ITER-red-consumption-20261216T134025Z.log`（15/29） | `W6-ITER-green-consumption-20261216T134209Z.log`（77/77） | `:93-102` |
| W7 | `W7-ITER-red-s4-20261216T134516Z.log`（34/39） | `W7-ITER-green-s4-20261216T134556Z.log`（47/47） | `:104-113` |
| W8 | `W8-ITER-red-scope-20261216T135228Z.log`（23/38） | `W8-ITER-green-scope-20261216T135337Z.log`（43/43） | `:115-124` |
| W9 | `W9-ITER-red-runtime-20261216T135505Z.log`（23/28）；另有 `W9-ITER-red-junit-20261216T135455Z.log`（exit 1，期望的 TDD 编译红测） | `W9-ITER-green-runtime-20261216T135607Z.log`（36/36）；`W9-ITER-green-junit-20261216T135525Z.log`（`BUILD SUCCESS` / `Tests run: 2, Failures: 0`） | `:126-136` |

（W0 两项红测及 W10 本波红测 `W10-ITER-red-independent-20261216T135732Z.log`（20/37，exit 2）亦在案，见 `loops/ONTO1-unattended-longhaul/FAILURES.md:5-24,138-146`。）

## 4. 开发侧证据与独立判定的分离

- **开发侧（tech_lead）证据**：`EVIDENCE.json.gates` 三门禁（`actor=tech_lead`、`actor_role=implementation`）、`EVIDENCE.md` 导航表、`W*-PLAN.md` / `W*-ITER-*.log` / 各类 `W*-ACCEPTANCE-TABLE.md` / `W*-S4-*-TABLE.md`，均为**候选 Proposal / 自检留证**，不构成 Gate ACCEPT 或验收结论（`loops/ONTO1-unattended-longhaul/EVIDENCE.json:5-34`；`EVIDENCE.md:3,8,33,55,67,69`）。
- **独立判定**：本报告、`W10-INDEPENDENT-AGENT-DECISION.md`、`qa_attest.py` 机读回执、`gate_state.current` 提升判定，由独立智能体会话出具，与实现侧分离；`qa_attest.py:32-33` 强制 `--actor != implementation_actor`，`STATE.json:7-8` 显示实现侧与判定侧身份分离。
- 开发侧判定表（`W5-ACCEPTANCE-TABLE.md:4`、`W6-S4-CONSUMPTION-TABLE.md:4`、`W7-S4-REHEARSAL-TABLE.md:4`）均自述「由开发侧建立证据载体，不代替独立 QA 判定」，本会话未把其中任何 `NOT_EVALUATED` 改写为通过。

## 5. 独立判定结论

在 §9 授权范围内，独立复核确认：W1~W9 每波 loop engineering（PLAN → ITER 红测 → 复跑绿）证据齐备、`FAILURES.md` 先登记、`generated/` 只经 make、hard veto 三行原文与四条 `migration_status` 未改、5 个合同在册且哈希一致、Baton/角色板与 `qa_attest.py` 通道合规。据此以独立智能体自身身份给出 `INDEPENDENT_QA_AGENT_VERDICT=PASS`，经 `qa_attest.py` 机读写入，并按 A-09 上限完成门禁提升判定。

**该 PASS 的边界**：仅表示「证据链完整性 + 独立角色 Gate 判定」这一控制面动作完成；**不表示** S5 语义验收通过、投影生效、选项 B 生效、生产就绪或委员会批准。

## 6. 仍未闭合项（一律不得计为通过）

| 项 | 现状 | 回源 |
|---|---|---|
| `semantic-consumption` | 由独立执行者 G-1 判定的**既有 `NOT_MET`**（`make check` 输出 `gk-ke-semantic-consumption: NOT_MET` / `READINESS NOT MET`）；汇总脚本只汇总不代判，AI 不得改写独立判定目录 | `scripts/gk_ke_semantic_consumption.py:264-287`；`evidence/gk-ke-semantic-consumption/INDEPENDENT-JUDGEMENT-S1-S5-V1.0.md`；`loops/ONTO1-unattended-longhaul/memory/waves/W6-S4-CONSUMPTION-TABLE.md:30`；`W5-ACCEPTANCE-TABLE.md:53` |
| `gate-injection-tests` | `INCONCLUSIVE`（`make check` 口径，当前环境不具备验证条件） | `loops/ONTO1-unattended-longhaul/EVIDENCE.md:33`；`W5-ACCEPTANCE-TABLE.md:54`；`W7-S4-REHEARSAL-TABLE.md:20` |
| CQ1~CQ6 / R1~R9 | 15 项全部 `NOT_EVALUATED`，不构成 S5 验收结论；本机 `pyshacl=False`、Jena `ShaclValidator` 未执行 | `loops/ONTO1-unattended-longhaul/memory/waves/W5-ACCEPTANCE-TABLE.md:11-30,39,55`；`EVIDENCE.md:69` |
| 运行时 A-Box 个体 | 仍为 0（`shadow` 阶段守卫返回确定性占位计数），5 条 `semanticQueries` 从未执行 | `loops/ONTO1-unattended-longhaul/memory/waves/W9-PLAN.md:29`；`W8-PLAN.md:14`（`../Leibniz-KERT/specs/ontology/PROVENANCE.md:66`）；`FAILURES.md:136` |
| 投影合同 / KERT 权威实例 | `NOT_EFFECTIVE`，仅 `CANDIDATE` 定义与投影实例落盘；S4 钉值/绑定/回滚步骤一律 `NOT_EVALUATED` | `loops/ONTO1-unattended-longhaul/memory/waves/W6-S4-CONSUMPTION-TABLE.md:10-14,20-23,29`；`W7-S4-REHEARSAL-TABLE.md:14,22` |
| `owner_activated` | `BLOCKED`（实现 + 独立 QA + 全部必要 Owner 决议 + 激活签署） | `loops/ONTO1-ontology-split/LOOP.yaml:60`；`W6-S4-CONSUMPTION-TABLE.md:32` |
| `e2e-owner` 对「回滚预案可复现」复核 | `NOT_EVALUATED` / `HUMAN_GATE` | `loops/ONTO1-unattended-longhaul/memory/waves/W7-S4-REHEARSAL-TABLE.md:13`；`EVIDENCE.md:55` |
| `forbidden_now` / `wave_unlock` 历史文本 | 门禁提升后**仍未解锁、未删除、未改写**（`forbidden_now` 首项仍为「标 DESIGN_APPROVED / FROZEN」，`wave_0`/`owner_activated` 仍 `BLOCKED`） | `loops/ONTO1-ontology-split/LOOP.yaml:22-31,53-60` |

### 6.1 本次独立复核发现的问题（如实披露，未自行修复）

- `W9-runtime-chain-test.py` 在角色交接后重跑为 exit 2（35/36），唯一失败项 `Loop 仍 in_progress 未阻塞`，根因是波次测试状态口径未随 `STATE.json:4` 的 `in_progress` → `ready_for_independent_qa` → `qa_pass` 同步（`loops/ONTO1-unattended-longhaul/memory/waves/W10-PLAN.md` 「既有波次测试口径同步 → 全量复跑绿」）。此为**开发侧待同步项**，不得计为全量复跑绿；亦不构成实现缺陷回归。按本次授权「不得修改任何 `W*test.py` 波次测试」的边界，独立智能体不代为实现侧同步。
- `make index-status` 为 `INDEX_ABSENT`（WARN F1/F2），全部结论按 `code-fact-index` 规则回源到 `文件:行`，未使用派生索引充当事实。

### 6.2 口径声明

`NOT_EVALUATED`、`INCONCLUSIVE`、`NOT_EFFECTIVE`、`NOT_MET`、`BLOCKED` **不得计为通过**；不得宣称生产就绪、架构委员会批准、选项 B 已生效或任何国标符合性表述；不记 `ARCHITECTURE_COMMITTEE_APPROVED`、不启用隔离资产、不单人将候选资产提升为 ACTIVE、不伪造人类签名或姓名（`signedBy` / `attendees[].name` 仍为 `null`）。

## 7. 非声明

本报告不新增状态词汇、不改合同 SSOT、不改治理判据、不代人类签署、不签发验收通过或委员会批准、不宣称投影生效或生产就绪；`gate_state.current` 的提升依据与边界另见 `loops/ONTO1-unattended-longhaul/memory/waves/W10-INDEPENDENT-AGENT-DECISION.md`（`AGENT_ISSUED`）。
