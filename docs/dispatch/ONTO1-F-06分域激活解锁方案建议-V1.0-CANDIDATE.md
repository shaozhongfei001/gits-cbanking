# ONTO1｜F-06 分域激活解锁方案建议 V1.0（CANDIDATE）

| 项 | 值 |
|---|---|
| 状态 | **CANDIDATE / NOT_EFFECTIVE / 待 Owner 点名授权**；本页是 AI 候选 Proposal，不是决议、不是签署、不是 `ControlledAction` 回执 |
| 建议编号 | `ONTO1-F06-ACTIVATION-AUTH-01`（候选，仅供点名时引用） |
| 日期 / 提交 | 2026-12-16；`b72b8bb2775237a3237346122cde28ebe790fbf7` |
| Loop / 角色 | `ONTO1-unattended-longhaul`；`independent-qa-agent`（Baton `holder=independent_qa` 未交接，`parallel_allowed` 内） |
| 索引新鲜度 | `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；索引未覆盖，全部结论回源 `文件:行` |
| 预填回执 | `loops/ONTO1-unattended-longhaul/memory/authorization-receipt.F-06.CANDIDATE.json` |
| 用户诉求 | 说明「Owner 决定的唯一剩余动作」的作用，并由 AI 提方案、Owner 授权 |

---

## 1. 直接回答：F-06 的作用是什么

**F-06 是控制面/治理激活动作，不是本体细节设计动作。** 它决定项目能否从当前的「授权范围内生效登记」走向「四 Owner 分域激活 / 治理激活」；它本身不产出新的本体、合同、钉值或判定技术细节。

它由三件互相绑定的事组成（`docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md:62`；`loops/ONTO1-ontology-split/LOOP.yaml:53-60,719`）：

| 组成 | 作用 | 回源 |
|---|---|---|
| 四 Owner 分域激活签署 | 由 L1 公共语义 Owner / L2 Knowledge Owner / L3 GITS Owner / L4 Integration Contract Owner 按域确认激活，是 Loop `exit_criteria.owner` 的唯一出口 | `loops/ONTO1-ontology-split/LOOP.yaml:719` |
| `owner_activated` 解锁 | `wave_unlock.owner_activated` 从 `BLOCKED（实现 + 独立 QA + 全部必要 Owner 决议 + 激活签署）` 改为点名态，是 6 项 BLOCKED 中总开关式的一项 | `loops/ONTO1-ontology-split/LOOP.yaml:60` |
| `wave_unlock` 逐项点名范围 | Owner 明确「哪些解锁、哪些保持 BLOCKED」，避免把签署解释为全波次放行 | `loops/ONTO1-ontology-split/LOOP.yaml:53-60`；建议页 `:62` |

**当前终态**：`FINAL_REVIEW_VERDICT=EFFECTIVITY_REGISTERED_WITHIN_AUTHORIZED_SCOPE_ACTIVATION_DEFERRED`（`evidence/W21-FINAL-INDEPENDENT-REVIEW.md`）。W16~W21 已把授权范围内的生效侧内容全部落盘；正式回执 `authorization-receipt.FINAL-TARGET.json` 中 F-01~F-05/F-07/F-08 为 `GRANTED`、**F-06 = `DEFERRED`**，`blockingMissing[0]` 登记为「F-06 四 Owner 分域激活签署与 `owner_activated` 解锁」，`effectivity=EFFECTIVE_WITHIN_AUTHORIZED_SCOPE_SIGNATURE_PAGE_ABSENT`。因此 F-06 是「授权范围内生效登记」与「治理/生产激活」之间**唯一未授权的控制面缺口**。

**F-06 不是什么**（避免误读其作用）：

- 不是本体细节设计；`AI_GUIDE.md`、`AGENTS.md` 与「AI 主导设计、人类不参与细节设计」口径不因 F-06 改变。
- 不是合同源 / 双侧钉值 / 独立判定技术细节：这些已由 W17/W18/W19/W20 在授权范围内落盘（`evidence/W21-CLOSURE-REGISTRATION.md:23-31`）。
- **不自动消除** `semantic-consumption` `NOT_MET`、`gate-injection-tests` `INCONCLUSIVE`、CQ/R 15 项 `NOT_EVALUATED` 与 `NO_S5_ACCEPTANCE`；按 F-08 它们是已知不可解锁项，**如实披露、不计入生效判据**、不得刷成 PASS（`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:181`）。
- 不等于 `QA_PASS`、`ARCHITECTURE_COMMITTEE_APPROVED`、国标符合性声明、生产激活或生产就绪；`qa_attest.py` 机读通道**不放宽**，`gateCeiling=DESIGN_APPROVED`（A-09）不变。
- 即使解锁，也只是**状态位与治理口径**按点名范围改变；真实 LLM 观测、运行时 A-Box 个体 0、人类 `e2e-owner` 复核 `NOT_EVALUATED`、隔离资产仍需各自独立的条件与 Loop 处理。

---

## 2. 解锁前置与现状核对（全部回源）

### 2.1 已登记的解锁前置

| 来源 | 原文口径 |
|---|---|
| `../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77`（D4，`PRECONDITION_UNCHANGED`） | 「四席独立具名 + 有效签署页 14 + V1~V9 ACCEPTED + NOT_MET/INCONCLUSIVE 处置，才重新讨论解锁。」 |
| `memory/authorization-receipt.FINAL-TARGET.json.conditions[0].releaseCondition` | 同上四项；`.text` 另给出「需 Owner 本人签署页 14，或 Owner 明确按 §9 方式点名覆盖为独立智能体判定记录（仍不等于人类签署页）」 |
| `evidence/W21-CLOSURE-REGISTRATION.md:12-14` | 本次授权**未**点名 §9 覆盖；`wave_unlock` 7 项中 6 项仍 `BLOCKED`；`forbidden_now` 八条、`agent_must_not` 五条、`role_holders`、`no_premature_promotion` 原文 PRESERVED |

`agent_must_not` 五条中「代替 Owner 或委员会签署」「批准契约激活」「单人将候选资产提升为 ACTIVE」「充当独立 QA」「将建议结论登记为正式权威事实」仍为原文有效约束（`loops/ONTO1-ontology-split/LOOP.yaml:67-75`）；§9 覆盖仅限「以独立智能体自身身份出具判定/回执」这一限定形式（`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:155-172`）。

### 2.2 `wave_unlock` 七项现状（授权后**逐项点名**，本页不预设取值）

| 键 | 现状（`loops/ONTO1-ontology-split/LOOP.yaml:53-60`） | 本页建议 |
|---|---|---|
| `wave_minus_1` | `ALLOWED`（只读分析、决策包、夹具、计划；不改权威制品） | 保持，不点名改动 |
| `wave_0` | `BLOCKED` → `CONDITIONAL`：须有效签署页 14 返回、V1~V7/V9 全过、V8 记 `OWNER_REVIEW` | `PENDING`（由 Owner 点名） |
| `wave_1` | `BLOCKED`（Wave 0 通过 + O-02/O-03 人类确认生效） | `PENDING` |
| `wave_2` | `BLOCKED`（D3 真实根域与解析端点双 Owner 联签） | `PENDING` |
| `wave_3` | `BLOCKED`（SIM 声明/投影合同签署并满足 QA；C-2 映射与回归关闭） | `PENDING` |
| `cq3_product_relations` | `BLOCKED`（D2 逐条产品 Owner 分类 + 非零正负夹具） | `PENDING` |
| `owner_activated` | `BLOCKED`（实现 + 独立 QA + 全部必要 Owner 决议 + 激活签署） | `PENDING` |

### 2.3 V1~V9 状态不清（不推断闭环）

- `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:133` 写「**V1~V9 受理判定未执行**，`evidence/review-submission-verdict.json` 未写、`EVIDENCE.md` 未追加」。
- `docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md:10,26,46` 写「综合：`ACCEPTED`（受理判定）」，并明确「**受理判定结果，不是 Gate 结论、不是签署、不是 `QA_PASS`**」「`ACCEPTED` 不等于 `DESIGN_APPROVED` 或门禁提升」「不构成 Wave 0 解锁」。
- 工作树存在 `loops/ONTO1-ontology-split/evidence/review-submission-verdict.json`（untracked），但本页**不裁定** V1~V9 是否已完成闭环；D4 的「V1~V9 ACCEPTED」应作为 releaseCondition 由 Owner 逐项核对，不得由 AI 代判或据受理判定表外推为满足。

### 2.4 未闭合项披露（一律不得计为通过）

`semantic-consumption` `NOT_MET`；`gate-injection-tests` `INCONCLUSIVE`；CQ1~CQ6 / R1~R9 共 15 项 `NOT_EVALUATED` + `NO_S5_ACCEPTANCE`；运行时 A-Box 个体 0；人类 `e2e-owner` 回滚复核 `NOT_EVALUATED`；`owner_activated` `BLOCKED`；生产就绪 `NO`；`INDEX_ABSENT`。`make check` 仍给出 22/23 通过 + 1 项 `INCONCLUSIVE`、`READINESS NOT MET: ['semantic-consumption']`（`evidence/W21-check-20261216T152655Z.log`）。按 F-08 口径如实披露、不计入生效判据；`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 不计为通过。

---

## 3. 三条候选路线（供 Owner 选择，本页不代为选定）

### 路线 ①：人类有效签署页 14（完整治理闭环）

- 动作：四席独立具名 + 有效签署页 14 返回（勾选六项决议、填姓名/签字/日期）+ Owner 逐项点名 `wave_unlock` 范围；对应 `docs/dispatch/ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md`（`CANDIDATE / NOT_SIGNED / NOT_EFFECTIVE`，用途是供 Owner **本人手写勾选**，勾选与签字不得由 AI 代做）。
- 满足：D4 四席具名 + 有效签署页 14；`exit_criteria.owner` 四域激活；`agent_must_not` 无需覆盖。
- 代价：唯一能宣称完整治理激活的路线，但需人类动作与四席书面意见；V1~V9 逐项核对与 `NOT_MET`/`INCONCLUSIVE` 处置仍需单独闭环，不因签署自动满足。
- AI 授权后仅做：**落盘覆盖登记**（原文 PRESERVED）、按点名清单改状态位、机读核验、证据/交接同步；**不代签、不代勾、不填姓名**。

### 路线 ②：Owner 按 §9 方式点名覆盖为独立智能体判定记录（`AGENT_ISSUED`）

- 动作：Owner 明确点名覆盖，允许独立智能体角色**以其自身身份**出具激活判定记录/回执，并按点名清单改状态位；沿用 `OWNER_OVERRIDE_20261216_SCOPE_QA` 的落盘覆盖方式（原条款文本不删除、不改写）。
- 限定：**明确不等于人类签署页**（`signaturePageEquivalent=false`）；不冒充人类/委员会/四 Owner，**不填** `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA`；`qa_attest.py` 机读通道不放宽；`gateCeiling=DESIGN_APPROVED` 不变；`hard veto` 三行与 `agent_must_not` 五条原文 PRESERVED。
- 效果与代价：可把 `AGENT_ISSUED` 判定记录与状态位解锁落盘，但**不构成四 Owner 签署、委员会批准或生产激活声明**；D4「有效签署页 14」「四席独立具名」并不因覆盖而自动满足，须由 Owner 在点名时明示覆盖对象与剩余 releaseCondition。
- 建议最小限定版：只登记「`AGENT_ISSUED` 判定记录已落 + 按点名清单改状态位」，`wave_0`~`wave_3` / `cq3_product_relations` 保持 `BLOCKED` 除非逐项点名；`owner_activated` 的解锁值由 Owner 点名，AI 不预设词汇。

### 路线 ③：继续 `DEFERRED` / 保持 `BLOCKED`

- 动作：不授权、不改任何状态位；停在 `qa_pass` / `blocked=false` 合法状态，继续按 `NEXT_SESSION.md` 末段做只读核验与如实披露。
- 效果：保留当前 `FINAL_REVIEW_VERDICT=EFFECTIVITY_REGISTERED_WITHIN_AUTHORIZED_SCOPE_ACTIVATION_DEFERRED` 口径；不宣称治理激活、生产激活、S5 验收通过或生产就绪。
- 代价：控制面缺口不闭合，「选项 B」仍只是授权范围内生效登记，不是完整治理生效声明。

---

## 4. 最小采纳组合（建议）

| 项 | 建议值 | 理由 |
|---|---|---|
| 默认 | **路线 ③**：F-06 保持 `DEFERRED`、`owner_activated` 与 6 项 `BLOCKED` 不动 | D4 四项前置中「四席独立具名 + 有效签署页 14 + V1~V9 状态不清 + `NOT_MET`/`INCONCLUSIVE` 处置」均未有可核对的闭环证据；不授权是最低口径方式 |
| 若 Owner 要推进激活 | **路线 ①** 为唯一可宣称完整治理激活的路径；**路线 ②** 仅作为「先落 `AGENT_ISSUED` 判定记录与状态位、不宣称人类签署」的限定替代，且须点名覆盖对象 | 控制面动作不可委派给 AI，需 Owner 明确表态；§9 覆盖有先例但明文「不等于人类签署页」 |
| `wave_unlock` 逐项点名 | 全 7 项由 Owner 按 §5 模板逐项写 `UNLOCK` / `BLOCKED` / `CONDITIONAL`（沿用既有词表，不新造状态词汇） | 避免把签署解释为全波次放行；`LOOP.yaml:55` 已有 `CONDITIONAL` 既有词汇 |
| F-08 与门禁 | `gateCeiling=DESIGN_APPROVED`（A-09）不新设上限；`NOT_MET` / `INCONCLUSIVE` 如实披露、不计入生效判据；CQ/R 15 项 `NOT_EVALUATED` 不外推 | 与 `OWNER_OVERRIDE_20261216_FINAL` §10 口径一致 |
| 仍 `DEFERRED` | 真实 LLM 凭据/观测、隔离资产启用、索引刷新窗口、生产激活、国标符合性声明 | 不扩大授权面（建议页 `:66`） |

**AI 不代签、不冒充、不自行选定路线**：本页只给选项、最小采纳组合、授权模板与不接受的授权形式，选择权与最终裁决权归 Owner 邵钟飞。

---

## 5. `wave_unlock` 逐项点名范围模板（Owner 填写，AI 不预填）

> 请把 §2.2 表中 7 行的「本页建议」列由 `PENDING` 改为点名取值，并注明哪些保持 `BLOCKED`；仅使用 `ALLOWED` / `BLOCKED` / `CONDITIONAL` 等 `loops/ONTO1-ontology-split/LOOP.yaml:53-60` 既有词汇。

| 键 | Owner 点名值 | 是否解锁 | 备注（条件/证据） |
|---|---|---|---|
| `wave_minus_1` | `PENDING` | — | 现为 `ALLOWED`，建议保持 |
| `wave_0` | `PENDING` | — | 有效签署页 14 / V1~V7、V9 / V8 `OWNER_REVIEW` |
| `wave_1` | `PENDING` | — | Wave 0 通过 + O-02/O-03 人类确认生效 |
| `wave_2` | `PENDING` | — | D3 真实根域与解析端点双 Owner 联签 |
| `wave_3` | `PENDING` | — | SIM 声明/投影合同签署 + C-2 关闭 |
| `cq3_product_relations` | `PENDING` | — | D2 逐条产品 Owner 分类 + 非零正负夹具 |
| `owner_activated` | `PENDING` | — | 实现 + 独立 QA + 全部必要 Owner 决议 + 激活签署 |

预填回执候选的 `waveUnlockNaming` 与 `authorizationScope` 均为 `PENDING`，等待点名；`artifacts[0].sha256` 已含本页实测内容哈希，授权时无需 AI 复算口径。

---

## 6. 授权模板（Owner 可照此点名）

**路线 ①**

> 「我『邵钟飞』点名授权：采纳 `ONTO1-F06-ACTIVATION-AUTH-01` 的**最小采纳组合**中的路线 ①，签署页 14 已由四席独立具名并有效返回；按本页 §5 逐项点名 `wave_unlock` 范围：＿＿＿＿＿；`hard veto` 三行与 `agent_must_not` 五条原文保留，`gateCeiling=DESIGN_APPROVED` 不变，`qa_attest.py` 通道不放宽；不填任何 AI 代签字段；V1~V9 与 `NOT_MET`/`INCONCLUSIVE` 处置按 D4 逐项核对后另行列明；授权后按本页 §8 顺序连续无人值守执行，清单内不再请示。」

**路线 ②**

> 「我『邵钟飞』点名授权：按 §9 方式把 F-06 覆盖为**独立智能体以自身身份出具的 `AGENT_ISSUED` 判定记录**，**明确不等于人类签署页**；按本页 §5 逐项点名 `wave_unlock` 范围：＿＿＿＿＿；不填 `signedBy` / `attendees[].name` / `namedIndependentQA`、不冒充人类/委员会/四 Owner、不放宽 `qa_attest.py`；`hard veto` 三行与 `agent_must_not` 五条原文保留，原条款文本不删除不改写；授权后按本页 §8 顺序连续无人值守执行，清单内不再请示。」

**路线 ③**

> 「我『邵钟飞』点名决定：F-06 继续 `DEFERRED`，`owner_activated` 与 `wave_unlock` 保持 `BLOCKED`，停在 `qa_pass` / `blocked=false` 合法状态，不解锁、不代签、不宣称生产激活或生产就绪。」

建议授权 marker（**未生效，仅供授权时命名**）：`OWNER_OVERRIDE_20261216_F06`。

### 6.1 机读回执字段与不接受的授权形式

回执字段（AI 预填，Owner 只签名与日期，沿用 `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:40-44` 与建议页 `:106`）：`decisionId`、`subjectRef`、`trigger`、`verdict`、`conditions[]`、`attendees[]`（角色 + 姓名由人类填）、`artifacts[]`（文件 + 内容哈希）、`vetoes[]`、`evidenceRef`、`authorizationScope`、`waveUnlockNaming`、`gateCeiling`、`namedIndependentQA`、`signedBy` / `signedAt`、`effectivity`。

**不接受的授权形式**：空白授权、「按建议办」的口头默许、以沉默/未回复视为同意（`ONTO1-三方评审召集规则-DRAFT.md:86`）、把 `APPROVE_WITH_CONDITIONS` 当条件已关闭（`:134`）、把 `WAIVED_FOR_DEVELOPMENT` / `NOT_EVALUATED` / `INCONCLUSIVE` 当通过（R2 §8 `:242`）、由 AI 代填 `signedBy` 或代四 Owner 签署、由 AI 代勾签署页 14 六项决议、把 `AGENT_ISSUED` 判定记录写成人类签署页等价物。

---

## 7. 授权后执行顺序（**草案，本波与授权前均不执行**）

| 步 | 动作 | 验收 |
|---|---|---|
| 1 | `PLAN` → `ITER` 红测 → 先写 `FAILURES.md` | 红测留证、`max_attempts=3`；无 ITER 红测不得 ACCEPT |
| 2 | 落盘覆盖登记：授权文档新增点名决议段 + 预填回执转正式（候选文件与全部原文 PRESERVED） | 回执 `authorizationScope` / `waveUnlockNaming` 逐项点名值、`signedBy` 由 Owner 填 |
| 3 | 仅在点名范围内改 `loops/ONTO1-ontology-split/LOOP.yaml` 的 `wave_unlock` 状态位，不新造状态词汇 | 逐项差异可复算，未点名项保持 `BLOCKED` |
| 4 | 机读核验 + `make check` + 全波次全量复跑 + `AGENT_ISSUED` 独立复核 | 命令证据 exit 0、不变式未漂移、未闭合项如实披露 |
| 5 | `EVIDENCE.md` / `STATE.json` / `ROLE_BOARD.yaml` / `NEXT_SESSION.md` / `INDEX_BASIS.md` 同步与四项校验 | `make check` / `make evidence-check` / `make memory-check` / `make index-status` |

路线 ③ 不触发以上任何步骤；路线 ①/② 亦**不**把 D4 的其余 releaseCondition 视作已满足。

---

## 8. 非声明与红线

- 本页**不授予**任何授权、不解除 `HUMAN_GATE`、不提升 `gate_state.current`（`gateCeiling=DESIGN_APPROVED`）、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED` / `DEV_SELF_CHECK_PASS`（治理签署口径）、不生成或填写签署页 14、不追加守卫加固、不宣称选项 B 完整治理生效或生产就绪。
- **不代签、不冒充**人类/委员会/四 Owner；不填 `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA`；`qa_attest.py` 通道**不放宽**；`hard veto` 三行、`forbidden_now` 八条、`agent_must_not` 五条、`role_holders`、`no_premature_promotion` 原文 PRESERVED。
- 不改 `specs/CONTRACT_INDEX.yaml`、`specs/ontology/**`、`generated/`（只读）、`loops/ONTO1-ontology-split/LOOP.yaml`、`STATE.json`、`ROLE_BOARD.yaml`、`EVIDENCE.json.independent_qa`、`evidence/gk-ke-semantic-consumption/`，不改既有正式/候选回执；不启用隔离资产、不连真实端点、不用 `git add .`。
- `NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律如实披露、不得计为通过；`INDEX_ABSENT` 如实声明，索引（DERIVED）不得升格为权威事实。
- 未落盘结论 = 不存在：本页为候选 Proposal，只有 Owner 点名授权并落盘回执后才构成受控事实。

---

## 9. 回源索引（全部 `文件:行`）

| 主题 | 位置 |
|---|---|
| F-06 授权项与 AI 不可代签 | `docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md:62,77,82,97,104-108` |
| 四 Owner 分域激活 / `wave_unlock` / `agent_must_not` | `loops/ONTO1-ontology-split/LOOP.yaml:53-60,67-75,719` |
| D4 解锁前置 | `../Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77` |
| §9 独立智能体点名覆盖方式 | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:155-172`；§10 授权范围 `:181` |
| 正式回执（F-06 `DEFERRED`、conditions、disclosure） | `loops/ONTO1-unattended-longhaul/memory/authorization-receipt.FINAL-TARGET.json` |
| W21 边界登记与最终复核 | `loops/ONTO1-unattended-longhaul/evidence/W21-CLOSURE-REGISTRATION.md:10-35`；`W21-FINAL-INDEPENDENT-REVIEW.md` |
| V1~V9 状态不清 | `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:133`；`docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md:10,26,46` |
| 签署页 14 副本性质 | `docs/dispatch/ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md:1,9` |
| 不可解锁项 | `scripts/gate_injection_tests.py:799-813`；`scripts/gk_ke_semantic_consumption.py:264-287`；`evidence/W21-check-20261216T152655Z.log` |
| 波次纪律 / AI 边界 | `.codebuddy/rules/loop-shared-memory/RULE.mdc`；`.codebuddy/rules/workspace/RULE.mdc` §2-4；`AI_GUIDE.md:13-22` |
