# ONTO1｜附录 A 第 5 条生效时点补充决议 V1.0（CANDIDATE / 供 Owner 签）

| 项 | 值 |
|---|---|
| 建议决议编号 | `ONTO1-OWNER-2026-12-15-02`（待 Owner 确认） |
| 日期 | 2026-12-15 |
| 编制角色 | `tech_lead`（Baton holder；仅起草） |
| 触发 | Owner 对 `ONTO1-第一层解锁候选Proposal-V1.0-CANDIDATE.md` 问题 1 **选 A**、问题 2 **选 A**（会话内文字确认，非手写签名、非电子签章） |
| 本文性质 | **AI 候选 Proposal**，`CANDIDATE / NOT_SIGNED / NOT_EFFECTIVE`；不是决议、不是签署；不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据 |
| 索引新鲜度 | `INDEX_ABSENT`；索引未覆盖，结论全部回源 `文件:行` |

---

## 一句话

**把已签的附录 A 决议（`ONTO1-OWNER-2026-12-11-01`）里"改写要等九项检查全过才生效"这句改掉：改写自本补充决议签署之日起生效，从而解开"V8 不过 → 九项不全过 → 改写不生效"的死循环。** 本文只起草条文，由 Owner 本人签并以其权限改写治理文件；AI 不代改、不代签、不提升 Gate。

---

## 1. 拟签条文（**供签草稿，签署栏留空**）

```
决议编号：ONTO1-OWNER-2026-12-15-02
签署主体：项目 Owner（邵钟飞）          生效：本决议签署之日起
上位依据：ONTO1-OWNER-2026-12-11-01（附录 A，2026-12-11 已具名文字确认）
          2026-12-15 Owner 本会话裁定：问题 1 选 A、问题 2 选 A

第 1 条  附录 A 第 5 条中「V8 判据改写以 V1~V9 判定 ACCEPTED 为生效条件」
         的时点约束予以解除。V8 判据改写自本决议签署之日起生效，
         不以 V1~V9 受理结果为前提；V1~V9 仍在有效签署页 14 回收后照常判定，
         其中 V8 按改写后口径记录为 OWNER_REVIEW，不作为 FAIL。
         本条只解决生效时点的循环依赖，不放宽任何技术判据：
         V1~V7 的勾选/签字/知悉要求、V9「不得提前提升门禁」全部不变。

第 2 条  沿用附录 A 第 2 条已签措辞，由 Owner 本人书面改写以下三处：
         (1) LOOP.yaml.gate_state.wave_unlock.wave_0：
             「BLOCKED → CONDITIONAL：OWNER_REVIEW 有效签署页 14 返回，
               V1~V7 / V9 全过，V8 记录为 OWNER_REVIEW（不作为 FAIL）」；
         (2) memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md 的 V8 判据：
             单人场景下四席同一自然人如实登记为 OWNER_REVIEW，
             不作为 INVALID_RETURN；不得记 ARCHITECTURE_COMMITTEE_APPROVED；
         (3) ROLE_BOARD.yaml.review_panel.record_consequence.gate_effect：
             同步为「OWNER_REVIEW 情形下不构成委员会批准 ⇒
             wave_0 的 CONDITIONAL 条件按第 (1) 项判定」。
         附录 A 第 3 条继续有效：不跳过合同先行、不豁免独立 QA、
         不豁免 D1~D4 未决期间禁止动作、不豁免五态纪律；
         DESIGN_APPROVED 仍只表示「设计基线 + 实施入口」，不含实现 / QA / 激活。

第 3 条  执行主体：上述三处治理判据的书面改写由 Owner 本人完成；
         TL / AI 不得代改、不得代签、不得代勾 14、不得据此提前提升门禁
         （附录 A 第 5 条；LOOP.yaml:68-75；AI_GUIDE.md:19）。
         工具化判据 scripts/onto1_signature_verify.py 的 V8 / gate_effect 分支
         属实现层，如需同步修改，须 Owner 另行点名授权；本决议不授权之。

第 4 条  2026-12-15 KERT Owner 决议
         （Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml）
         的解除范围：仅解除 D2 prohibitions 与 non_decisions 中
         对 ② 手写填写 14、③ 交回签署件，以及本候选草案落在 GITS 的限制。
         D3 DEFER 事项（候选目录/账本提交、正式解锁、独立 QA、B 组窗口、
         索引刷新窗口、4b 逐字比对）仍须另行点名；
         non_decisions 中「不构成 Gate 提升 / QA_PASS / DESIGN_APPROVED」
         与「不授权正式解锁」继续有效。

第 5 条  本决议不构成 14 号签署页的生成或填写，不改变冻结包哈希
         df2933d1e183b9d50e…；不构成 wave_0 解锁、Gate 提升或 QA 结论。
         ②③ 仍须 Owner 本人手写勾选与交回后，方进入 V1~V9 受理判定。

签署：________________   日期：____________
```

---

## 2. 为什么这样写（回源）

| 事实 | `文件:行` |
|---|---|
| 死循环：V8 因四席同一自然人不通过，而改写又以 V1~V9 `ACCEPTED` 为生效条件 | `ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md:123`；`ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:59,97`；`memory/INDEX_BASIS.md` 条目 48 |
| 附录 A 第 2 条改写措辞与第 3 条不放宽技术内容的边界 | `ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:73-83` |
| V8 现行判据原文与 `INVALID_RETURN` 门禁零动作 | `loops/ONTO1-ontology-split/memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:40,43-45` |
| V8/V9 工具化判定与单签禁记委员会批准 | `scripts/onto1_signature_verify.py:30,83,119` |
| 12-15 KERT Owner 决议的 D2 / D3 / 非决议项范围 | `Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:47-86` |
| `agent_must_not` 与 `no_premature_promotion` | `loops/ONTO1-ontology-split/LOOP.yaml:68-75` |

---

## 3. 本轮 AI 未做 / 下一步

**未做**：未改 `LOOP.yaml`、`ROLE_BOARD.yaml`、V8 判据预案、`scripts/onto1_signature_verify.py`、`STATE.json`、`EVIDENCE.md`；未生成或填写 14、未代勾六项结论、未代填姓名日期、未记 `QA_PASS`、未提升 Gate；冻结包 01~14 未动。

**Owner 下一步（②③，均为本人动作）**：按 `ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md` 附录的候选填写指引，在另存副本上手写勾选六项结论与知悉三项、填「邵钟飞」及日期（四席 + 秘书处汇总人），冻结包内 14 不动；把签署件放进 `docs/review/` 并通知。**签本补充决议与填 14 的顺序：先签本决议（使 V8 改写生效），再填 14，再交回**（顺序不可反，`ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md:123`）。

**交回后我可代做**：复跑 `python3 scripts/onto1_review_package_check.py --gate`、生成 V1~V9 判定表、按已签条文同步台账记录类型口径（不改门禁）、`evidence/review-submission-verdict.json` 归档字段准备；`make memory-check` / `make evidence-check` / `make index-status`。
