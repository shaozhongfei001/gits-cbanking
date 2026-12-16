# ONTO1｜F-06 路线 ① Owner 点名授权落盘登记 V1.0

| 项 | 值 |
|---|---|
| 登记性质 | **落盘覆盖登记（事实登记载体）**：记录 Owner 会话内点名授权原文，原文 PRESERVED；不是回执正式化、不是 `ControlledAction`、不是签署页 14、不是 Gate ACCEPT |
| 日期 / 提交 | 2026-12-16；`b72b8bb2775237a3237346122cde28ebe790fbf7` |
| Loop / 角色 | `ONTO1-unattended-longhaul`；`independent-qa-agent`（Baton `holder=independent_qa` 未交接） |
| 建议编号 | `ONTO1-F06-ACTIVATION-AUTH-01`（候选建议页 `docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md`） |
| 建议 marker（本节点名启用） | `OWNER_OVERRIDE_20261216_F06` |
| 索引新鲜度 | `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；全部结论回源 `文件:行` |
| 结论 | 路线 ① 已被点名采纳；**F-06 不解锁**，`owner_activated` 与 6 项 `wave_unlock` 保持 `BLOCKED` |

---

## 1. Owner 点名授权原文（逐字录入，含未填写处）

> 我「邵钟飞」点名授权：采纳 ONTO1-F06-ACTIVATION-AUTH-01 的最小采纳组合中的路线 ①，
> 签署页 14 已由四席独立具名并有效返回；按建议页 §5 逐项点名 wave_unlock 范围：＿＿＿＿＿；
> hard veto 三行与 agent_must_not 五条原文保留，gateCeiling=DESIGN_APPROVED 不变，
> qa_attest.py 通道不放宽；不填任何 AI 代签字段；V1~V9 与 NOT_MET/INCONCLUSIVE 处置
> 按 D4 逐项核对后另行列明；授权后按建议页 §7 顺序连续无人值守执行，清单内不再请示。

登记说明：`＿＿＿＿＿` 为授权原文中的**未填写逐项点名范围**，本登记不代填、不推测、不以沉默或空白视为同意（`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:44`；建议页 §6.1「不接受的授权形式：空白授权」）。授权形式=Owner 会话点名（`OWNER_NAMED_AUTHORIZATION_IN_CHAT`），记录者 `independent-qa-agent`；`signedBy` / `signedAt` 仍为 `null`，由 Owner 本人填写。

## 2. 点名范围的解析（可登记 / 不可执行）

| 授权语句 | 登记结论 |
|---|---|
| 「采纳…路线 ①」 | **已明确点名**：人类有效签署页 14 路线被采纳；`OWNER_OVERRIDE_20261216_F06` 启用 |
| 「签署页 14 已由四席独立具名并有效返回」 | Owner 断言已登记，但**回源证据不支持「四席独立具名」**：见 §3 GAP-2 |
| 「按建议页 §5 逐项点名 wave_unlock 范围：＿＿＿＿＿」 | **空白授权**：7 项逐项点名值缺失，建议页 §5 模板未被填写；§7 步骤 2 的回执正式化与步骤 3 状态位修改不可执行 |
| 「V1~V9 与 NOT_MET/INCONCLUSIVE 处置 按 D4 逐项核对后另行列明」 | 明确**另行列明**（尚未落盘）；KERT D4 `releaseCondition` 不视为已满足 |
| 「按建议页 §7 顺序连续无人值守执行，清单内不再请示」 | 已执行步骤 1（PLAN → ITER 红测 → 登记失败 → 修复）与步骤 2 的落盘覆盖登记部分；步骤 2 回执正式化、步骤 3 改状态位、步骤 4/5 收口均因空白点名与 D4 前置未齐而**停在合法状态**，按 `loop-shared-memory`「清单外新 `HUMAN_GATE` 只写 `BLOCKED.md` 并停在合法状态，不向人类提问」处理 |

## 3. 不解锁的依据（`AGENT_ISSUED` 缺口复核见 `evidence/W23-F06-UNLOCK-GAP-REVIEW.md`）

| # | 缺口 | 回源 |
|---|---|---|
| GAP-1 | `wave_unlock` 逐项点名范围为 `＿＿＿＿＿`；空白授权不可执行，且不得新造状态词汇 | 建议页 §5/§6.1/§7；`loops/ONTO1-ontology-split/LOOP.yaml:53-60` |
| GAP-2 | 归档签署件记录类型 `OWNER_REVIEW`、**四席同一自然人**（`邵钟飞`，秘书处代填），明确「不声称独立性成立」；结论 `PASS_WITH_REQUIRED_CHANGES` 且 1a 为「D2/D3/D4 签署前相应波次不得开工」，条件未全关不得计为通过 | `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:2,9,29,131`；`docs/governance/ONTO1-三方评审召集规则-DRAFT.md:134`；`loops/ONTO1-ontology-split/evidence/review-submission-verdict.json` |
| GAP-3 | V1~V9 实际闭环状态不清：归档件 `:133` 写「V1~V9 受理判定未执行」，受理判定表 `:10,26,46` 写「综合 `ACCEPTED`（受理判定）」且明确不是 Gate 结论/签署/`QA_PASS`、不构成 Wave 0 解锁；授权原文要求「按 D4 逐项核对后**另行列明**」 | `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:133`；`docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md:10,26,46`；`../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77` |
| GAP-4 | `semantic-consumption` `NOT_MET`、`gate-injection-tests` `INCONCLUSIVE` 按 F-08 如实披露、不计入生效判据；D4 要求的「`NOT_MET`/`INCONCLUSIVE` 处置」未另行列明；CQ/R 15 项 `NOT_EVALUATED` + `NO_S5_ACCEPTANCE` 未闭合 | 正式回执 `authorization-receipt.FINAL-TARGET.json.granted_scope_detail.F-08`；`evidence/W21-CLOSURE-REGISTRATION.md:33-35`；`evidence/W21-check-20261216T152655Z.log` |

**综合结论**：`UNLOCK_NOT_EXECUTED`。路线 ① 的点名采纳不构成 `owner_activated` 解锁条件成立；本登记不把 `wave_unlock` 任何一项由 `BLOCKED` 改出，不把候选回执升格为正式回执，不把 `PASS_WITH_REQUIRED_CHANGES` 当条件已关闭。

## 4. 落盘覆盖方式与未漂移的权威制品

- 既有授权文档 `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` 的 sha256 `c091ed3b…4e` 已登记在正式回执 `artifacts[1]`，故**不追加新段**（避免权威制品哈希漂移）；本页作为独立登记载体，与 `memory/authorization-receipt.F-06.CANDIDATE.json.ownerNamedAuthorization`、`memory/BLOCKED.md` W23 段、`SHARED_MEMORY.md` W23 段显式登记覆盖关系。
- `hard veto` 三行（`docs/governance/ONTO1-三方评审召集规则-DRAFT.md:36,62,79`）、`agent_must_not` 五条、`forbidden_now` 八条、`role_holders`、`no_premature_promotion`、冻结包 `14-书面复审决议签署页.md`（`df2933d1e…`）、归档签署件、正式回执与候选回执原文均 **PRESERVED**；`qa_attest.py` 机读通道**不放宽**；`gateCeiling=DESIGN_APPROVED` 不变。

## 5. 非声明与红线

- 本页**不代签、不冒充**人类/委员会/四 Owner；不填 `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA`、不代勾签署页 14 六项决议、不伪造书面意见。
- 不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED` / `DEV_SELF_CHECK_PASS`（治理签署口径）、不提升 `gate_state.current`、不解锁 `owner_activated` / `wave_unlock`、不启用隔离资产、不手改 `generated/`、不连真实端点、不宣称生产激活、S5 验收通过或生产就绪。
- `NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律如实披露、不得计为通过；`INDEX_ABSENT` 如实声明，索引（DERIVED）不得升格为权威事实。
- 未落盘结论 = 不存在：逐项点名范围、四席独立具名的书面意见、V1~V9 逐项核对结果、`NOT_MET`/`INCONCLUSIVE` 处置在**另行落盘**前，对后续 Agent 视为不存在。停在 `qa_pass` / `blocked=false` 合法状态（R2 §5 `:189`）。

## 6. 回源索引

`docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md` §3/§4/§5/§6/§7；`loops/ONTO1-ontology-split/LOOP.yaml:53-60,67-75,719`；`../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77`；`loops/ONTO1-unattended-longhaul/memory/authorization-receipt.FINAL-TARGET.json`（`conditions[0]` / `disclosure` / `non_claims`）；`evidence/W21-CLOSURE-REGISTRATION.md`；`evidence/W23-F06-UNLOCK-GAP-REVIEW.md`；`.codebuddy/rules/loop-shared-memory/RULE.mdc`；`.codebuddy/rules/workspace/RULE.mdc` §2-4。
