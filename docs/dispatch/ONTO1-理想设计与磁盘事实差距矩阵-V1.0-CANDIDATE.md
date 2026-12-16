# ONTO1｜理想设计与磁盘事实差距矩阵 V1.0（CANDIDATE）

| 项 | 值 |
|---|---|
| 文档编号 / 版本 | `ONTO1-W-1-GAP-01` / V1.0-CANDIDATE |
| 日期 | 2026-12-11 |
| 编制角色 | `tech_lead`（Wave -1 只读分析；Baton 未交接） |
| 门禁状态 | `RETURN_TO_HLD`（`loops/ONTO1-ontology-split/LOOP.yaml:19`）；Wave 0~3 与 `owner_activated` 全部 `BLOCKED`（`:55-60`） |
| 索引新鲜度 | `INDEX_ABSENT`（`.ua/` 不存在）；**本矩阵未使用索引定位**，逐条回源 `文件:行` 或实测命令 |
| 本文性质 | **候选 Claim / Proposal**。不是实现、不是批准、不是验收；**不入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不写入 `specs/` 或 `generated/`** |
| 理想设计来源 | `docs/architecture/ONTOLOGY-SPLIT-DESIGN-V2.0-REVIEW.md`、`docs/dispatch/ONTO-SPLIT-本体四层落地执行计划-V2.0.md:58-109`、冻结复审包 `MANIFEST.md` |

> **一句话**：设计侧的候选材料已齐，**磁盘侧仍是单一 32 类本体**；四层拆分、SKOS、L4 注册表、双侧换消费与状态机推进**一项都未落地**。这是 `forbidden_now`（`LOOP.yaml:23-33`）的预期结果，不是遗漏。

---

## 1. 逐波次差距（Wave 0 ~ G6）

| 波次 | 理想交付物 | 磁盘事实（2026-12-11 实测） | 差距 | 解锁条件 |
|---|---|---|---|---|
| **Wave 0** 冻结与 Loop 骨架 | 基线 v2 锁进 EVIDENCE；Wave 0 检查表（锚点：MANIFEST 哈希 / attribution.csv / ADR 签署件；失败条件：IRI 差异 / 计数不符 / 扫描缺漏）；Loop 骨架 `G0~G6` | Loop 骨架已存在（`in_progress` / `wave=W-1`）；`STATE.json.baseline_commit=71169042227c…`；**基线 v2 登记与 Wave 0 检查表未建立**（本次已补候选输入：`docs/dispatch/ONTO1-Wave0输入锚点核对表-V1.0-CANDIDATE.md`） | 检查表与基线登记缺 | 有效签署页 `14` 过 V1~V9 |
| **Wave 1** 独立语义契约库（L4） | 独立受保护仓库：独立 Owner / 版本线 / 访问控制 / 发布流水线；`README`、`MODELING-RULES.md`、`REFERENCE-ALIGNMENT.md`、`namespaces.json`、`VERSION`、`CHANGELOG`、`PROVENANCE.json`；**ACTIVE 五条件**全满足 | 本仓内上述库骨架文件均不存在；`specs/CONTRACT_INDEX.yaml:4` 仍为 `ENGINEERING_CANDIDATE`；PSO / ICO 由项目 Owner `interim` 兼任（`memory/ROLE_BOARD.yaml:62-119`）；词表 Owner 亦为双责任单语义 Owner | 5/5 条件未满足；库未设立 | A-1/A-2 正式任命 + 三方评审规则；**Wave 0 通过** |
| **Wave 2** 四层拆分（合同先行） | `CONTRACT_INDEX` 新增 `CTR-SEM-003`（L1）/ `004`（L2）/ `005`（L4 Schema+SKOS），收窄 `002`；各配独立 generated 目标 → `make generate` → `make check`；32 类按 19 保留 / 10 迁移重构 / 3 转制品 / 0 退役；目标 **39 OWL + 1 SKOS + 5 Schema = 45**；IRI 迁移 + 碰撞检查；`onto_split_check.py` 覆盖率 100% + 变异复验；场景化 Shape | `specs/CONTRACT_INDEX.yaml:35,51` **只有 `CTR-SEM-001`（linkml_subset）与 `CTR-SEM-002`（turtle，指向单一 `gits-core.owl.ttl`）**；无 `003/004/005`；`specs/` 下仅 `gits-core.owl.ttl` 一个 OWL 文件（255 三元组 / **32 `owl:Class` / 0 `skos:Concept` / 0 `NamedIndividual`**）；无独立 L1/L2/L3 OWL、无 SKOS 词表；`scripts/onto_split_check.py` **不存在**；IRI 工作仅到草案级（`onto1_iri_mapping_draft.py`、`onto1_namespace_collision_check.py`） | 四层结构、SKOS、注册表、迁移脚本、合同拆条**全部为零** | D3 双 Owner 联签（硬前置）+ WI-A2 处置表 + Wave 1 + 合同审批 |
| **Wave 3** 双侧换消费 + 原子窗口 | GITS：`gits-core.owl.ttl` → `gits-operational.owl.ttl` + `owl:imports` L1（钉 `versionIRI` + 内容哈希）；`KnowledgeArchitectureConfig:167` → `JenaOntologyAdapter` → `DefaultActivationPlanner.versions.ontology` 逐环验 plan hash；KERT：`90_control/ontology/` 换放「L1 副本 + L2 本体」、`ontology_reference.json` 改 `authorityEntity` + 新钉值、物化链路重跑；先钉新值 → 后切消费 → 旧值只读 ≥1 周期 | `gits-operational.owl.ttl` 不存在；基线 TTL 未改名、无 `owl:imports`；`apps/api/src/main` **无 `SemanticQueryPort` 生产装配**（接口在 `modules/semantic-runtime/.../SemanticQueryPort.java:9`，实现仅 `FailClosedSemanticQueryGuard.java:17`；`apps/api/src/test/java/com/gien/gits/api/e2e/V1PrevisitChainTest.java:241` 已实测登记）；KERT `bank_front_ws/90_control/schema/ontology_reference.json` 仍是旧结构；两侧 `products.ttl` 哈希不同（GITS `e1b6e09e…` / KERT `e70bbe45…`，KERT 为陈旧副本，上一轮 RDF 实测 `targetedHits` 13 vs 0） | 双侧消费入口、钉值、原子窗口**全部未切** | Wave 2 + D4 会签 + `products.ttl:1` 前缀对齐 + 处置表零遗留 |
| **Wave 4** 门禁与符合性（内部规则） | `make conformance`（R1~R9 修订版、唯一 IRI/前缀白名单、Turtle+JSON-LD、场景化 Shape、07 号兼容性矩阵、PROVENANCE、versionIRI 钉值 + import closure 单版本）；六 CQ 执行；五态纪律接线（WAIVED 到期检查、激活门禁拒绝 `WAIVED`/`NOT_EVALUATED`）；全量变异回归矩阵；CI 接入 | `Makefile` **无 `conformance` 目标**；六 CQ 仅到设计/草案（`08-CQ语义验收矩阵.md`、`ONTO1-CQ1-CQ2履职准备-DRAFT.md`、`ONTO1-CQ5-四态原因码与负例设计-DRAFT.md`）；`--precheck` 显示 R6 `D3 unsigned`、R7 `still RETURN_TO_HLD` 仍 `NOT_READY`；`semantic-consumption` 门禁结论 `NOT_MET` | 规则门禁、CQ 执行、变异矩阵**均未接线** | Wave 3 + 夹具包 WI-A6 + D1/D2 未决项按五态登记 |
| **Wave 5** 契约库 ACTIVE 核验 | ACTIVE 五条件逐条核验记录 + 独立打包演练（构建/解析/验证/发布）+ 双仓消费方式不变验证 | 契约库不存在 ⇒ 五条件不可核验；无演练产物 | 未开始 | Wave 4 + 五条件签署 |
| **G6** 状态机 | `IMPLEMENTED`（G0~G5 全绿 + TL 记 `DEV_SELF_CHECK_PASS`）→ `QA_PASS`（独立 QA `qa-onto1-00x`，32→45 独立复算、6 CQ 重跑、双仓原子性）→ `OWNER_ACTIVATED`（PSO / Knowledge / GITS / ICO 分域激活）→ Loop 关闭 | `gate_state.current = RETURN_TO_HLD`；`EVIDENCE.json.independent_qa.status = pending` / `actor = null`；`qa_pass_recorded = false`；`CQ3` 受 D2 硬阻塞、`NOT_EVALUATED` | 三个状态跃迁**全部未达成** | 有效签署 + 独立 QA + 全部 Owner 决议 + 分域激活签署 |

---

## 2. 设计侧「已就绪」与磁盘侧「未落地」的分界

| 已就绪（候选/程序材料，**不等于实现**） | 位置 |
|---|---|
| 主设计 V2.0 与 22 字段逐术语权威矩阵、32→45 映射、六 CQ 矩阵、兼容性矩阵、外部依赖登记、证据账本 | `docs/review/ARCH-ONTO-2026-001-rereview-package/` 01~12（`MANIFEST.md:17-28` 哈希可复算） |
| 可签署载体 13 送审函 + 14 决议签署页 | 同包 `:29-30`；`--gate` 已报两件齐备 |
| L1 八类术语定义稿、建模规则 R1~R9、L4 注册表治理设计、命名空间 ADR 草案、Wave1 五条件方案、CQ 履职准备 | `docs/architecture/ONTO1-*-DRAFT.md` 系列 |
| D2 / D4 决策包、D1 申请书、D3 命名空间决策包、O-D4-2 差异决议草案、Owner 审核总清单与回执模板 | `docs/dispatch/ONTO1-*` 系列 |
| 送审操作卡 / 送审操作清单 / 结论回收与门禁更新预案（含 V1~V9） | `docs/dispatch/ONTO1-送审Owner操作卡-V1.0.md`、`loops/ONTO1-ontology-split/memory/handoffs/ONTO1-W-1-*.md` |
| Wave 0 锚点核对表（本次新增候选） | `docs/dispatch/ONTO1-Wave0输入锚点核对表-V1.0-CANDIDATE.md` |

**分界**：以上全部是 `FOR_REVIEW` / `DRAFT` / `CANDIDATE` / `OWNER_REQUEST` 性质；`CONTRACT_INDEX` 仍 `ENGINEERING_CANDIDATE`，ADR-0015/0016/0017 仍 `PROPOSED_FOR_P20_OWNER_REVIEW`，Word 版《工作区本体论设计整理-V0.1-候选说明》是**说明文档、不是实现授权**。AI 产出按 `AI_GUIDE.md:19` 只能作为候选 Claim/Proposal。

---

## 3. 人类动作 → 解锁波次（按依赖排序）

| 动作 | 解锁 | 权威登记 |
|---|---|---|
| C-1-a~e：指定具名评审人 / 批准发出 `13` / 交付包 / 设期限催办 / 收回已签署 `14` | **Wave 0**（唯一入口） | `loops/ONTO1-ontology-split/memory/OWNER_REQUESTS.md:52-63` |
| C-3-a：补 ≥3 位真正独立具名评审，或明确维持 `OWNER_REVIEW` | 决定能否记 `ARCHITECTURE_COMMITTEE_APPROVED`（现 V8 不通过） | `OWNER_REQUESTS.md:100-104`、`memory/ROLE_BOARD.yaml:210-232` |
| C-3-b/c：填名方式（手写 vs 重发 V1.2 包）、四角色名统一 | 签署页有效性与包自洽 | 同上 |
| A-1 / A-2：PSO、ICO 正式任命（现 `interim`） | **Wave 1** | `OWNER_REQUESTS.md:9-16` |
| D3：语义架构 Owner + 域名/基础设施 Owner 双联签（含真实根域） | **Wave 2** 硬前置 | `OWNER_REQUESTS.md:26` |
| D2：产品 Owner 对 40 处悬空引用逐条三分类 | CQ3 / 激活门禁 | `OWNER_REQUESTS.md:25` |
| D4：数据 Owner + 业务 Owner 会签 A-Box 权威矩阵与投影合同 | **Wave 3** 前 | `OWNER_REQUESTS.md:27-44` |
| D1：GB/T 48000.3-2026 正式文本 | 条款级参照对齐（已移出本次基线） | `OWNER_REQUESTS.md:24` |
| O-D4-2：外部标识模型出口 A/B/C 裁定（Owner 已采纳「B 过渡 → A 目标」） | CQ1 可判 `PASS` | `OWNER_REQUESTS.md:69-78,131` |
| 合同审批：`CTR-SEM-003/004/005` 拆条、`002` 收窄；`make generate` → `make check` | Wave 2 实施入口 | `AI_GUIDE.md:16`、执行计划 V2.0 `:74` |
| 独立 QA 签 `QA_PASS`；四 Owner 分域激活 | `OWNER_ACTIVATED` | 执行计划 V2.0 `:104-109` |

---

## 4. 禁止声明（与 `LOOP.yaml:23-33`、执行计划 V2.0 `:25-26` 一致）

- 本矩阵**不构成** `DESIGN_APPROVED` / `IMPLEMENTED` / `QA_PASS` / `OWNER_ACTIVATED` 的任何一项，不得用于提升门禁。
- 不得标 `FROZEN`、不得把候选公共模块标 `ACTIVE`、不得签发国标符合性声明或使用 `CONFORMANCE` 字样。
- 不得拆分权威本体、改变消费者入口、正式重钉、手改 `generated/`、跳过合同先行。
- 不得把 D1~D4 未决项、`WAIVED_FOR_DEVELOPMENT` 或 `NOT_EVALUATED` 当作已关闭或通过。
- 不得由 AI 代签、代勾六项技术结论、充当独立 QA，或把本矩阵登记为正式权威事实。
- `make check` 当前 RC=0 **不等于** Gate 解锁；`RETURN_TO_HLD`、Wave 0 BLOCKED、`independent_qa.status=pending` 均不变。
