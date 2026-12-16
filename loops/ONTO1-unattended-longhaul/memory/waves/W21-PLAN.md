# W21｜Plan（分域激活边界、门禁上限处理与全量收口）

## Goal

按 `OWNER_OVERRIDE_20261216_FINAL` 的 F-06 `DEFERRED` / F-07 `GRANTED` 与建议页 §5：登记「四 Owner 分域激活签署 + `owner_activated` 解锁」**仍属人类门且未解锁**、`gate_state.current` 按点名上限保持 `DESIGN_APPROVED`（不新设上限）；再做 20 波全量复跑、`AGENT_ISSUED` 最终独立复核、证据/交接同步与四项校验收口。

## 角色与依据

- 角色：延续 `independent-qa-agent`（登记/复核/收口，Baton `holder=independent_qa` 未交接）。
- 授权边界：F-06 `DEFERRED` —— 本次授权**未**点名 §9 方式覆盖为独立智能体判定记录，故 AI **不得**代四 Owner 签署、不得解锁 `owner_activated` / `wave_unlock`；F-07 不新设上限，`gateCeiling=DESIGN_APPROVED`。
- 回源：`memory/authorization-receipt.FINAL-TARGET.json` 的 `conditions[0]` / `blockingMissing[0]`；`memory/BLOCKED.md` W16 段；`../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml`（四席独立具名 + 有效签署页 14 + V1~V9 ACCEPTED + `NOT_MET`/`INCONCLUSIVE` 处置）；`loops/ONTO1-ontology-split/LOOP.yaml:53-60,70-76`；`AI_GUIDE.md:13-22`；建议页 §5「收口」。
- 红线：每波 PLAN → ITER → max_attempts；无 ITER 红测不得 ACCEPT；失败先写 `FAILURES.md`；未落盘结论 = 不存在；`INDEX_ABSENT`。

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W21-PLAN.md` / `W21-final-closure-test.py` | 波次 ITER 计划与验收红测 |
| `evidence/W21-CLOSURE-REGISTRATION.md` | F-06/F-07 边界登记（未解锁清单、解锁前置、门禁上限） |
| `evidence/W21-FINAL-INDEPENDENT-REVIEW.md` | `AGENT_ISSUED` 最终独立复核（W16~W20 逐波红/绿/证据/红线、结论与披露） |
| `evidence/W21-final-retest-summary-*.log` + 20 个波次日志 | 20 波全量复跑留证 |
| `evidence/W21-check-*.log` | `make check` 命令证据 |
| `memory/waves/W21-CLOSURE-TABLE.md` | 载体表（逐波、门禁状态、未闭口披露） |
| `STATE.json` / `ROLE_BOARD.yaml` / `NEXT_SESSION.md` / `EVIDENCE.md` / `SHARED_MEMORY.md` / `ORCHESTRATOR.md` / `BLOCKED.md` / `INDEX_BASIS.md` / `HANDOFF.md` | 证据、门禁状态与交接同步 |

## 预期红测与判据

`W21-final-closure-test.py` 首跑 RED（exit 2）：收口登记、最终独立复核、20 波全量复跑汇总、`W21-check`、STATE/ROLE_BOARD 相位、载体表、红测登记与复跑绿留证缺失；不变式（正式回执 F-06 `DEFERRED`、F-07 `GRANTED`、`gateCeiling=DESIGN_APPROVED`、`gate_state.current=DESIGN_APPROVED`、`owner_activated`/`wave_0` BLOCKED、hard veto 三行、`agent_must_not`、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`observations.json` 哈希、W17 四条落地态、W18 门禁证据、W19 `NO_S5_ACCEPTANCE`、W20 登记载体、形状/manifest/T-Box 哈希、人类签名字段为空）已 PASS。先写 `FAILURES.md` → 落收口登记/最终复核/全量复跑/`make check` → STATE/ROLE_BOARD/交接同步 → 原测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

不代四 Owner 签署、不填 `signedBy` / `attendees[].name` / `namedIndependentQA`、不冒充人类/委员会、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不放宽 `qa_attest.py`、不提升 `gate_state.current`、不解锁 `owner_activated`、不启用隔离资产、不手改 `generated/`、不连真实端点、不宣称 S5 验收通过或生产就绪。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `BLOCKED` 如实披露、不得计为通过；`INDEX_ABSENT` 如实声明。
