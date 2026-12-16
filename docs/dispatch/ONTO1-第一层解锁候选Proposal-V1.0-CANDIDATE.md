# ONTO1｜第一层解锁候选 Proposal V1.0（CANDIDATE / 供签署）

| 项 | 值 |
|---|---|
| 文档编号 | `ONTO1-LAYER1-PROPOSAL-01` / V1.0-CANDIDATE |
| 日期 | 2026-12-15 |
| 编制角色 | `tech_lead`（Baton holder；未交接） |
| 授权来源 | Owner 本会话「授权同意你的建议」＝**最小授权档**：复用 `ONTO1-OWNER-2026-12-11-01`，沿用 §2 默认值，L1 A-Box 采用选项 C，先生成候选 Proposal 草案供签署 |
| 复用决议 | `docs/dispatch/ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md` 附录 A（`ONTO1-OWNER-2026-12-11-01`）；2026-12-11 已由项目 Owner 邵钟飞**会话内具名文字确认**（非手写/非电子签章） |
| 本文性质 | **AI 候选 Proposal**。`CANDIDATE / NOT_SIGNED / NOT_EFFECTIVE`；不是决议、不是签署、不是批准，不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据 |
| 索引新鲜度 | **`INDEX_ABSENT`**（`make index-status` RC=0 + WARN F1/F2；`STRICT=1` FAIL）。**索引未覆盖**，本文全部结论按 GOV-CFI-001 §4 回源 `文件:行`，见 §5 |
| 门禁现状 | `gate_state.current=RETURN_TO_HLD`；`wave_0`~`wave_3`、`owner_activated` 全 `BLOCKED`；`independent_qa=pending/actor=null`；`qa_pass_recorded=false`；冻结包 `14` 哈希 `df2933d1…` 未变 |

---

## 0. 一句话

**本文只把已签决议 `ONTO1-OWNER-2026-12-11-01` 的第一层通路、三个默认口径、选项 C 边界与待裁冲突整理成一份可签署的候选 Proposal；不执行 ② ③、不代签、不改门禁、不提升 Gate、不记 `QA_PASS`。**

第一层目标仅 `wave_0` 解锁（获得实施入口）。`owner_activated` 解锁、L1 A-Box 权威归属与「把业务数据建成 A-Box 本体实例」属第二层，须在第一层完成后**另行点名授权**（`LOOP.yaml:60`；`ONTO1-三方评审召集规则-DRAFT.md:36,62,79`）。

### 先说人话：现在卡在两个问题上，都只有你能回答

| | 卡在哪儿 | 你要回答的一句问话 |
|---|---|---|
| 问题 1（§2） | 「签了 14 也过不了关」的死循环 | V8 这条规则什么时候算改掉？ |
| 问题 2（§4） | 同一天你有两个说法，互相打架 | 12-15 那份「不签 14」的决议，这回算不算解除？ |

这两个问题不是技术难题，是**谁有权拍板**的问题：AI 只能把情况和选项摆出来，不能替你选、不能替你改治理文件。你按 §7 勾选或写一句话即可；在你回答之前，②③ 与门禁一律零动作。

---

## 1. 沿用 §2 三个默认口径（不再逐项请示）

| # | 口径 | 本 Proposal 采用值 | 依据 |
|---|---|---|---|
| 1 | 治理改写 | **同意**：由 Owner 以自身权限改写 `LOOP.yaml.gate_state.wave_unlock.wave_0`，使 `OWNER_REVIEW` + 有效签署页 14 可作为解锁依据；同步修订 V8 判据与 `ROLE_BOARD.yaml.review_panel.record_consequence.gate_effect` | `ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:37,73-78` |
| 2 | C-3-b 填名方式 | **姓名手写填入、冻结包不动**（哈希 `df2933d1…` 保持），不重发 V1.2 包 | 同上 `:38`；`:57` |
| 3 | 秘书处汇总人栏 | 单人场景下由 Owner 一并填写（TL 是 AI 会话，无签署资格） | 同上 `:39` |

> 口径 1 的执行主体是 **Owner 本人书面改写**，不是 AI。附录 A 第 5 条明令「TL / AI 不得代改上述治理文件、不得代签、不得据此提前提升门禁」（`:98`）。

---

## 2. 第一层通路与顺序（**顺序不可反**）

| 步 | 动作 | 执行者 | 现状 |
|---|---|---|---|
| ① | 签附录 A 决议 | Owner 本人 | **已完成**（会话内文字确认；`STATE.json.owner_decision_20261211.appendix_a_signature`） |
| ② | 在 `14` 的纸质/另存签署件上**手写**勾选六项结论、知悉三项、填姓名/签字/日期 | **Owner 本人** | 未完成；AI 代勾会使签署件无效（V8） |
| ③ | 把签署件放进 `docs/review/` 并通知 | Owner 本人 | 未完成 |
| ④ | 受理判定 V1~V9、`review-submission-verdict.json`、归档与 24h 四载体更新 | TL / AI（**在 ②③ 完成后**） | 未执行，判据表与命令已备（最小方案 §5 附录 B） |
| ⑤ | 治理改写生效 → `wave_0` 解锁 | **Owner 书面改写**（第 5 条三项条件满足后） | 未执行；`RETURN_TO_HLD` 不变 |

§3 的六项技术结论建议稿（`ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:43-57`）保持 **AI 候选，不代勾**；`14` 冻结包内文件不得改动。副本 `docs/dispatch/ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md` 为空白另存件，其 `:123` 明确「顺序不可反」。

### 问题 1（人话版）｜「签了 14 也过不了关」的死循环

**发生了什么**：有一项检查叫 V8，要求「四个评审席是四个不同的自然人」。单人开发场景下四席都是你，所以 V8 一定判不通过（`ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md:123`；最小方案 `:59`）。

你在 12-11 签的附录 A 决议里说：**把这条改成"单人场景也算数"**。但决议第 5 条又写：**要等 V1~V9 九项检查全部通过，这个改写才生效**（`:97`）。

于是变成死锁：

```
改写没生效 → V8 判不通过 → 九项不可能全过 → 改写还是不生效 → …
```

所以「只差把 14 签了」这条路走不通（此前已登记在 `memory/INDEX_BASIS.md` 条目 48；`NEXT_SESSION.md:709`）。

**需要你回答的一句话**：V8 这条规则，什么时候、以什么方式算改掉？请在下面挑一个（或写你自己的办法）：

- ☐ **A**：我以 Owner 权限书面宣布 V8 改写**自本决议签署之日起生效**，并注明日期与依据；先改判据，再走 ② ③、再跑 V1~V9。
- ☐ **B**：本轮**不走第一层**，维持 `RETURN_TO_HLD`，本文只作存档参考。
- ☐ **C**：其他办法（请写清楚：＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿）。

**为什么我不能自己决定**：这属于"改写治理判据"，附录 A 第 5 条和 `LOOP.yaml:68-75` 都写明 AI 不得代改、不得代签、不得据此提前提升门禁。我能做的是：你选定后，把需要的文书草稿、判定表和复跑命令准备好，交给你签。

---

## 3. 选项 C｜L1 A-Box 定义的候选边界（**本轮不落盘任何 KERT 文件**）

> **R2 覆盖声明（2026-12-16，Owner 强制要求）**：本节"采用 C / 不采用 B"及选项 C 的 `NOT_AUTHORITATIVE / NOT_EFFECTIVE` 边界**已被 Owner 新决议覆盖**：目标态改为**选项 B —— L1 A-Box 权威正式迁入 KERT**。本节保留为历史候选记录，不作现行约定；现行口径见 `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md` R2 §0/§3 与 `loops/ONTO1-ontology-split/memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十七。生效前置不变：ADR + T-8 数据平台方书面同意回执 + 合同源变更 + `make generate`/`check`；**未取得书面同意前权威仍归数据平台方**，不得宣称迁移已生效。

| 项 | 内容 |
|---|---|
| 采用 | **C**：KERT 落「演示级 / SIM 暂定 L1 A-Box 定义」，标注 `NOT_AUTHORITATIVE / NOT_EFFECTIVE`；L1 实例权威仍留**数据平台方** |
| 不采用 | A（KERT 仅消费方，不满足「放 KERT」诉求）· B（正式迁入 KERT，需推翻目标形态 + ADR + 数据平台方书面同意 + 三方评审 T-8） |
| 依据 | `Leibniz-KERT/specs/ontology/PROVENANCE.md:66` 目标形态是**独立受保护语义契约库**（GITS/KERT 均为单向钉值消费方）；`ONTO1-三方评审召集规则-DRAFT.md:36,62,79` 的 T-8 与 §4 规定 **L1 实例权威 / 投影生效 hard veto 归数据平台方** |
| 与既有口径一致性 | 附录 A 第 4 条（最小方案 `:84-95`）D1~D4 均为「暂定 / 不生效」登记；D4 维持 SIM 临时权威 `NOT_EFFECTIVE`，D3 命名空间 IRI 保持 `PENDING:{NS-L1}` |
| 允许的动作 | 仅生成 `CANDIDATE / NOT_EFFECTIVE` 的 SIM 暂定定义**草案**（后续授权后落 KERT 指定路径）；足以支撑「把业务数据建成 A-Box 本体实例」的**演示**目标，不谎称权威 |
| 禁止的动作 | 不得写成正式权威、不得触发投影合同生效、不得声称 `DESIGN_APPROVED` / 生产可用、不得据 `OWNER_REVIEW` 声称委员会批准、不得签发国标符合性表述 |

---

## 4. 问题 2（人话版）｜同一天你有两个说法，哪个算数

**发生了什么**：2026-12-15 你在 KERT 落过一份具名决议（`Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml`，`status: OWNER_CONFIRMED`），里面写明：

- **不签 14、不准备签署材料**（D2，`:58-62`）；
- **正式解锁、独立 QA 等一律暂缓**，且「均需另行点名授权」（D3，`:63-73`）；
- **不生成/填写签署页 14、不修改 GITS 仓库**，也不构成 Gate 提升、`QA_PASS`、`DESIGN_APPROVED`（`non_decisions`，`:78-86`）。

之后你在本次会话又说「授权同意你的建议」，采用最小授权档推进第一层——而第一层就包含"签 14、准备签署材料、在 GITS 写这份草案"。

**冲突点**：两份都是你本人的决定，属于同一级权威。我不能自己挑一个当作有效、把另一个悄悄作废，所以先把两者并列摆出来。

**需要你回答的一句话**：12-15 那份「不签 14」的决议，这回算不算解除？请挑一个：

- ☐ **A**：以**本会话授权为准**，解除 12-15 决议中 D2 与 `non_decisions` 对 ②③ 及本草案的限制；②③ 可以启动。
- ☐ **B**：以 **12-15 决议为准**，②③ 继续暂停，本文只作候选草案存档，不作执行依据。
- ☐ **C**：只解除其中一部分（请写明哪些：＿＿＿＿＿＿＿＿＿＿＿＿）。

**你回答之前**：不执行 ②③、不生成或填写 14、不改任何治理文件、不动冻结包。本文目前只是 `CANDIDATE / NOT_SIGNED / NOT_EFFECTIVE` 的候选草案，落在 GITS `docs/dispatch/` 这件事本身也一并请你确认（选 A 即视为确认）。

---

## 5. 回源依据（索引 `INDEX_ABSENT` ⇒ 全部回源）

| # | 结论 | `文件:行` |
|---|---|---|
| 53 | 附录 A 决议已由 Owner 具名文字确认，但**未生效**：第 5 条三项条件仅满足 1/3；三项治理判据均未改 | `ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:11,66-101`；`loops/ONTO1-ontology-split/STATE.json`（`owner_decision_20261211.appendix_a_signature`） |
| 54 | `owner_activated` 与 Wave 0~3 均 `BLOCKED`；`no_premature_promotion` 禁止以自检/Owner 发函提前提升门禁 | `loops/ONTO1-ontology-split/LOOP.yaml:55-60,75` |
| 55 | L1 A-Box 权威/投影生效的 hard veto 属数据平台方；KERT 目标形态为独立受保护语义契约库，GITS/KERT 均为单向钉值消费方 | `docs/governance/ONTO1-三方评审召集规则-DRAFT.md:36,62,79`；`Leibniz-KERT/specs/ontology/PROVENANCE.md:66` |
| 56 | 同日 KERT Owner 决议维持 SIM 车道、禁签 14/备签署材料、暂缓正式解锁与独立 QA | `Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:47-86` |

---

## 6. 分工与自检清单（签署后我可代做，均**不落权威状态**）

- 可代做：复跑包自洽门禁 `python3 scripts/onto1_review_package_check.py --gate`、生成 V1~V9 判定表、按已签条文同步**台账记录类型口径**（不改门禁）、准备 L1 A-Box SIM 暂定定义草案（后续授权后落 KERT 指定路径）、维护 Excel 标注。
- 不可代做（红线）：代签决议 / 代勾六项结论或知悉项 / 代填姓名签字日期 / 书面改写治理判据 / 改 `LOOP.yaml` 或 `ROLE_BOARD.yaml` 门禁 / 记 `QA_PASS` / 提升 Gate / 充当独立 QA / 把建议结论登记为正式权威事实（`AI_GUIDE.md:19`；`LOOP.yaml:68-75`；`ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:118-124`）。
- 收工核对：`make memory-check LOOP=ONTO1-ontology-split` · `make evidence-check LOOP=ONTO1-ontology-split` · `make index-status`（声明 `INDEX_ABSENT`）；冻结包 `14` 哈希 `df2933d1…` 不变；`specs/`、`generated/`、`docs/review/` 零改动。

---

## 7. 你只需填这一页（**留空，由 Owner 本人填写**）

```
问题 1「V8 什么时候算改掉」（§2）：  ☐ A 书面宣布先改判据  ☐ B 本轮不走  ☐ C 其他：________
问题 2「12-15 决议算不算解除」（§4）：☐ A 以本会话授权为准  ☐ B 以 12-15 决议为准  ☐ C 部分解除：______
本候选 Proposal 整体意见：          ☐ 同意推进第一层  ☐ 不同意  ☐ 其他：____________
独立 QA 具名人（属第二层，现在不填也行）：____________________
签署人：________________    日期：____________
```

> 不填也没关系：默认维持现状（`RETURN_TO_HLD`、②③ 零动作），不会因此产生任何门禁或签署后果。

---

## 8. 禁止声明

- 本文**不启动** Wave 0，不改变 `RETURN_TO_HLD`、Wave 0~3、`owner_activated` 任何状态位；不构成 V1~V9 判定、`DESIGN_APPROVED` 或 `ARCHITECTURE_COMMITTEE_APPROVED`。
- 本文不构成签署页 `14` 的生成或填写，不改变冻结包哈希；不构成 `QA_PASS` / `DEV_SELF_CHECK_PASS`。
- 第二层（L1 A-Box 权威归属、`owner_activated` 解锁、A-Box 实例建成）须第一层完成后**另行点名授权**；本轮零实现、零 KERT 写入、零门禁写入。
