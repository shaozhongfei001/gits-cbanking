# W22｜Plan（F-06 分域激活解锁方案建议 + 预填机读回执候选）

## Goal

响应 Owner「Owner 决定的唯一剩余动作的作用是什么？还是你提方案建议我授权」：在不执行 F-06 的前提下，产出一张**候选方案建议页**（解释 F-06 的作用/边界、给出三条候选路线、最小采纳组合、逐项点名范围模板、授权模板、不接受的授权形式）与一份**预填机读回执候选**，供 Owner 点名授权。**本波不解锁 `owner_activated`、不改 `wave_unlock`、不代四 Owner 签署、不冒充人类/委员会、不填人类签名字段**。

## 角色与依据

- 角色：延续 `independent-qa-agent`（独立复核/建议角色，Baton `holder=independent_qa`，`parallel_allowed` 内且 active）；产出的是**候选 Proposal**，不是决议、不是 Tech Lead 实现动作。
- 用户诉求：AI 提方案、Owner 点名授权；既有口径「AI 主导本体设计、人类不参与细节设计」「长程无人值守、清单内不中途打断」不变。
- 现状回源：`loops/ONTO1-unattended-longhaul/memory/authorization-receipt.FINAL-TARGET.json`（`authorizationScope.F-06=DEFERRED`、`conditions[0]`、`blockingMissing`、`disclosure`）；`evidence/W21-CLOSURE-REGISTRATION.md` §1/§3；`evidence/W21-FINAL-INDEPENDENT-REVIEW.md`（`FINAL_REVIEW_VERDICT`）。
- 作用/边界回源：`loops/ONTO1-ontology-split/LOOP.yaml:53-60,67-75,719`；`docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md:62,77,82,97,104-108`；`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §9/§10；`../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77`（D4）。
- 格式回源：`docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md` §3/§4/§6；`memory/authorization-receipt.FINAL-TARGET.CANDIDATE.json` 字段结构；`memory/waves/W15-PLAN.md` / `W15-auth-proposal-test.py` 候选建议波先例。
- 状态不清项（如实披露、不推断闭环）：`docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:133` 写「V1~V9 受理判定未执行」；`docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md:10,26,46` 写「综合 `ACCEPTED`（受理判定）」「不是 Gate 结论、不是签署、不是 `QA_PASS`」。本波**不裁定** V1~V9 实际闭环状态。

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W22-PLAN.md` / `W22-f06-proposal-test.py` | 波次 ITER 计划与验收红测（含权威状态不变式） |
| `docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md` | 作用解释、三条候选路线、最小采纳组合、逐项点名范围模板、授权模板、不接受的授权形式、非声明 |
| `memory/authorization-receipt.F-06.CANDIDATE.json` | 预填回执候选（`PENDING_HUMAN_SIGNATURE`、`authorizationScope` 与 `waveUnlockNaming` 全 `PENDING`、`signedBy=null`、建议页哈希入 `artifacts`） |
| `evidence/W22-*` | 红测、命令证据、复跑绿留证 |

## 预期红测与判据

`W22-f06-proposal-test.py` 首跑 RED（exit 2）：建议页、回执候选、`W22-check`、`W22` 红测登记/复跑绿留证缺失；不变式（正式回执 F-06 `DEFERRED` / F-07 `GRANTED`、`gateCeiling=DESIGN_APPROVED`、`STATE.status=qa_pass` 且 `current_phase=w21_closure_complete`、`ROLE_BOARD.baton.wave=W21`、`gate_state.current` A-09 上限、6 项 `wave_unlock` BLOCKED、hard veto 三行、`agent_must_not` 五条、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`observations.json` 哈希、W17 四条落地态、形状/manifest/T-Box 哈希、合同实例 `status=CANDIDATE`、人类签名字段为空、KERT D4 原文）已 PASS。先写 `FAILURES.md` → 落建议页与回执候选 → `make check` → 原测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

建议页与回执候选一律 `CANDIDATE` / `NOT_EFFECTIVE`，**不得**写成已生效决议、签署页 14 或 `ControlledAction` 回执；不改 `specs/CONTRACT_INDEX.yaml`、`specs/ontology/**` 合同源、`generated/`、`loops/ONTO1-ontology-split/LOOP.yaml`、`STATE.json`、`ROLE_BOARD.yaml`、`EVIDENCE.json.independent_qa`、`scripts/qa_attest.py`、`evidence/gk-ke-semantic-consumption/`、既有正式/候选回执；不填 `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA`、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不提升 `gate_state.current`、不解锁 `owner_activated` / `wave_unlock`、不启用隔离资产、不宣称生产激活、S5 验收通过或生产就绪。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律如实披露、不得计为通过；`INDEX_ABSENT` 如实声明；`hard veto` 三行与 `agent_must_not` 五条原文 PRESERVED；`qa_attest.py` 机读通道不放宽。
