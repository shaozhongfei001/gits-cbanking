# ONTO1｜**Owner 决议落地台账**（O-01 ~ O-13）

| 项 | 值 |
|---|---|
| 决议来源 | `docs/dispatch/ONTO1-Owner决议建议与授权边界-V1.0.md` |
| 输入 SHA-256（被审对象） | `846f10bb5099d52ac5b91be8d663cd5ff97bb886d2786839bf0a3aa38da6c5e1` |
| 确认形态 | **人类 Owner 于 2026-09-21 会话中确认采用 O-01~O-13**（**文件 §四 的签署栏仍留空**；正式签署件如另出，以签署件为准、本台账随之更新） |
| 落地日期 | 2026-09-21 |
| 落地角色 | TL（AI，`implementation_actor=tech_lead`） |
| **项目门禁** | **`RETURN_TO_HLD` 不变**；`DESIGN_APPROVED=NO` · `WAVE_0_STARTED=NO` · `INDEPENDENT_QA=PENDING/actor=null` |
| **红线** | **不自签、不代签、不把本台账扩写为 `DESIGN_APPROVED`/`QA_PASS`/生产权威/正式银行口径**；SIM 只对**模拟试点**有效 |

> **落地纪律**：本台账只执行决议原文（§五 允许的 6 类动作 + O-12 要求的守卫整改）。任何超出此范围的"顺手推进"都属越界，**不做**。

---

## 一、逐项落地状态（13 项）

| # | Owner 结论 | **立即生效范围（TL 已落地）** | **仍阻塞 / 待人类或外部** |
|---|---|---|---|
| **O-01** | 批准发起书面复审（`APPROVED_WITH_CONDITIONS`），**≠ 复审通过** | ① 采用 13 号送审函 + 14 号签署页 + V1.1 自含包**发起**；② 目标回收日 **2026-10-09**；③ 落地"发出前硬条件"（重打包 → 双清单比对 ⇒ `SENT_PACKAGE_IDENTICAL` → `wi_review_package_integrity` exit=0）并归档；④ V1~V9 共九项有效性检查清单就位；⑤ **评审组四角色**（主席 / 本体语义架构 / 数据治理 / 集成架构，秘书处仅分发汇总、**不投票不代签**）写入送审操作卡 | **具名评审人与渠道**须人类 Owner 填入；**签署页 14 返回并过V1~V9 共九项校验**前，`Wave 0` 保持 `BLOCKED`；任何委员提出未关闭 BLOCKER ⇒ 维持 `RETURN_TO_HLD` |
| **O-02** | 任命 Public Semantic Owner（**临时**） | 角色板写入 `INTERIM`：授权范围 = L1 候选定义/术语准入/兼容性裁定 · ADR 语义侧联签 · CQ1/CQ2 语义验收 · D-4/D-5 逐项映射判断；**任期**至正式任命或 `OWNER_ACTIVATED`（较早者） | **限制**：不得代委员会 / 域名 Owner / Data Owner / 产品 Owner / **独立 QA**；**不得独自把候选资产标 `ACTIVE`** |
| **O-03** | 任命 Integration Contract Owner（**临时**） | 角色板写入 `INTERIM`：L4 注册表 · JSON Schema/LinkML 合同 · 版本兼容政策 · 三方评审召集 · CQ4/CQ5 合同验收 | **隔离**：可与 O-02 同一人，但**逻辑职责/决策记录/制品版本必须分开**；**本人不得充当独立 QA**；**作为实现作者时不得单人批准合并** |
| **O-04** | 词表 Owner 采用"**双责任、单语义 Owner**" | 登记：PSO 管 `TaskTypeScheme` **含义/层级/代码弃用/映射**；ICO 管**序列化与消费约束**；**语义冲突以 PSO 的受控词表版本为准，接口不得反向改写词义** | 无新增阻塞 |
| **O-05** | D3：**批准政策，不批准根域字面量**；Wave 2 继续阻塞 | 记录 6 条强制政策（中立 HTTPS 域 / ontology IRI 稳定 + version IRI 指向不可变版本 / 解析端点支持内容协商 / 旧 `gits:` 标 `LEGACY` 走显式映射与退役窗口 / `latest` 仅导航**禁止作生产钉值**、生产必须固定 version IRI + 内容哈希 / **禁止 `bank.example` 等占位进入正式制品**）；ADR 采用"建议结构仅作**模板**"口径 | **真实根域 + DNS/HTTPS 控制 + 解析机制 + 持久性承诺**须语义架构 Owner 与域名/基础设施 Owner **联签**；**Wave 2 保持 `BLOCKED`** |
| **O-06** | D2：`RETURNED_FOR_ITEMIZED_PRODUCT_DECISION`，**不替产品 Owner 猜测** | 40 处关系**全部**置 `QUARANTINED_UNRESOLVED`（落地台账 §二 + 隔离登记表）；**不进入 ACTIVE 关系图**、不参与推荐/资格判断/GraphRAG 事实回答；**CQ3 保持 `NOT_EVALUATED`**；可另建**明确标识为 SIM** 的正负夹具验证引擎（夹具通过 ≠ 40 条内容获批） | **产品 Owner 按逐条证据完成三分类**后方可解除内容阻塞（有意保留的 **P1** 阻塞） |
| **O-07** | D4：选 **SIM 临时声明**路线（`APPROVED_WITH_CONDITIONS`） | SIM 声明写入 3 个临时权威数据产品：**`SIM-CUSTOMER-MASTER`**（Party/Organization/LegalEntity/CustomerRole）· **`SIM-GROUP-REGISTRY`**（EnterpriseGroup/GroupMembership）· **`SIM-PRODUCT-CATALOG`**（ProductOffering，**关系仍受 O-06 隔离**）；`SourceIdentifier` **六必填**（`sourceSystemId`/`sourceObjectType`/`sourceRecordId`/`sourceVersion`/`observedAt`/`authorizationBasis`），缺失 ⇒ 具名拒绝 `MISSING_SOURCE_IDENTIFIER`；`effectiveFrom/effectiveTo` **不塞入** SourceIdentifier；freshness **相对 `scenarioAsOf`**（Party/CustomerRole 24h · Organization/LegalEntity 7d · EnterpriseGroup/GroupMembership 7d · ProductOffering 24h）；合同 `simulationOnly=true`、**无生产写回、无正式银行权威声明** | 投影合同**仍 `NOT_EFFECTIVE`**：生效前须 **Schema 校验 + 正负夹具 + 来源/时点/版本校验 + 独立 QA**；**生产数据 Owner 对真实银行源系统的正式确认**仍缺（不可由 SIM 外推） |
| **O-08** | C-2 / O-D4-2：选 **"B 过渡 → A 目标"**（`APPROVED`） | 登记过渡期规则：L1 `SourceIdentifier` 与 `core.ExternalIdentifier` **并存**；**L4 登记显式映射合同 + 字段完备性门禁**；缺 `sourceVersion`/`observedAt`/`authorizationBasis` 的旧记录**只能标 `PARTIAL_MAPPING`**，不得伪装完整映射；**C-2 碰撞未关闭前 CQ1 不得标 `PASS`**；目标态定义（`core.ExternalIdentifier` 升级为集成序列化/兼容视图并**逐步退役**）登记为演进方向 | **进入目标态前**必须开放 **GK-KE 回归窗口**并通过旧消费者兼容测试；映射合同与一致性门禁**未落地前 B 不视为可用** |
| **O-09** | D1：**批准获取与条款级参照对齐**，**继续移出设计基线**（`APPROVED`） | 目标日 **2026-10-09**；标准管理员获取、PSO 接收；**未形成条款矩阵前不发布** `REFERENCE-ALIGNMENT.md` 条款版；**不得使用"符合/认证/全量继承"表述**，**不得使用 `CONFORMANCE` 文件名**；D1 **不阻塞**书面复审与 Wave -1 | 文本到手 + 条款矩阵 + 单独复审（**T2~T4**） |
| **O-10** | D-4 / D-5：**维持保守策略**（`APPROVED`） | 登记 5 条：① `RETAINED_AUTHORITY_MOVED` **不得批量**赋 `owl:equivalentClass`；② `REMODELED` **默认不得**赋 SKOS `exactMatch`；③ **权威主体改变既不证明等价也不证明不等价**，是否等价**必须逐项**比较定义/外延/约束/身份规则/时间语义；④ 证据不足时用**项目迁移状态**表达，**不用强语义映射掩盖不确定性**；⑤ **任何单项放行**须有**术语差异表 + 回归结果 + PSO 决议** | 逐项放行须由 **PSO（INTERIM）** 决议并留证 |
| **O-11** | D-7：**原则上追认**"指针化收敛"（`APPROVED_WITH_CONDITIONS`） | 登记 4 条件：① 三文件**必须具名 + 当前哈希 + 历史来源**；② 历史内容**只读保留**，**不静默删除/改写 Git 历史**；③ 新版本**只维护指针/映射**，不复制第二份可编辑真相；④ **KERT 维护方书面确认后**才解除"KERT 零新增写入"限制 | **未提供三文件清单与签署回执前，本项不视为执行完成**（文件清单见 `memory/TL-DECISIONS-W-1.md` D-7 与 `evidence/` 记录） |
| **O-12** | refalign：`APPROVED_WITH_REQUIRED_CHANGES`（**只作临时发文语法守卫**，不作永久语义真相门禁） | **已整改三项**（详见 §三）：① **单字误报**（否定识别改**词级/行首动词**规则）；② **可读审计证据**（由 `sha256\|len` 改为 `sourceRef + file_sha256 + line/object id + 脱敏摘要`）；③ **防"零候选/exit=0 假绿"**（固定守恒量 + **内置必败变异**）；并登记**重记触发条件** | **不批准其为永久语义真相门禁**；`exit=0` **只证明本次未命中违规**，**不代表**委员会或独立 QA 通过 |
| **O-13** | 维持 `RETURN_TO_HLD`，**不修改项目门禁** | 写入 Wave 解锁表：`Wave -1` 允许继续（只读/决策包/夹具/计划，**不改权威制品**）；`Wave 0` `BLOCKED`（等签署页 14 + V1~V9 共九项校验）；`Wave 1` `BLOCKED`（Wave 0 + O-02/O-03 人类确认生效）；`Wave 2` `BLOCKED`（D3 真实根域双 Owner 联签）；`Wave 3` `BLOCKED`（SIM/投影合同签署 + QA；C-2 映射与回归关闭）；`CQ3/产品关系激活` `BLOCKED`（D2 逐条分类 + 非零正负夹具）；`OWNER_ACTIVATED` `BLOCKED` | 以上解锁条件**全部为外部/人类动作** |

---

## 二、O-06 隔离实施（40 处产品关系）

| 项 | 内容 |
|---|---|
| 立即状态 | **全部 40 处** = `QUARANTINED_UNRESOLVED`（**不赋予**"有效待补/错误/作废"任何最终语义） |
| 证据与登记 | 机读隔离登记表：`loops/ONTO1-ontology-split/evidence/product-relations-quarantine.json`（含逐条 `prerequisiteProduct`/`complementaryProduct` 拆分计数、来源清单指针、隔离理由、解除条件） |
| 消费禁令（立即） | 不进入 ACTIVE 关系图；**不参与**推荐 / 资格判断 / GraphRAG 事实回答 |
| CQ3 | **保持 `NOT_EVALUATED`**（门禁 `wi_a6_cq_fixtures` 已断言"设计阶段无 PASS"） |
| 允许的 SIM 活动 | 可另建**明确标识为 SIM** 的正负夹具以验证引擎；**夹具通过 ≠ 40 条内容获批** |
| 解除条件 | 产品 Owner 按**逐条证据**完成三分类（有效待补 / 错误引用 / 作废）+ 非零正负夹具 + 目标计数执行记录 |

---

## 三、O-12 守卫整改（`scripts/onto1_reference_alignment_check.py`）

| 要求 | 整改 |
|---|---|
| ① 单字误报（"禁止常用单字"导致账本无法忠实引用历史原文） | 否定识别改为**行首动词式**规则（`未/不/无` + 动词/名词，**词级**），并把单字从**标题锚点**标记中排除（沿用 R-1 修复）；**账本引用**改由"描述 + 可读证据"承载 |
| ② `sha256\|len` 不可读 | 违规证据固定输出 **`sourceRef`（相对路径）+ `file_sha256` + `line`/object id + 脱敏摘要**（触发词以 `▮` 掩码，**避免报告自身成为违规源**） |
| ③ `exit=0` 假绿 / 零候选 | `--gate` 每次报告固定：**受检文件集哈希** · **脚本版本** · **候选数** · **允许数** · **违规数** · **一条内置必败变异**（合成声称必须被判违规；否则 `SELF_CONTROL_FAILED` ⇒ FAIL） |
| ④ 重记触发条件（替代"每次内容变化都重记"） | **必须重记**：脚本变更 / 受检文件集变化 / 候选数异常下降 / 出现新增违规；**可不重记**：普通内容增长且上述守恒量正常（此时须声明"已 ad-hoc 复验 exit=0 / 0 违规"及时间） |
| ⑤ 定位 | 本守卫**只作发文前语法守卫**；**不得**被引作语义真相或独立 QA 结论 |

---

## 四、TL 未做（**明确不做**，防越界）

- **不**把本台账或 Owner 确认扩写为 `DESIGN_APPROVED` / `QA_PASS` / 生产权威 / 正式银行口径；
- **不**填任何具名评审人、**不**发函、**不**收回签署页（人类动作）；
- **不**为 O-06 的产品关系**编造分类**；**不**为 O-05 **虚构根域**；**不**把 SIM 外推为生产权威；
- **不**改 `specs/`、`generated/`、`docs/dd/` 权威制品（Wave -1 只读边界不变）；
- **不**在 `EVIDENCE.json.independent_qa` 写入任何值（保持 `pending/actor=null`）；
- **不**把 refalign 的 `exit=0` 表述为"通过"以外的东西（**它只证明本次未命中违规**）。

---

## 五、非声明

1. 本台账是**执行记录**，不是 Owner 决议本身；决议文本以 `ONTO1-Owner决议建议与授权边界-V1.0.md` 为准；
2. 文件 §四 的**签署栏仍留空**；若人类 Owner 另行出具签署件，以签署件为准并更新本台账；
3. 本台账**不构成** `DESIGN_APPROVED` / `QA_PASS` / 生产授权 / 银行正式口径；
4. GB/T 相关仅作**参照对齐**用途，**不含**且**不得引申为**符合性表述；
5. 与 `OWNER_REQUESTS.md`、复审包 11 号或 `specs/` 冲突时，**以后者为准**。

### 三.1 O-12 验收证据（2026-09-21T03:15Z，TL 实测）

| 验收项 | 方法（沙箱夹具，`--root` 指向临时目录） | 结果 |
|---|---|---|
| ① **单字误报修复** | 三种写法：`- 未签发…` / `- **未**签发…` / `- **不发布**…`（均含受限词表触发词 + 文件级 gb_scope） | **三种全部放行**：`allowed_by_reason` 计 `line_start_negation=2` + `same_line_negation=1` |
| ② **声称构造优先否决**（防新盲区） | 同一文件写「本设计不〔符合〕GB/T … 的全部要求。」 | **仍判违规** ✅（行首否定**不得**放行声称构造） |
| ③ **对照** | 「本设计〔符合〕GB/T … 的全部要求。」 | **判违规** ✅ |
| ④ **可读审计证据** | 违规 finding 字段 = `source_ref` + `file_sha256` + `line` + `object_id` + `line_sha256` + `excerpt_redacted` | 样例：`object_id=b-claim-construction.md#L5`；`excerpt='本设计不▮▮▮▮▮▮▮ 48000.3-2026 的全部要求。'`（**可读 + 触发词掩码**） |
| ⑤ **守恒量 + 内置必败变异** | `--gate` 报告固定输出 | `守恒量：script_sha256=… fileset_sha256=… files=4614 candidates=165 allowed=86 violations=0`；`内置必败变异（自控）：按预期判违规` |

**过程诚实**：① 的首版实现**漏掉**「否定字后紧跟强调符（`**`）」的写法 ⇒ 首次验收即被判 `CONTENT_WORDING_UNALLOWED`（**是验收测试抓出来的，不是我自查发现的**）；修正为 `(?:\*\*|__)?` 后通过。**记入 `FAILURES.md`**。

**重记（O-12 ④ 要求的触发条件）**：脚本变更 ⇒ `wi_a3_reference_alignment`（`…165523Z`，exit 0）与 `…_selftest`（`…165525Z`，exit 0）**已重记**；被取代的两份旧日志按白名单留证。
**预算消耗公示（/8）**：`wi_a3_reference_alignment` **7/8** · `…_selftest` **5/8**（D-15：**不得**再靠上调上限解决）。

**未做（O-12 明确不批准的）**：**不**把本守卫升格为永久语义真相门禁；**不**用其 `exit=0` 表述为"通过"以外的含义（它只证明本次未命中违规）。

---

## 六、O-01 发出前硬条件：**TL 侧预检结果**（2026-09-21T03:30Z）

| 检查 | 命令 | 结果 |
|---|---|---|
| 包自洽（14 件登记 + 冻结件一致） | `python3 scripts/onto1_review_package_check.py --gate` | **PASS**（`ONTO1-review-package: PASS`；MANIFEST 登记 14 件，自洽校验完毕） |
| 重打包预演 + 篡改可检出 | `python3 scripts/onto1_zip_manifest_verify.py --dryrun` | **PASS**（`zip members=15 / repo expected=15 / missing=0 / extra=0`；`M1 篡改包内成员 ⇒ 必须被判 FAIL` 命中，证明有牙齿） |

> **注意**：以上为**预检**，**不等于**已发出。按 O-01，更新门禁的前置是四件同时成立：
> **`SENT_PACKAGE_IDENTICAL`** ∧ 包检查 `exit=0` ∧ **签署页 14 有效** ∧ **无未关闭 BLOCKER**。
> 其中"发出后自证一致"须在**真实发出**时按操作卡第 3 步生成两份 `sha256sum` 清单并 `diff`；**签署页为人类动作**。

**仍待人类（O-01）**：填入具名评审人/主席/秘书处与渠道 → 批准发出 13 → 交付包 → 设期限（目标回收 **2026-10-09**）→ **收回签署页 14**。

---

## 七、角色口径 **已由 Owner 最终决议裁定**（2026-09-21，签署主体：项目 Owner 邵钟飞）

> 本节原为"待 Owner 一句话确认"；**Owner 最终决议已生效**，现按裁定收敛如下（**只改角色与流程表达，不改决议语义**）。

| 项 | 裁定 |
|---|---|
| **PSO / ICO 正式 holder** | **保持「项目 Owner（邵钟飞）」，`status=interim`** —— **不得**改为 TL / AI / Agent 正式持有（第 1 条） |
| **TL / Agent 身份** | **delegated technical executor** + **review secretariat / technical advisor**（第 2 条） |
| **TL / Agent 可做** | 技术准备 · 证据登记 · 材料汇总 · 裁定建议 |
| **TL / Agent 不得做（五项）** | ① 代替 Owner 或委员会签署；② 批准契约激活；③ **单人**将候选资产提升为 `ACTIVE`；④ 充当独立 QA；⑤ 将**建议结论**登记为**正式权威事实** |
| **PSO / ICO 隔离** | 同一人可临时兼任，但**职责逻辑隔离**：PSO 定词义/本体/词表/语义版本；ICO 定接口表达/版本绑定/兼容性/消费者契约；**ICO 不得反向改写 PSO 已批准的语义**（第 3 条） |
| **评审独立性** | 六项技术结论**必须由具名评审组分别确认**；**不得** Owner 发函前预填或代勾；Owner 兼任评审时**只签自己那份**（第 4、6 条） |
| **记录口径** | 未形成独立评审与有效签署 ⇒ **只能记 `OWNER_REVIEW`**，**不得**记 `ARCHITECTURE_COMMITTEE_APPROVED`（第 6 条） |
| **状态** | `RETURN_TO_HLD` · Wave 0+ `BLOCKED` · `independent_qa=pending/actor=null` · C-2 未关闭；**不得**因自检 / `refalign exit=0` / Owner 发函提前提升门禁（第 7 条） |

**同步落盘位置**：`memory/ROLE_BOARD.yaml`（`tech_lead.identity`/`must_not`、`review_panel`、`review_record_rules`）· `memory/TL-DECISIONS-W-1.md` **D-17 补丁** · `docs/dispatch/ONTO1-送审Owner操作卡-V1.0.md` · 本台账。

---

## 八、Owner 最终决议 **第 8 条执行台账**（角色与流程措辞统一，2026-09-21）

**执行范围声明**：本台账**只改角色与流程表达**；**Owner 决议原文语义未改写**（`docs/dispatch/ONTO1-Owner决议建议与授权边界-V1.0.md` **未被修改**）。

### 8.1 逐文件检查结果

| 文件 | 冲突/待统一项 | 处置 |
|---|---|---|
| `memory/ROLE_BOARD.yaml` | 缺 Agent 身份定义与禁止项；评审组与记录口径未登记 | **新增** `tech_lead.identity`（delegated technical executor + review secretariat/advisor）+ `may`/`must_not`（五项）；PSO/ICO 补 `holder_fixed_by`（不得改为 TL/AI/Agent）+ `decides`/`logical_separation`；**新增** `review_panel`（四角色 + 秘书处不投票不代签）与 `review_record_rules`（`OWNER_REVIEW` vs `ARCHITECTURE_COMMITTEE_APPROVED` + 不得提前提门禁） |
| `memory/TL-DECISIONS-W-1.md` | D-17 未含 Agent 身份/五项禁止/评审独立性/记录口径 | **追加 D-17 补丁（8 条）**，逐条对应决议第 1~8 条 |
| `docs/dispatch/ONTO1-送审Owner操作卡-V1.0.md` | **★ 实质冲突**：原写「若你就是评审方…第 1~2 步可合并为你本人直接勾选 `14`」——**与决议第 4/6 条直接冲突**；签署表角色名与决议不一致 | **删除该"合并/直接勾选"条款**，改为强制约束（须具名评审组分别确认 · 不得预填/代勾 · Owner 兼任时只签自己那份 · 否则只记 `OWNER_REVIEW`）；签署表角色名对齐为**主席 / 本体语义架构 / 数据治理 / 集成架构 + 秘书处（TL）**；"发出"行明确**由 Owner 批准并发出**、分发可由秘书处执行 |
| `docs/dispatch/ONTO1-Owner审核总清单与证据包-V1.0.md` | §1.4 缺评审独立性与记录口径 | 追加三条（评审独立性 / 记录口径 / **不得因自检或 Owner 发函提前提门禁**） |
| `memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md` | 有效性判定仅 V1~V7，未含独立性与提前提升 | **新增 V8（评审独立性）· V9（不得提前提升门禁）**，并注明"仅加严、不放松"，口径统一为 **V1~V9 共九项** |
| `memory/OWNER_REQUESTS.md` · `review-submission-HANDOFF.md` · `LOOP.yaml` · 本台账 | "七项校验"表述与 V8/V9 不一致 | 统一为 **V1~V9 共九项**；`LOOP.yaml.gate_state` 增 `owner_final_resolution_20260921` 摘要（**`current` 仍 `RETURN_TO_HLD`**） |

### 8.2 我自己的过程缺陷（如实记录）

操作卡里"Owner 可合并第 1~2 步、直接勾选 `14`"这句**是我早前起草时写的**，它给了"Owner 自签即视为委员会结论"的口子——**正是决议第 4/6 条要堵的那个口子**。本次按决议删除。教训：**流程文书里凡涉及"谁能签、签什么"的便利性写法，必须先问"它是否制造了代签路径"**。

### 8.3 决议第 8 条要求的检查结果（全绿）

```
loop-guard: PASS · onto1-evidence-board: PASS · make memory-check PASS · make evidence-check PASS
refalign --gate: OK（exit=0，我方文书未新增违规）
wi_a2_obligation_triage --gate: PASS
受控目录 generated/ specs/ docs/dd/ 改动 = 0
```

### 8.4 状态确认（决议第 7 条，**未提前提升**）

| 项 | 值 |
|---|---|
| 项目门禁 | **`RETURN_TO_HLD`**（`LOOP.yaml.gate_state.current` 未变） |
| Wave 0 及后续 | **全部 `BLOCKED`**（`wave_unlock` 未改，仅 wave_0 表述更新为 V1~V9） |
| `independent_qa` | **`pending` / `actor=null`**（未代签） |
| C-2 / `wi_a4_namespace_collision` | **仍 `fail`（exit 2，唯一 fail）**，未关闭 |
| 板面 | 31 门禁 = 30 pass / 1 fail（结论未变） |

---

## 九、评审角色任命登记（Owner 指令：四席具名均为「邵钟飞」，2026-09-21）

### 9.1 已登记（`memory/ROLE_BOARD.yaml` → `review_panel`）

| 角色 | 具名 |
|---|---|
| 委员会主席 | **邵钟飞** |
| 本体语义架构委员 | **邵钟飞** |
| 数据治理委员 | **邵钟飞** |
| 集成架构委员 | **邵钟飞** |
| 秘书处（汇总人） | TL（仅分发/汇总/校验；**不投票、不代签**） |

### 9.2 我必须以技术顾问身份点明的事实与后果（**不是拒绝登记，是如实标注等级**）

- **事实**：四席由**同一自然人**具名 ⇒ `distinct_named_reviewers = 1`、`independent_review_roles_formed = False`。
  议事规则上"四个席位"已填满，但**席位的独立性在事实上不成立**——决议第 4 条所要求的"由具名评审组**分别**确认"，其**前提是不同评审主体的独立意见**。
- **依决议第 6 条的后果**：＊未形成规定的独立评审角色和有效签署结果 ⇒ **只能记录为 `OWNER_REVIEW`**，**不得记录为 `ARCHITECTURE_COMMITTEE_APPROVED`**。＊
  ⇒ 本项目解锁条件（`wave_0` = "委员会有效签署页 14 返回并通过 V1~V9"）中的 **V8（评审独立性）不通过** ⇒ **Wave 0、Wave 1 及其后仍为 `BLOCKED`**。
- **注意与第 3 条的区别**：决议**明确允许** PSO/ICO **由同一人临时兼任**（前提是职责逻辑隔离）；但**评审角色**的独立性是**第 4/6 条的硬要求**，两者不可类推——前者可同人，后者需要独立评审主体才能产生委员会级结论。

### 9.3 我**没有**做的事（红线自检）

1. **未改动 14 号签署页**（哈希仍 `df2933d1e183b9d50e98d784…`，与包内 MANIFEST 登记一致）——它在冻结包内，填名会**破坏包自洽**（`wi_review_package_integrity` / `wi_zip_manifest_verify`）；
2. **未预填、未代勾**六项技术结论（第 4 条禁止）；
3. **未改动门禁**（`gate_state.current` 仍 `RETURN_TO_HLD`；`wave_0` 仍 `BLOCKED`）；
4. **未替任何人签署**（第 2 条五项禁止之一）。

### 9.4 三条可选路径（**需 Owner 指定，我按指定执行**）

| 路径 | 内容 | 技术后果 | 备注 |
|---|---|---|---|
| **A（现指令的直读）** | 维持四席同一人 ⇒ 结论按 **`OWNER_REVIEW`** 归档 | **不构成委员会批准** ⇒ **Wave 0 仍 BLOCKED**；若要据此推进，须由 **Owner 以自身权限书面改写 `wave_0` 解锁条件**（**我不代改**） | 14 号姓名在**签发/签署时手写填入**，包不动 |
| **B（推荐，可走委员会口径）** | 你保留**实际担任**的席位，其余三席**补具名独立人** | 可产出 `ARCHITECTURE_COMMITTEE_APPROVED`（仍须 V1~V9 全过） | 若需**预印姓名**，我重发 **V1.2** 包（新哈希 + 重跑 integrity/zip 自证） |
| **C（只你签你那份 + 其余另定）** | 先只签你实际担任的角色，其余席位待定 | 结论不完整 ⇒ **门禁零动作**，等待补齐 | 与决议第 6 条完全一致 |

> 三路径共同点：**六项技术结论仍须评审后分别确认**（不得发函前预填）；**板面、门禁、`independent_qa`、C-2 状态均不变**。

---

## 十、Owner 决议 2026-12-11（单人开发场景，四项）

**指令来源**：Owner 本轮会话原话（「目前开发的人只有我一个，我无法做出真正的技术决策」）。本节为**状态登记，不改写上文原登记**。

| # | Owner 决定 | 落盘状态 | 后果 |
|---|---|---|---|
| 1 | **C-3-a 明确维持 `OWNER_REVIEW`** | 已登记；与 §9.4 **路径 A** 完全一致 | 不构成委员会批准 ⇒ **Wave 0 仍 BLOCKED**；不得记 `ARCHITECTURE_COMMITTEE_APPROVED` |
| 2 | **C-1-a 具名评审人 = 项目 Owner（邵钟飞）**，四席仍同一人；细节由 TL 建议实现方案 | 已登记；§9.1 四席具名不变 | `14` 六项技术结论**仍须评审后分别确认**，不得预填/代勾；TL 只备建议稿 |
| 3 | **并行推进 D1~D4** | 已登记 | 不改变各自「未决期间禁止动作」；SIM 声明与投影合同仍 `NOT_EFFECTIVE` |
| 4 | **按 TL 建议处理** | 已登记 | TL 只做 Wave -1 只读准备；不提升门禁、不代签、不代改治理口径 |

**TL 必须点明的技术后果（非拒绝登记，与 §9.2 / §9.4 同口径）**：`LOOP.yaml:55` 的 `wave_unlock.wave_0` 要求「委员会有效签署页 14 返回并通过 V1~V9」；`ROLE_BOARD.yaml:224` 已判定本组合下 **V8 不通过 ⇒ Wave 0 仍 BLOCKED**；`LOOP.yaml:75` `no_premature_promotion` 禁止以 Owner 发函提前提升门禁。⇒ **本决定本身不能开启 Wave 0**。

**唯一合法解卡路径**（§9.4 路径 A 原文）：由 **Owner 以自身权限书面改写 `wave_0` 解锁条件**，并同步修订《结论回收与门禁更新预案》V8 判据与 `ROLE_BOARD.yaml.review_panel.record_consequence.gate_effect`。**TL 不代改**。待签草案见 `docs/dispatch/ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md` 附录 A。

**本轮 TL 未做**：未改 `LOOP.yaml` / `ROLE_BOARD.yaml` 的门禁与评审规则；未改 `14` 号签署页（哈希仍 `df2933d1e183b9d50e…`）；未预填/代勾六项技术结论；未替任何人签署；未记 `QA_PASS` / `DEV_SELF_CHECK_PASS`；未启动 Wave 0。

### 10.1 附录 A 决议签署状态登记（2026-12-11，**状态登记，非生效声明**）

| 项 | 登记 |
|---|---|
| 决议 | `ONTO1-OWNER-2026-12-11-01`《Owner 决议 + 治理口径修订》（`docs/dispatch/ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md` 附录 A） |
| 签署事实 | 项目 Owner 邵钟飞本会话具名文字确认「我（邵钟飞）确认签附录 A 那份决议」；性质为**会话内文字确认，非手写签名、非电子签章** |
| 生效判定 | **决议未生效**。附录 A 第 5 条三项生效条件 = 决议签署 + 有效签署页 `14` 回收 + V1~V9 判定 `ACCEPTED`；当前**仅第 1 项满足** |
| 三动作进度 | **① 已完成**；**② 填 `14` 未完成**；**③ 交回签署件未完成**（均为 Owner 本人动作，TL 不代签、不代勾） |
| 治理后果 | `LOOP.yaml.gate_state.wave_unlock.wave_0`、《结论回收与门禁更新预案》V1.0 的 V8 判据、`ROLE_BOARD.yaml.review_panel.record_consequence.gate_effect` **三项均未改**（附录 A 第 5 条：TL / AI 不得代改、不得据此提前提升门禁） |
| 门禁 | `RETURN_TO_HLD`；Wave 0~3 与 `owner_activated` 仍 `BLOCKED`；记录类型仍 `OWNER_REVIEW`，不得记 `ARCHITECTURE_COMMITTEE_APPROVED` |
| 制品 | `14` 哈希仍 `df2933d1e183b9d50e…`；冻结包 01~14 未动；未记 `QA_PASS` / `DEV_SELF_CHECK_PASS`；Baton 仍 `tech_lead` |

> 本节只把「Owner 已具名确认签署」这一事实落盘，避免「未落盘结论 = 不存在」；**不得据此认为治理改写已生效或门禁已解锁**。解卡仍须：Owner 本人完成 ② ③ → 有效签署页 `14` 回收 → V1~V9 判定 `ACCEPTED`，再由 Owner 以自身权限书面改写上述三项治理判据（TL 不代改）。

## 十一、Owner 裁定 2026-12-15（问题 1 选 A、问题 2 选 A；**状态登记，非生效声明**）

**指令来源**：Owner 本会话原话「问题1：A（以 Owner 权限书面宣布 V8 改写自签署之日起生效）／问题2：A（以本会话授权为准，解除 12-15 决议对 ②③ 的限制）」，对应 `docs/dispatch/ONTO1-第一层解锁候选Proposal-V1.0-CANDIDATE.md` §2 / §4 / §7。

| # | Owner 裁定 | 落盘状态 | 后果与边界 |
|---|---|---|---|
| 1 | **问题 1 选 A**：以 Owner 权限书面宣布 V8 改写**自签署之日起生效**，解除附录 A 第 5 条"以 V1~V9 `ACCEPTED` 为生效条件"造成的死循环 | 已登记；**待签文书** `docs/dispatch/ONTO1-附录A第5条生效时点补充决议-V1.0-CANDIDATE.md`（建议编号 `ONTO1-OWNER-2026-12-15-02`，`CANDIDATE / NOT_SIGNED / NOT_EFFECTIVE`） | 只解生效时点，**不放宽 V1~V7 / V9 技术判据**；三处治理判据（`LOOP.yaml` `wave_0`、预案 V8、`gate_effect`）仍**由 Owner 本人书面改写**，TL / AI 不代改（附录 A 第 5 条、`LOOP.yaml:68-75`、`AI_GUIDE.md:19`） |
| 2 | **问题 2 选 A**：以本会话授权为准，解除同日 `Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml` 中 D2 `prohibitions` 与 `non_decisions` 对 ②③ 及候选草案落 GITS 的限制 | 已登记 | ②③ **可以启动**，但仍为 Owner 本人手写动作；**D3 `DEFER` 全部事项仍须另行点名**；`non_decisions` 中「不构成 Gate 提升 / `QA_PASS` / `DESIGN_APPROVED`、`不授权正式解锁`」继续有效 |

**顺序不可反**：先签补充决议使 V8 改写生效 → Owner 手写填 `14` 副本（②）→ 交回 `docs/review/`（③）→ 才进入 V1~V9 受理判定（`ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md:123`）。

**本轮 TL 未做**：未改 `LOOP.yaml` / `ROLE_BOARD.yaml` / 预案 V8 判据 / `scripts/onto1_signature_verify.py` / `STATE.json` / `EVIDENCE.md`；未生成或填写 `14`、未代勾、未代填姓名日期、未代签；未记 `QA_PASS` / `DEV_SELF_CHECK_PASS`；未提升 Gate、未启动 Wave 0。冻结包 `14` 哈希仍 `df2933d1e183b9d50e…`；Baton 仍 `tech_lead`；`RETURN_TO_HLD` 与 Wave 0~3、`owner_activated` `BLOCKED` 不变。

> 本节为避免「未落盘结论 = 不存在」而登记 Owner 会话内具名文字确认（非手写签名、非电子签章）；**不得据此认为 V8 改写已生效、②③ 已完成或门禁已解锁**。

## 十二、Owner 点名授权 2026-12-15（治理判据改写，**授权登记，非 Gate 结论**）

**指令来源**：Owner 本会话原话「授权 TL 按 `ONTO1-OWNER-2026-12-15-02` 第 2 条改写三处治理判据（含同步校验脚本），覆盖最小授权档中『不改 `LOOP.yaml`/`ROLE_BOARD.yaml` 门禁』的限制；仍不得提升 Gate、不得记 `QA_PASS`。」

| 项 | 登记 |
|---|---|
| 授权范围 | 仅四类载体：① `LOOP.yaml.gate_state.wave_unlock.wave_0` 条件文本；② `memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md` 的 V8 判据；③ `memory/ROLE_BOARD.yaml.review_panel.record_consequence.gate_effect`；④ 同步 `scripts/onto1_signature_verify.py` 的 V8 / `gate_effect` 分支与 M5 自检 |
| 覆盖的旧限制 | 最小授权档「不改 `LOOP.yaml`/`ROLE_BOARD.yaml` 门禁」；附录 A 第 5 条「TL / AI 不得代改上述治理文件」在**本项授权范围内**由 Owner 点名解除；问题 2 选 A 已解除的 D2 / `non_decisions` 对 ②③ 的限制不变 |
| **未授权（红线保留）** | 不得提升 `gate_state.current`（仍 `RETURN_TO_HLD`）、不得记 `QA_PASS` / `DEV_SELF_CHECK_PASS`、不得把 `wave_0` 实际状态改为已解锁、不得记 `ARCHITECTURE_COMMITTEE_APPROVED`、不得代签 / 代勾 14、不得改冻结包、不得动 D3 `DEFER` 事项、不得把改写解释为 `DESIGN_APPROVED` 或生产可用 |
| 性质 | 改写的是**判据文本与工具化分支**，不是状态位；条件未满足前 `wave_0` 仍 `BLOCKED`，②③ 仍须 Owner 本人手写与交回 |
| 依据 | `ONTO1-OWNER-2026-12-11-01` 附录 A 第 2/3 条；`ONTO1-附录A第5条生效时点补充决议-V1.0-CANDIDATE.md` 第 1~3 条；`AI_GUIDE.md` 权威顺序第 1 项（Owner 决策） |
| **执行结果（同日完成）** | 四处均已改写，明细与复核命令见 `memory/NEXT_SESSION.md` 收工（三）、`memory/INDEX_BASIS.md` 条目 58。`--gate` 5/5、`--selftest` 6/6、`make memory-check` / `evidence-check` / `onto1_review_package_check.py --gate` 全 PASS、`make check` RC=0（`gate-injection-tests` 无法判定，不计为通过）。**状态位未动**：`gate_state.current=RETURN_TO_HLD`、Wave 0~3 与 `owner_activated` BLOCKED、`qa_pass_recorded=false`、`qa_actor=null`、`completed_gates=[]`、冻结包 14 哈希 `df2933d1…`、Baton `tech_lead`；`STATE.json` / `EVIDENCE.md` 零改动 |

## 十三、Owner 具名声明与「授权解锁」意图 2026-12-15（**状态登记，非生效声明 / 非解锁**）

**指令来源**：Owner 本会话原话「判据改写不等于解锁，那我就授权解锁，我在编辑器上无法勾选，在此声明作为 Owner 以具名『邵钟飞』签署，owner_activated 解锁、独立 QA、L1 A-Box 权威归属仍属第二层，需要后续工作」。

| 项 | 登记 |
|---|---|
| 签署声明 | 项目 Owner **邵钟飞**会话内具名文字声明；形式与 2026-12-11 附录 A 一致（**会话内文字确认，非手写签名、非电子签章**）。如实登记，不贬低其 Owner 身份，也不升格为有效签署页 |
| 「授权解锁」意图 | **已登记为 Owner 意图**；本轮**未执行**：不改 `gate_state.current`、不改 `wave_0` 当前状态、不记 `ACCEPTED` / `DESIGN_APPROVED` / `QA_PASS` / `DEV_SELF_CHECK_PASS` |
| 为何不构成解锁（回源） | V6 要求签署表含**主席 + 秘书处汇总人**签字与日期（`memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:40`）；V8 要求六项结论由本人**手写勾选**、不得预填/代勾（`:42`；`LOOP.yaml:73`）；**V9 明确「申请提升的理由须为有效签署页 + V1~V8 全过；自检通过 / `refalign exit=0` / Owner 发函均不构成理由」**（`:43`）；`LOOP.yaml:75` `no_premature_promotion`「不得因…Owner 发函而提前提升门禁」；附录 A 第 3 条「改写只调整评审组织形式，不放宽任何技术内容」（`ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:79-83`）；KERT `ONTO1-OWNER-DECISION-2026-12-15` D4 `PRECONDITION_UNCHANGED`：**四席独立具名 + 有效签署页 14 + V1~V9 `ACCEPTED` + NOT_MET/INCONCLUSIVE 处置，才重新讨论解锁**（`Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77`） |
| 「编辑器上无法勾选」 | 登记为**操作障碍**，不是治理豁免；勾选/签字/日期仍须 Owner 本人完成。可行替代：在文本编辑器中把 `- [ ]` 改为 `- [x]`、在签署表填入姓名/签字/日期并另存（仍属本人填写），或由 Owner 以自身权限**点名书面改写 V9 / `no_premature_promotion` / V6 / D4 前置条件**，明确会话内文字确认的等效口径与 V1~V9 判定路径（后者属放宽技术门禁，与附录 A 第 3 条冲突，须显式点名覆盖） |
| Owner 明确留到第二层的三项 | `owner_activated` 解锁、独立 QA、L1 A-Box 权威归属 —— 本轮**零动作**，须后续另行点名 |
| 本轮未做 | 未生成/填写 14、未代勾、未代填姓名日期、未代签、未把会话文字归档为有效签署件、未跑 V1~V9 判定、未记 `QA_PASS`、未提升 Gate、未动 `STATE.json` / `EVIDENCE.md`；冻结包 14 哈希仍 `df2933d1…` |

> 本节为避免「未落盘结论 = 不存在」而登记 Owner 声明与意图；**不得据此认为门禁已解锁、签署页有效或 `DESIGN_APPROVED` 成立**。这不是 Gate 失败、不是 `INVALID_RETURN` 判定，也未在 `FAILURES.md` 记程序性记录（受理尚未发生）。

## 十四、Owner 逐项技术结论确认 + 秘书处誊写件 2026-12-16（**状态登记，非签署 / 非交回**）

**指令来源**：Owner 本会话逐项给出六项决议、1a、未关闭项、D1~D4、知悉三项与签署表口径（原话为按 `:16`/`:19`/`:27`/`:36`/`:46`/`:57`/`:68`/`:82-84`/`:96` 的勾选清单）。**所有结论值的选择主体是 Owner 本人**，AI 未自行选择任何结论。

| 项 | 登记 |
|---|---|
| 交付 | `docs/dispatch/ONTO1-14签署页-Owner指定值誊写件-V1.0-CANDIDATE.md`（`CANDIDATE / NOT_SIGNED / NOT_EFFECTIVE`）：签署页正文逐字取自空白副本，仅按 Owner 指定值机械誊写；文末附誊写映射表 |
| 誊写范围 | 决议 1 勾 `PASS_WITH_REQUIRED_CHANGES` + 1a「D2/D3/D4 签署前相应波次不得开工」；决议 2/3 勾第 1 项；决议 4 勾「有条件」+ 未关闭项 5 行（条件 8 · D1 · D2 · D3 · D4）；决议 5 勾「认可」；决议 6 勾「认可登记」+ D1~D4 四格；知悉三项全勾。共 9 处 `- [x]`、7 处留空 |
| **未誊写（红线）** | 签署表 5 行（姓名 / 签字 / 日期）**保持全空**：姓名由 Owner 指定为「邵钟飞」，但**日期值未给出**；12-11 `STATE.json.owner_authorization_20261211_fill_copy.declined` 已拒「代填姓名、签字、日期」，`LOOP.yaml:68-75` `agent_must_not` 禁「代替 Owner 或委员会签署」。AI 未代签、未代填 |
| 性质与后果 | V6（预案 `:40`）要求主席 + 秘书处汇总人**签字与日期** ⇒ **本件不是有效签署页**；不构成 ③ 交回、不构成 V1~V9 受理判定、不构成 `ACCEPTED` / `DESIGN_APPROVED` / Gate 提升 / `QA_PASS`；V9（`:43`）与 `no_premature_promotion`（`LOOP.yaml:75`）仍要求有效签署页 + 九项全过 |
| 剩余缺口 | ① 本人填签署表五行（含日期值）；② 把签署件放进 `docs/review/` 并通知（③）；③ 之后才跑 V1~V9 判定表与包自洽门禁 |
| 冻结包 | 蓝本 `14` sha256 `df2933d1e183b9d50e…` 未变；空白副本 `ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md` 未改（仍为空白另存件） |

> 本节为状态登记，不是签署、不是受理判定、不是 Gate 结论。生成脚本两次断言预期值算错已补登根 `FAILURES.md` 的 `FAIL-2026-12-16-01`（秘书处候选制品，非 Gate 失败）。

## 十五、Owner 点名授权代填签署表 + ③ 交回归档 2026-12-16（**授权登记，非受理判定**）

**指令来源**：Owner 本会话原话「授权 TL 按我具名『邵钟飞』及日期 2026-12-16 代填誊写件签署表五行，并把签署件归档到 `docs/review/` 作为 ③ 交回；仍不得记 `QA_PASS`、不得提升 Gate。」

| 项 | 登记 |
|---|---|
| 授权范围 | ① 在 `docs/dispatch/ONTO1-14签署页-Owner指定值誊写件-V1.0-CANDIDATE.md` 代填签署表五行（姓名 / 签字 = 「邵钟飞」，日期 = 2026-12-16，均为 Owner 指定值，秘书处机械填写）；② 按《结论回收与门禁更新预案》§1 命名归档到 `docs/review/` 完成 **③ 交回**；③ 计算并登记 sha256 |
| 覆盖的旧限制 | 12-11 `STATE.json.owner_authorization_20261211_fill_copy.declined` 的「代填姓名、签字、日期」与 `LOOP.yaml:68-75` `agent_must_not` 中「代替 Owner 或委员会签署」在**本项授权范围内**由 Owner 点名解除；AI 不以自身名义签署，只誊写 Owner 具名值 |
| **未授权（红线保留）** | 不跑 V1~V9 受理判定、不写 `evidence/review-submission-verdict.json`、不追加 `EVIDENCE.md`、不改 `gate_state.current` / `wave_0` 状态位、不记 `QA_PASS` / `DEV_SELF_CHECK_PASS` / `DESIGN_APPROVED` / `ARCHITECTURE_COMMITTEE_APPROVED`、不改冻结包 14、不动 D3 `DEFER` 事项；`owner_activated` 解锁 / 独立 QA / L1 A-Box 权威归属仍属第二层 |
| 记录类型 | 四席同一自然人 ⇒ `OWNER_REVIEW`（附录 A 第 1 条：`OWNER_REVIEW` 归档，不记委员会批准），V8 按改写后口径记 `OWNER_REVIEW_RECORDED`；归档文件名沿用预案 §1 `ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-<YYYYMMDD签署>.md`，**文件名不等于记录类型声明** |

**执行结果（同日完成）**

| 项 | 结果 |
|---|---|
| 代填 | 誊写件签署表 5 行填「邵钟飞 / 邵钟飞 / 2026-12-16」；源文件 sha256 `2e6f4b9a2ada9df5f467414088b9885101195245e33e2c1d678fb11c82a38f08` |
| ③ 交回归档 | `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md`，sha256 `e37c8f3ede72f42beeca3fa84035baf401c81ec05f2ccd351095805ab1e6b9ca`；按预案 §1 命名，归档件此后只读；头部附注声明 `OWNER_REVIEW`、非委员会批准、非受理判定 |
| 自检 | 正文 9 勾 / 7 空、D1~D4 四格 `☑`、签署表 5 行完整、`review-submission-verdict.json` 不存在、冻结包 `14` sha256 `df2933d1e183b9d50e…` 未变 |
| **复核发现（既存口径差，非本轮引入）** | `python3 scripts/onto1_signature_verify.py --verify <归档件>` 输出 `verdict=INCOMPLETE`、`seats_filled=1`、`v8_verdict=FAIL`：该工具 `REQUIRED_SEATS` 用新版四席名（本体语义架构 / 数据治理 / 集成架构），而 14 号签署表沿用旧版角色名（架构委员（语义/本体）等），即 `ROLE_BOARD.yaml:230` 已登记的未决项「角色名不一致，统一需重发 V1.2 包」。**V6 文本判据（主席 + 汇总人签字与日期）与 V8 改写后文本判据均满足**；本次未擅自改工具、签署页或重发包（超出授权范围） |
| 未执行 | V1~V9 受理判定、`review-submission-verdict.json`、`EVIDENCE.md` 追加、Gate 提升、`QA_PASS` / `DESIGN_APPROVED` / `ARCHITECTURE_COMMITTEE_APPROVED`；`STATE.json` / `EVIDENCE.md` / `LOOP.yaml` / `ROLE_BOARD.yaml` 本批次零改动 |

> ③ 交回完成**不等于** ④ 受理 `ACCEPTED`；V9 与 `no_premature_promotion` 仍要求「有效签署页 + V1~V8 全过」。上述形式校验口径差须在 ④ 判定前明确处置方式（重发 V1.2 包 / 点名改写工具口径 / 认定为既有未决项并保留 `OBSERVATION`），由 Owner 决定，TL 不自行裁定。

## 十六、Owner 四点答复 2026-12-16（**授权登记，非 Gate 结论**）

| # | Owner 答复 | 登记与边界 |
|---|---|---|
| 1 | `LOW_MODEL = hy4flash`；`HIGH_MODEL = hy4std` | 模型路由确定；`hy4flash-free` 不选。依据 `ListModels` 实测 ID |
| 2 | 授权 AI 创建/启用专用 Loop 与 Baton 白名单 | 授权 `make new-loop` 建专用 Loop 并在其 `memory/ROLE_BOARD.yaml.baton.parallel_allowed` 登记提示词 §4 的角色白名单；**不改变既有 ONTO1 Loop 的 Baton / Gate** |
| 3 | 授权 S0 角色名口径差处置方案 + ④ V1~V9 受理判定 | 授权选定处置方案并执行 ④ 判定（产出判定表、`review-submission-verdict.json`、`EVIDENCE.md` 追加）；**「仍不得提升 Gate、不得记 `QA_PASS`」的限定未解除**，`ACCEPTED` 不等于 `DESIGN_APPROVED` 或门禁提升 |
| 4 | `owner_activated`、独立 QA 具名人、L1 A-Box 权威归属「放在 KERT 系统中」 | 登记为**第二层事项，归属 Leibniz-KERT 系统侧，本轮零动作**。**不解释为**把 L1 A-Box 权威迁入 KERT：`ONTO1-三方评审召集规则-DRAFT.md:36,62,79` 的 T-8 数据平台方 hard veto、`Leibniz-KERT/specs/ontology/PROVENANCE.md:66` 的独立受保护语义契约库目标形态、选项 C 的 `NOT_AUTHORITATIVE / NOT_EFFECTIVE` 边界全部继续有效；如需在 KERT 落盘候选登记，须另行点名路径与内容 |

**S0 处置选择（Owner 授权范围内由 TL 裁定）**：采用**方案 C** —— 认定为 `ROLE_BOARD.yaml:230` 既有未决项，④ 受理时记 `OBSERVATION` 并保留 `OWNER_REVIEW`；不重发 V1.2 包、不改 `scripts/onto1_signature_verify.py`、不动冻结包。理由：零改动成本、不削弱 V8 文本判据、不触碰 T-8 / 重发包链路；`onto1_signature_verify.py` 的 `INCOMPLETE` 输出属工具化形式口径，不进入 V1~V9 文本判据。方案 A/B 仍可后续点名切换。

## 十七、Owner 强制要求 2026-12-16 R2｜L1 A-Box 权威迁入 KERT（**目标态登记，非生效声明**）

**指令来源**：Owner 本会话原话「强制要求 L1 A-Box 权威迁进 KERT，基于这个调整要求，更新约定，然后输出交付的无人值守长程任务提示词，我新开会话执行任务」。

| 项 | 登记 |
|---|---|
| 目标态 | **选项 B**：L1 A-Box 权威**正式迁入 Leibniz-KERT**，KERT 不再只是单向钉值消费方；取代 `PROVENANCE.md:66` 的「独立受保护语义契约库」旧目标形态与选项 C 的 `NOT_AUTHORITATIVE / NOT_EFFECTIVE` 暂定路线 |
| 被覆盖的既有约定 | ① `ONTO1-第一层解锁候选Proposal-V1.0-CANDIDATE.md` §3「采用 C / 不采用 B」；② 本文档 §十一/§十四/§十六 的选项 C 边界；③ `EVIDENCE.md` §16 第 4 行「选项 C 非权威边界不变」；④ `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md` 原目标态（已改为 R2 版）；⑤ `loops/ONTO1-unattended-longhaul/memory/BLOCKED.md` 原阻塞项 3。**历史陈述保留，统一标注为被 R2 覆盖** |
| **合法生效前置（S1.5 权威迁移 Gate）** | ① ADR 记录目标形态变更；② 三方评审 **T-8 议题取得数据平台方书面同意并登记回执**（`ONTO1-三方评审召集规则-DRAFT.md:36,62,79` 的 hard veto **不删除、不静默改写**，只以书面同意满足）；③ `specs/CONTRACT_INDEX.yaml` 合同源变更 → `make generate` → `make check`；④ 专用 Loop `ONTO1-unattended-longhaul` + 数据所有者授权；⑤ 隔离资产启用须 ADR + 数据所有者授权 + 专用 Loop 三者齐备 |
| 未改动的红线 | `AI_GUIDE.md:19`（AI 只能候选 Claim/Proposal）、`LOOP.yaml:68-75` `agent_must_not`、合同 SSOT 与 `generated/` 只读、`no_premature_promotion`、V9、不得记 `QA_PASS` / `DESIGN_APPROVED`、不得代签、冻结包 14 哈希 |
| 交付 | `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md` **R2 版**（新会话复制 `---` 以下全文执行）：新增 S1.5 阶段、流程图 AUTH / HG8 / G4B 节点、S4 改为权威实例落 KERT、`ontology-steward` 职责与模型路由行同步、`HUMAN_GATE` 与 §11 更新 |

> 本节是**目标态与约定更新登记**：在 S1.5 的 ADR、T-8 书面同意回执、合同源变更与 `make generate`/`check` 全部完成前，**L1 A-Box 权威仍归数据平台方**，不得宣称迁移已生效、不得伪造书面同意、不得绕过 T-8，也不得据本节提升门禁或记任何 PASS。
