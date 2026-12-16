# W19｜Plan（独立判定：CQ/R 15 项、semantic-consumption、e2e-owner 复核）

## Goal

按 `OWNER_OVERRIDE_20261216_FINAL` 的 F-05 / F-08 与建议页 §5：由**点名独立智能体角色**（沿用 §9 口径，以自身身份）出具 `AGENT_ISSUED` 判定记录，逐项判 CQ1~CQ6 / R1~R9 共 15 项、按 F-08 口径处置 `semantic-consumption` (`NOT_MET`) 与 `gate-injection-tests` (`INCONCLUSIVE`)、并复核回滚预案可复现判据。判定必须基于回源证据，不得把 `NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_MET` 刷成通过。

## 角色与依据

- 角色：`independent-qa-agent`（独立智能体会话，与 `implementation_actor=tech_lead` 不同；`ROLE_BOARD.yaml` `independent_qa_agent.status=active`，授权文档 §9）。以**自身角色身份**出具判定与回执；**不冒充**人类、委员会或四 Owner，不填 `signedBy` / `attendees[].name` / `namedIndependentQA`。
- 授权：F-05 `GRANTED`（独立执行者判 15 项、G-1 重判 `semantic-consumption`、`e2e-owner` 复核回滚预案）；F-08 `GRANTED`（`INCONCLUSIVE` / `NOT_MET` 作为已知不可解锁项如实披露、不计入生效判据，不改判定载体、不得刷成 PASS）；F-12 沿用 W10 `AGENT_ISSUED` 回执，`scripts/qa_attest.py:20-56` 通道不放宽。
- 判定载体回源：`W5-ACCEPTANCE-TABLE.md`（15 项冻结判据与 `NOT_EVALUATED` 判定列）；`W6-S4-CONSUMPTION-TABLE.md`；`W7-S4-REHEARSAL-TABLE.md`（`e2e-owner` 复核仍 `NOT_EVALUATED`）；`specs/BASELINE_INDEX.yaml:64-67` `explicit_non_claims` 含 `QA_INDEPENDENT_SIGNOFF`；`scripts/gk_ke_semantic_consumption.py:264-287`（G-1 只汇总不代判）与 `:105-112`（`KERT_LLM_*` 配置）；`scripts/gate_injection_tests.py:799-813`（pending ⇒ INCONCLUSIVE）。
- 可用证据（W11~W18）：Jena SHACL 原生验证（`W11-SHACL-NATIVE-TABLE.md`）、合同先行链（`W12-CONTRACT-FIRST-TABLE.md`）、受控候选数据图加载/计数（`W13-RUNTIME-ABOX-TABLE.md`）、W17 权威源与落地态、W18 双侧钉值门禁（`W18-DUAL-PIN-TABLE.md`）。
- 红线：`AI_GUIDE.md:13-22`；`loop-shared-memory` 每波 PLAN → ITER → max_attempts；无 ITER 红测不得 ACCEPT；失败先写 `FAILURES.md`；`INDEX_ABSENT`。

## 判定口径（预先声明，避免把缺口写成通过）

| 判据类 | 允许结论 |
|---|---|
| CQ1~CQ6 / R1~R9（15 项） | 逐项按冻结判据回源核对；证据不足则 `NOT_EVALUATED`（写明缺口），具备可复算执行证据才可 `PASS`（不得由开发侧证据外推） |
| `semantic-consumption` | `NOT_MET` 保持；按 F-08 如实披露、不计入生效判据；不改写 `evidence/gk-ke-semantic-consumption/observations.json` |
| `gate-injection-tests` | `INCONCLUSIVE` 保持；按 F-08 如实披露、不计入生效判据；不刷成 PASS |
| 回滚预案可复现复核 | 独立智能体以自身身份复核 W18 门禁与 W7 轨迹，出具 `AGENT_ISSUED` 结论（受控夹具内可复现 ≠ S4 消费切换生效） |
| S5 验收 / `QA_PASS` | 不得记；15 项未全部 `PASS` ⇒ `NO_S5_ACCEPTANCE` |

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W19-PLAN.md` / `W19-independent-judgement-test.py` | 波次 ITER 计划与验收红测 |
| `evidence/W19-INDEPENDENT-JUDGEMENT-REPORT.md` | `AGENT_ISSUED` 独立判定报告（15 项矩阵、G-1、F-08 披露、回滚复核） |
| `memory/waves/W19-INDEPENDENT-DECISION.md` | `AGENT_ISSUED` 判定记录（`NO_S5_ACCEPTANCE`） |
| `memory/waves/W19-INDEPENDENT-JUDGEMENT-TABLE.md` | 载体表（逐项回源、判定、缺口、不变式） |
| `evidence/W19-check-*.log` | `make check` 命令证据 |

## 预期红测与判据

`W19-independent-judgement-test.py` 首跑 RED（exit 2）：独立判定报告、判定记录、载体表、15 项判据覆盖、F-08 披露、`W19-check`、红测登记与复跑绿留证缺失；不变式（正式回执 F-05/F-08 `GRANTED`、F-06 `DEFERRED`、W17 四条落地态、W18 门禁证据、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`observations.json` 哈希、`gate_state.current` A-09 上限、`owner_activated` BLOCKED、hard veto 三行、`agent_must_not`、形状/manifest/T-Box 哈希、人类签名字段为空）已 PASS。先写 `FAILURES.md` → 落判定报告/记录/载体表 → `make check` → 原测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

不冒充人类/委员会/四 Owner、不填人类签名字段、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不放宽 `qa_attest.py` 通道、不重复写 `EVIDENCE.json.independent_qa`、不改 `evidence/gk-ke-semantic-consumption/observations.json`、不改 `W5-ACCEPTANCE-TABLE.md` 的冻结判据、不提升 `gate_state.current`、不解锁 `owner_activated`、不启用隔离资产、不手改 `generated/`、不宣称 S5 验收通过或生产就绪。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 如实披露、不得计为通过；`INDEX_ABSENT` 如实声明。
