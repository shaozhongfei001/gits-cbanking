# W21｜分域激活边界与门禁上限收口登记

| 项 | 值 |
|---|---|
| 登记角色 | `independent-qa-agent`（Baton `holder=independent_qa` 未交接）；只做边界登记与复核，不做激活 |
| 授权 | `OWNER_OVERRIDE_20261216_FINAL` 采纳最小采纳组合；F-06 `DEFERRED`、F-07 `GRANTED`（不新设上限） |
| 门禁上限 | `gateCeiling=DESIGN_APPROVED`（A-09）；`gate_state.current=DESIGN_APPROVED` 未再提升 |
| 索引新鲜度 | `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2） |

## 1. F-06：四 Owner 分域激活签署与 `owner_activated` 解锁——**未解锁**

- 本次授权**未**点名按 §9 方式覆盖为独立智能体判定记录，故 F-06 保持 `DEFERRED`；AI **不解锁** `owner_activated`，不改 `wave_unlock` 任何一项、不代四 Owner 签署、不填 `signedBy` / `attendees[].name` / `namedIndependentQA`、不伪造签署页 14。
- 解锁前置（回源 `../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml`、`memory/authorization-receipt.FINAL-TARGET.json.conditions[0]`）：四席独立具名 + 有效**签署页 14** 返回 + V1~V9 ACCEPTED + `NOT_MET`/`INCONCLUSIVE` 处置；或 Owner 明确点名覆盖为独立智能体判定记录（仍不等于人类签署页）。
- `loops/ONTO1-ontology-split/LOOP.yaml:53-60` 的 `wave_unlock` 7 项中 6 项仍 `BLOCKED`（`wave_0`~`wave_3`、`cq3_product_relations`、`owner_activated`）；`forbidden_now` 八条、`agent_must_not` 五条、`role_holders`、`no_premature_promotion` 原文 PRESERVED。

## 2. F-07：门禁上限处理

- 不新设上限：`gate_state.current` 保持 `DESIGN_APPROVED`（A-09 上限，W10 由独立智能体判定后提升），`gateCeiling=DESIGN_APPROVED`；本波不提升、不放宽 `no_premature_promotion`、不记 `ARCHITECTURE_COMMITTEE_APPROVED`、不记 `QA_PASS`。
- `scripts/qa_attest.py` 机读通道不放宽（sha256 `377dc1f2…` 未变）；`EVIDENCE.json.independent_qa=pass`（`independent-qa-agent`）未被改写、未重复写入。

## 3. 生效侧已完成范围与未完成范围（如实登记）

| 范围 | 状态 |
|---|---|
| W16 授权落盘覆盖 + 正式回执 + ADR 点名批准 + KERT 方向裁决 | 已完成（`OWNER_OVERRIDE_20261216_FINAL`） |
| W17 合同先行链（`authority_source` / 四条 `migration_status`） | 已完成，`generated/` 只经 make |
| W18 双侧钉值可执行门禁 + 回滚可复现复核载体 | 已完成 |
| W19 独立判定（F-05/F-08） | 已完成；`NO_S5_ACCEPTANCE`、15 项 `NOT_EVALUATED` |
| W20 投影 / KERT 权威实例生效登记 + 消费方钉值重钉 | 已完成；`EFFECTIVE_WITHIN_AUTHORIZED_SCOPE`（登记载体） |
| W21 F-06 分域激活签署 / `owner_activated` 解锁 | **未解锁**（`DEFERRED`，人类门） |
| S5 验收 / 生产激活 / 生产就绪 | 未达成（`NO_S5_ACCEPTANCE`、生产就绪 `NO`） |

## 4. 非声明

本登记不构成四 Owner 签署页、委员会批准、S5 验收通过、生产激活或生产就绪声明；`semantic-consumption` `NOT_MET` / `gate-injection-tests` `INCONCLUSIVE` 按 F-08 如实披露、**不计入生效判据**，不得刷成 PASS；CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、人类 `e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` `BLOCKED` 一律不得计为通过。不冒充人类/委员会/四 Owner、不启用隔离资产、不手改 `generated/`、不连真实端点、不用 `git add .`。
