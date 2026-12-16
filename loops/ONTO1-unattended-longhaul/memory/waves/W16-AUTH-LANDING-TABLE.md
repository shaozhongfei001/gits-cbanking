# W16｜授权落盘覆盖登记对照表（提交 `b72b8bb2`）

| 授权项 | 决议值 | 登记落点（回源） | 本波动作 |
|---|---|---|---|
| marker | `OWNER_OVERRIDE_20261216_FINAL` | 授权文档 §10、`authorization-receipt.FINAL-TARGET.json.authorization.marker`、KERT `OWNER-AUTHORIZATION-LANDING.md` | 点名启用 |
| F-01 | `GRANTED` | `docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md` 状态 `APPROVED_BY_OWNER_POINT_NAME` + 回执 F-01 | 登记批准方式（会话点名），签署栏仍空 |
| F-02 | `GRANTED` | 授权文档 §10 覆盖对象②；KERT `OWNER-AUTHORIZATION-LANDING.md` §1「选项 B 优先」 | 方向冲突裁决落盘覆盖，原文 PRESERVED |
| F-03 | `GRANTED` | 授权文档 §10 覆盖对象③；回执 `granted_scope_detail.F-03` | 仅授权，合同源变更留 W17 |
| F-04 | `GRANTED` | 回执 `granted_scope_detail.F-04` | 仅授权，双侧门禁/生效登记留 W18/W20 |
| F-05 | `GRANTED` | 授权文档 §10 独立智能体口径沿用 §9；回执 `granted_scope_detail.F-05` | 仅授权，独立判定留 W19 |
| F-06 | `DEFERRED` | 回执 `conditions[0]`、`blockingMissing[0]`；授权文档 §10 点名范围 | **不解锁** `owner_activated`、不伪造签署页 14 |
| F-07 | `GRANTED` | 回执 `gateCeiling=DESIGN_APPROVED` | 不新设上限、不提升 `gate_state.current` |
| F-08 | `GRANTED` | 回执 `granted_scope_detail.F-08`、`disclosure` | `INCONCLUSIVE` / `NOT_MET` 如实披露、不计入生效判据 |

## 红线保留核验（与 W15 交接后核验同口径）

| 不变式 | 结果 |
|---|---|
| hard veto 三行（`ONTO1-三方评审召集规则-DRAFT.md:36,62,79`） | 原文 PRESERVED |
| `agent_must_not` 五条 / `role_holders` / `no_premature_promotion` / `forbidden_now` 八条 | 原文 PRESERVED，未解锁 |
| `scripts/qa_attest.py` 哈希 `377dc1f2…` | 未变，W16 未重跑该通道 |
| `EVIDENCE.json.independent_qa=pass`（`independent-qa-agent`） | 未被改写 |
| `gate_state.current=DESIGN_APPROVED` / `owner_activated`、`wave_0` BLOCKED | 未变 |
| `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA` | 仍为 `null`（候选与正式回执均是） |
| 预填候选回执 `*.FINAL-TARGET.CANDIDATE.json` | 保留不覆盖，仍 `CANDIDATE_NOT_EFFECTIVE` / 全 `PENDING` |
| 五个 `CTR-ONTO1-*` 合同、四条 `migration_status`、形状/manifest 哈希、独立判定载体哈希、基线 T-Box 哈希 | 未变 |

## 证据链

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `W16-PLAN.md`、`W16-authorization-landing-test.py` |
| 红测 / 复跑绿 | `evidence/W16-ITER-red-authorization-20261216T150933Z.log`（exit 2, 20/32）、`W16-ITER-green-authorization-20261216T151120Z.log`（exit 0, 46/46） |
| 命令证据 | `evidence/W16-check-20261216T151056Z.log`（`make check` exit 0；仍 22/23 + 1 INCONCLUSIVE、`READINESS NOT MET: ['semantic-consumption']`） |
| 失败登记 | `FAILURES.md` 20261216T150933Z 段 |

## 未闭口披露

`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE`、`e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` BLOCKED、生产就绪 `NO`、索引 `INDEX_ABSENT`，一律不得计为通过。本波是**授权与方向裁决登记**，不是目标态生效声明；生效按建议页 §5 的 W17~W21 逐波推进。
