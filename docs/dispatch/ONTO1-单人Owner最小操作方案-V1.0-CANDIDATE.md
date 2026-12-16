# ONTO1｜单人 Owner 最小操作方案 V1.0（CANDIDATE）

| 项 | 值 |
|---|---|
| 文档编号 | `ONTO1-OWNER-MINACTION-01` / V1.0-CANDIDATE |
| 日期 | 2026-12-11 |
| 编制角色 | `tech_lead`（Wave -1 只读准备；Baton 未交接） |
| 触发 | Owner 决定「维持 `OWNER_REVIEW`、具名评审人=项目 Owner、并行推进、按 TL 建议处理」 |
| 当前门禁 | `RETURN_TO_HLD`；Wave 0~3 与 `owner_activated` 全 `BLOCKED` |
| 本文性质 | **候选 Proposal**。不是决议、不是签署、不是批准；AI 不代签、不代勾、不代改治理口径 |
| **决议签署状态（2026-12-11 更新）** | 附录 A 决议**已由项目 Owner 邵钟飞具名确认签署**（会话内文字确认，非手写/非电子签章）；**决议未生效** —— 第 5 条三项生效条件中仅第 1 项满足。**动作 ① 已完成，剩 ② 填 `14` ③ 交回** |

---

## 0. 一句话

**你只需做 3 个动作**，其余（打包、自证、归档、哈希、V1~V9 判定、24h 门禁更新、D1~D4 回执登记）全部由我准备好并代执行。

---

## 1. 三个动作

| # | 你做什么 | 我已备好 | 做完之后我做 |
|---|---|---|---|
| **① 签一份决议** | 在**附录 A** 签署区签名 + 日期；顺手确认其中 3 个口径（§2） | 决议全文、治理口径改写条文、D1~D4 最小处置回执 | 按决议更新台账、`ROLE_BOARD.yaml` 的记录类型口径（**不改门禁**） |
| **② 填 `14`** | 在 `docs/review/ARCH-ONTO-2026-001-rereview-package/14-书面复审决议签署页.md` 上，按 §3 建议值**手写**勾选六项决议、填姓名与日期（**包不动**） | §3 六项建议稿（含事实依据与理由）、姓名栏指引 | 复跑包自洽门禁；若哈希变化按 §2 口径 B 处理 |
| **③ 交回** | 把签署件放进 `docs/review/` 并通知我一句 | 归档命名、`sha256`、`evidence/review-submission-verdict.json`、V1~V9 判定表 | 1 个工作日内按《结论回收与门禁更新预案》V1.0 更新四载体并通知角色 |

> 单人场景下**没有真正的"发出/催办/收回"**：C-1-b~e 合并为「你自己签、自己交回」，送审函 `13` 不对外发文，仅作包内程序件。这符合 `OWNER_REVIEW` 的定义，但**不改变任何判据强度**。

---

## 2. 只需你点头的 3 个口径（其余我按默认执行）

| # | 口径 | 默认（我按此准备） | 另一选项 |
|---|---|---|---|
| 1 | **治理改写**（附录 A） | 同意：以 Owner 权限改写 `wave_0` 解锁条件，使 `OWNER_REVIEW` + 有效签署页可作为解锁依据 | 不同意 ⇒ **Wave 0 保持 BLOCKED**，本轮只能停在 Wave -1 |
| 2 | **C-3-b 填名方式** | **姓名手写填入、冻结包不动**（哈希 `df2933d1…` 保持，包自洽不被破坏） | 重发 V1.2 包（新哈希 + 重跑 integrity/zip 自证），工作量大 |
| 3 | **秘书处汇总人栏** | 单人场景下由你一并填写（V6 要求该栏有签字与日期；TL 是 AI 会话，无签署资格） | 你另指定一名自然人 |

---

## 3. `14` 号六项技术结论建议稿（**AI 候选，不代勾**）

> 这是「供你审阅后自行勾选」的建议，不是结论。事实依据均可复算；**勾选与签字必须由你本人完成**（`LOOP.yaml:68-75` `agent_must_not`、`OWNER_REQUESTS.md:54` 回执模板）。

| 决议 | 建议值 | 事实依据 | 你只需 |
|---|---|---|---|
| 1 门禁结论 | **`PASS_WITH_REQUIRED_CHANGES`**（附条件），不建议直接 `DESIGN_APPROVED` | D1~D4 未决、条件 8 消费者扫描 `IN_PROGRESS`（`MANIFEST.md:48`）；`1a` 必要条件填「D2/D3/D4 签署前相应波次不得开工」 | 勾第 2 项 + 填 1a |
| 2 批准范围 | **确认缩小批准范围路线** | GB/T 条款级对齐已移出本次基线（复审包 `10` 号）；禁止 `CONFORMANCE` 字样 | 勾第 1 项 |
| 3 四态分离 | **确认** | 设计 V2.0 §10 状态机；决议 3 原文 | 勾第 1 项 |
| 4 16 项缺陷 | **有条件**，未关闭项列「条件 8（扫描 IN_PROGRESS）· D1 · D2 · D3 · D4」 | `02-整改处置报告-V2.0.md` §二证据列；`MANIFEST.md:48` | 勾「有条件」+ 填表 |
| 5 32→45 映射 | **认可** | 保留 19 / 迁移重构 10 / 转制品 3 / 退役 0；`04-基线32项映射表.md` sha256 `c4f00811…` 可复算 | 勾「认可」 |
| 6 D1~D4 登记 | **认可登记**（含未决禁止动作） | `11-外部依赖登记表.md` 四要素齐全；`OWNER_REQUESTS.md:22-27` | 勾「认可登记」+ 勾 D1~D4 四格 |
| 知悉三项 | **全部勾** | 包内 `MANIFEST.md:47-49` 三条声明 | 勾 3 个框 |

**签署表**（沿用 §2 口径 2/3，姓名手写、包不动）：四席 + 秘书处汇总人均填「邵钟飞」及同一日期；`OWNER_REVIEW` 情形下**不得**在结论里写 `ARCHITECTURE_COMMITTEE_APPROVED`。

**V1~V9 预判**：V1~V7、V9 可通过；**V8 仍将判为不通过**（四席同一自然人）⇒ 按现行判据会 `INVALID_RETURN` / 门禁零动作。这正是附录 A 要改写的那一条——**必须先签决议，再交回签署页**，顺序不能反。

---

## 4. 附录 A：待签《Owner 决议 + 治理口径修订》草案

```
决议编号：ONTO1-OWNER-2026-12-11-01
签署主体：项目 Owner（邵钟飞）        生效：签署之日起

第 1 条  确认本轮书面复审结论按 OWNER_REVIEW 归档；不记
         ARCHITECTURE_COMMITTEE_APPROVED。评审四席由本人兼任，
         系单人开发场景下的组织形式事实，如实登记，不声称独立性成立。

第 2 条  以 Owner 权限改写 LOOP.yaml.gate_state.wave_unlock.wave_0 为：
         「BLOCKED → CONDITIONAL：OWNER_REVIEW 有效签署页 14 返回，
           V1~V7 / V9 全过，V8 记录为 OWNER_REVIEW（不作为 FAIL）」。
         同步修订：《结论回收与门禁更新预案》V1.0 的 V8 判据，
         ROLE_BOARD.yaml.review_panel.record_consequence.gate_effect。

第 3 条  该改写只调整「评审组织形式」，不放宽任何技术内容：
         不跳过合同先行、不豁免独立 QA、不豁免 D1~D4 未决期间禁止动作、
         不豁免五态纪律、不得据 OWNER_REVIEW 声称委员会批准或生产可用。
         DESIGN_APPROVED 仍只表示「设计基线 + 实施入口」，不含实现/QA/激活。

第 4 条  并行推进 D1~D4 的最小处置（基于演示数据的 SIM 暂定路线，
         详见 ONTO1-L1-八类术语-SIM演示数据暂定绑定-V1.0-CANDIDATE.md）：
         D1 维持「已移出本次基线」，不恢复条款级对齐；
         D2 维持 O-06「正式关系发布 NOT_AUTHORIZED」；磁盘口径为
            30 条 SIM 已批准关系实例（12 requiresProduct + 18 complementsProduct）
            + 10 条未解析（8 待补产品卡 / 2 作废），不是「40 处 QUARANTINED_UNRESOLVED」；
            `LOOP.yaml:136-141` 的 12 是配置 v1.1.0 之前的隔离口径。仅以
            SIM-PRODUCT-CATALOG 的 13 个产品身份实例作为演示夹具；
         D3 不批准根域字面量，命名空间 IRI 保持 PENDING:{NS-L1}；
         D4 维持 SIM 临时权威路线 NOT_EFFECTIVE，CQ1/CQ2 保持 NOT_EVALUATED；
         O-D4-2 沿用 O-08「B 过渡 → A 目标」。
         以上均为「暂定/不生效」登记，不产生任何正式权威。

第 5 条  生效条件：本决议签署 + 有效签署页 14 回收 + V1~V9 判定 ACCEPTED。
         TL / AI 不得代改上述治理文件、不得代签、不得据此提前提升门禁。

签署：________________   日期：____________
```

---

## 5. 附录 B：我准备好的命令（你交回签署件后由我执行）

```bash
cd /home/szf/dev/gits-cbanking
python3 scripts/onto1_review_package_check.py --gate
make memory-check LOOP=ONTO1-ontology-split
make evidence-check LOOP=ONTO1-ontology-split
```

打包自证命令（本机无 `zip` 命令，用 Python 标准库等价替代）见 `docs/dispatch/ONTO1-Wave0输入锚点核对表-V1.0-CANDIDATE.md` §4。归档命名与 `review-submission-verdict.json` 字段见《结论回收与门禁更新预案》`:46-49`。

---

## 6. 禁止声明

- 本文**不启动** Wave 0；未签决议、未回收有效签署件前保持 `RETURN_TO_HLD`。
- 不得由 AI 代填 `13`/`14` 签署栏、代勾六项技术结论、代改 `LOOP.yaml` / `ROLE_BOARD.yaml` 治理规则、充当独立 QA。
- 不得据 `OWNER_REVIEW` 声称 `ARCHITECTURE_COMMITTEE_APPROVED`、委员会批准、实现完成或生产可用；不得签发任何国标符合性表述。
- `PASS_WITH_REQUIRED_CHANGES` 不得写成 `DESIGN_APPROVED`；D1~D4 未决、`WAIVED_FOR_DEVELOPMENT` / `NOT_EVALUATED` 不得当通过。
- 附录 A 的治理改写只降低组织形式要求，**不降低任何技术门禁**。
