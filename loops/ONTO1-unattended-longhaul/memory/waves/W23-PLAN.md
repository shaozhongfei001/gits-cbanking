# W23｜Plan（F-06 路线 ① 点名授权落盘登记 + 解锁前置缺口复核；不解锁）

## Goal

Owner 邵钟飞按 `ONTO1-F06-ACTIVATION-AUTH-01` §6 模板点名授权路线 ①，并要求按 §7 顺序连续无人值守执行。开工核验发现授权原文中 `wave_unlock` 逐项点名范围为 `＿＿＿＿＿`（空白），且 D4 四项前置无可核对闭环证据。本波按 `loop-shared-memory`「清单外新 `HUMAN_GATE` 只写 `BLOCKED.md` 并停在合法状态，不向人类提问」与建议页 §6.1「不接受的授权形式：空白授权」，**只执行 §7 步骤 1 与步骤 2 的落盘覆盖登记部分**：登记 Owner 点名授权原文（PRESERVED）、出具 `AGENT_ISSUED` 缺口复核、把缺口写入 `BLOCKED.md`；**不**回执正式化、**不**改 `wave_unlock` 状态位、**不**解锁 `owner_activated`、**不**代签、**不**冒充。

## 角色与依据

- 角色：延续 `independent-qa-agent`（独立复核/登记角色，Baton `holder=independent_qa` 未交接，`parallel_allowed` 内且 active）。
- 授权原文（Owner 会话，2026-12-16）：采纳路线 ①、`wave_unlock` 范围留 `＿＿＿＿＿`、`hard veto` 三行与 `agent_must_not` 五条原文保留、`gateCeiling=DESIGN_APPROVED` 不变、`qa_attest.py` 通道不放宽、不填任何 AI 代签字段、V1~V9 与 `NOT_MET`/`INCONCLUSIVE` 处置按 D4 逐项核对后另行列明、按 §7 顺序连续无人值守执行。
- 缺口回源：
  - `docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md` §5（7 项点名模板）、§6.1（空白授权/口头默许/`NOT_EVALUATED` 当通过均不接受）、§7（授权后步骤 2/3 需逐项点名值）。
  - `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:2,9,131,133`：记录类型 `OWNER_REVIEW`、四席同一自然人（**不声称独立性成立**）、签署表由秘书处代填、`PASS_WITH_REQUIRED_CHANGES` + 1a「D2/D3/D4 签署前相应波次不得开工」、V1~V9 受理判定未执行。
  - `loops/ONTO1-ontology-split/evidence/review-submission-verdict.json`：仅 `signers=["邵钟飞"]`、`verdict_item1=PASS_WITH_REQUIRED_CHANGES`，无 V1~V9 逐项判定。
  - `docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md:10,26,46`：综合 `ACCEPTED`（受理判定），明确不是 Gate 结论/签署/`QA_PASS`、不构成 Wave 0 解锁。
  - `../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77`（D4）：四席独立具名 + 有效签署页 14 + V1~V9 ACCEPTED + `NOT_MET`/`INCONCLUSIVE` 处置，才重新讨论解锁。
  - `docs/governance/ONTO1-三方评审召集规则-DRAFT.md:134`：`APPROVE_WITH_CONDITIONS` 条件未全关不得计为通过（沿用 `PASS_WITH_REQUIRED_CHANGES` 口径）。
- 落盘载体选择：既有授权文档 `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` 的 sha256 `c091ed3b…4e` 已登记在正式回执 `artifacts[1]`，**不追加新段以免权威制品哈希漂移**；改用独立登记载体 + 候选回执追加 `ownerNamedAuthorization` 字段。

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W23-PLAN.md` / `W23-f06-authorization-gap-test.py` | 波次 ITER 计划与验收红测（含哈希与状态不变式） |
| `docs/dispatch/ONTO1-F-06-Owner点名授权落盘登记-V1.0.md` | Owner 授权原文逐字登记（含 `＿＿＿＿＿` 空白）、点名范围解析、不解锁结论、红线与非声明 |
| `evidence/W23-F06-UNLOCK-GAP-REVIEW.md` | `AGENT_ISSUED` 缺口复核（GAP-1~4 + 回源） |
| `memory/authorization-receipt.F-06.CANDIDATE.json` | 追加 `ownerNamedAuthorization`（verbatim、route、marker、`waveUnlockNamingBlank=true`）；`status` / `verdict` / 全 `PENDING` / 签名字段不变 |
| `evidence/W23-*` | 红测、`make check` 命令证据、复跑绿、23 波全量复跑 |

## 预期红测与判据

`W23-f06-authorization-gap-test.py` 首跑 RED（exit 2）：登记载体、缺口复核、候选回执点名字段、`W23-check`、红测登记/复跑绿留证缺失；不变式（正式回执 F-06 `DEFERRED`、`gateCeiling=DESIGN_APPROVED`、`STATE` 的 `qa_pass` / `w21_closure_complete`、`ROLE_BOARD.wave=W21`、`LOOP.yaml` 与授权文档哈希未漂移、`wave_unlock` 6 项 BLOCKED、`agent_must_not` 五条、hard veto 三行、冻结包 14 哈希、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`observations.json` 哈希、W17 四条落地态、形状/manifest/T-Box 哈希、W22 建议页与候选回执全 `PENDING`、人类签名字段为空）已 PASS。先写 `FAILURES.md` → 落登记载体/缺口复核/回执字段 → `make check` → 原测试复跑绿 → 证据/交接/阻塞/索引依据同步与四项校验。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

登记载体与缺口复核是**事实登记与独立判定记录**，不是回执正式化、不是 `ControlledAction`、不是签署页 14、不是 Gate ACCEPT。不改 `STATE.json`、`ROLE_BOARD.yaml`、`loops/ONTO1-ontology-split/LOOP.yaml`、`specs/`、`generated/`、既有正式/候选回执的授权范围与签名字段、`EVIDENCE.json.independent_qa`、`scripts/qa_attest.py`、`evidence/gk-ke-semantic-consumption/`、冻结包 14 与归档件；不填 `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA`、不代签、不冒充人类/委员会/四 Owner、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不提升 `gate_state.current`、不解锁 `owner_activated` / `wave_unlock`、不启用隔离资产、不宣称生产激活或生产就绪。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律如实披露、不计为通过；`INDEX_ABSENT` 如实声明；`hard veto` 三行与 `agent_must_not` 五条原文 PRESERVED；`qa_attest.py` 通道不放宽。
