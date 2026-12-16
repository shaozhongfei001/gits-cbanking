# ONTO1｜V1~V9 受理判定表 V1.0（CANDIDATE）

| 项 | 值 |
|---|---|
| 日期 | 2026-12-16 |
| 判定角色 | `tech_lead`（秘书处 / 受理）；**非独立 QA** |
| 授权 | Owner 2026-12-16 点名「授权 S0 的角色名口径差处置方案 + ④ V1~V9 受理判定」；登记见 `loops/ONTO1-ontology-split/memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十六 |
| 判定对象 | `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md`，sha256 `e37c8f3ede72f42beeca3fa84035baf401c81ec05f2ccd351095805ab1e6b9ca` |
| 判据 | `loops/ONTO1-ontology-split/memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:33-45`（V1~V9 表及 V8 组织形式口径改写说明） |
| 性质 | **受理判定结果，不是 Gate 结论、不是签署、不是 `QA_PASS`**；`ACCEPTED` 不等于 `DESIGN_APPROVED` 或门禁提升 |

## 1. 逐项判定（实测取自归档件正文）

| # | 检查项 | 实测 | 判定 |
|---|---|---|---|
| V1 | 决议 1 恰好勾选一项 | 仅 `- [x] PASS_WITH_REQUIRED_CHANGES`；`DESIGN_APPROVED`、继续 `RETURN_TO_HLD` 均留空 | PASS |
| V2 | 选第 2 项 ⇒ 1a 非空 | 1a = 「D2/D3/D4 签署前相应波次不得开工」 | PASS |
| V3 | 选第 3 项 ⇒ 1b 非空且含文件号/条款 | 未选第 3 项 | NOT_APPLICABLE |
| V4 | 决议 4 选「有条件」⇒ 未关闭项表非空 | 勾「有条件」；未关闭项 5 行：条件 8（消费者全量扫描 IN_PROGRESS）· D1 · D2 · D3 · D4，要求列均填 | PASS |
| V5 | 决议 5/6 选「要求修改/补充」⇒ 列明项非空 | 决议 5 勾「认可」、决议 6 勾「认可登记」 | NOT_APPLICABLE |
| V6 | 签署表含主席 + 秘书处汇总人签字与日期 | 5 行全填「邵钟飞 / 邵钟飞 / 2026-12-16」，含委员会主席与秘书处（汇总人） | PASS |
| V7 | 知悉确认三项已勾 | 三项均 `- [x]` | PASS |
| V8 | 评审独立性 + 单人场景记录口径 | 四席同一自然人且已签字署期 ⇒ 登记 `OWNER_REVIEW` / `OWNER_REVIEW_RECORDED`，**不作为 `FAIL`、不因此 `INVALID_RETURN`**；`record_kind_forbidden` 含 `ARCHITECTURE_COMMITTEE_APPROVED` | PASS（记录口径） |
| V9 | 不得提前提升门禁 | 本次受理**不申请提升**门禁；判定理由仅为「有效签署页 + V1~V8 全过」；`gate_state.current` 保持 `RETURN_TO_HLD` | PASS（门禁零动作） |

**综合**：`ACCEPTED`（受理判定）。V1/V2/V4/V6/V7/V8/V9 通过，V3/V5 不适用，无 `INVALID_RETURN`。

## 2. S0 角色名口径差处置：方案 C

Owner 授权范围内由 TL 裁定采用**方案 C**（`OWNER-DECISIONS-2026-09-21-LANDING.md` §十六）：认定为 `loops/ONTO1-ontology-split/memory/ROLE_BOARD.yaml:230` 既有未决项，本轮记 `OBSERVATION` 并保留 `OWNER_REVIEW`；不重发 V1.2 包、不改 `scripts/onto1_signature_verify.py`、不动冻结包。

- 复核实测：`python3 scripts/onto1_signature_verify.py --verify <归档件>` → `verdict=INCOMPLETE`、`seats_filled=1`、`v8_verdict=FAIL`、`record_kind_allowed=OWNER_REVIEW`、禁记委员会批准。
- 原因：工具 `REQUIRED_SEATS`（`onto1_signature_verify.py:28`）用新版四席名，14 号签署表沿用旧版角色名；该工具是 **A-7 形式校验器**（`onto1_signature_verify.py:2-18` 自述不验证真实独立自然人），**其输出不进入 V1~V9 文本判据**。
- `OBSERVATION`：工具口径差保留为既有未决项，方案 A（重发 V1.2 包）/ B（点名改写工具口径）可后续点名切换；不影响本次 V8 的文本判据判定，也不构成委员会批准。

## 3. 记账与边界

| 项 | 结果 |
|---|---|
| 归档 + 哈希记账 | `loops/ONTO1-ontology-split/evidence/review-submission-verdict.json`（字段依 `ONTO1-W-1-送审操作清单-V1.0.md:142`：`file`/`sha256`/`signed_at`/`signers[]`/`verdict_item1`/`received_at`/`received_by`） |
| `EVIDENCE.md` | 按预案 §1 第 3 步追加受理判定登记（技术证据，非 Gate 结论） |
| 冻结包 | `14-书面复审决议签署页.md` sha256 `df2933d1e183b9d50e…` 未变；`onto1_review_package_check.py --gate` 仍 PASS |
| **未执行（红线）** | 不提升 `gate_state.current`、不进入形态 A 的 T+2~4h 状态位更新、不记 `QA_PASS` / `DEV_SELF_CHECK_PASS` / `DESIGN_APPROVED` / `ARCHITECTURE_COMMITTEE_APPROVED`、不代签、不动 D3 `DEFER` 事项 |
| 后续 `HUMAN_GATE` | 形态 A 的 24h 四载体更新 / 门禁提升、`owner_activated`、独立 QA 具名人、L1 A-Box 权威归属（归属 Leibniz-KERT 系统侧但受 T-8 数据平台方 hard veto 约束）须另行点名授权；无人值守下写 `memory/BLOCKED.md` 并停在合法状态 |

> 受理 `ACCEPTED` 只表示**签署件有效、九项文本判据通过**，不构成 Wave 0 解锁、Gate 提升或任何 PASS 签署。
