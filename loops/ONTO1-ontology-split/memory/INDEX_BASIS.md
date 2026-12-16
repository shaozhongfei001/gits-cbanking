# ONTO1-ontology-split｜索引依据（代码事实索引与检索底座）

> 流程依据：`docs/governance/CODE-FACT-INDEX-PROCESS.md`（GOV-CFI-001）
> 约束：索引是 **DERIVED 派生视图**，只给线索；下表"回源结论"必须带 `文件:行` 才可被引用。

| 项 | 值 |
|---|---|
| **索引版本** | `.ua/merge-meta.json` @ `2026-09-15T17:50:17Z` → gits `7116904` / kert `64f6f87`（合并 5106 节点 / 4235 边 / 54 层 / 26 导览） |
| **新鲜度声明**（2026-09-21 收口实测） | **gits `STALE(6)`**：`make index-status` ⇒ `WARN`，`drift={'merge-meta.json': 6, 'meta.json': 6}`（阈值内，**非** FRESH）；**KERT `INDEX_STALE(144)`**（索引 @64f6f87 → HEAD 922a674d，漂移 144 提交 > 50 阈值）⇒ KERT 侧结论**必须回源直读**，不得由索引外推 |
| **门禁** | `make index-status` → **WARN**（`ua_index_gate: WARN (nodes=5106, drift={'merge-meta.json': 6, 'meta.json': 6})`，2026-09-21 收口实测）；上一条 PASS 记录（`evidence/index_status-20260920T132340Z.log`）**已过期**，引用时须注明日期 |
| **声明** | 本会话**未**声称掌握全局设计：KERT 侧结论全部来自**直接读取 + 全文扫描**（带 `文件:行`），未使用索引做结构外推。索引刷新登记为下一 holder 动作。 |

## 候选影响面（来自索引 L0/L1/L2，**未回源前不得作为事实**）

> 本会话主要用全文扫描而非索引定位——原因见下方"盲区"：本次问题的对象是**跨仓词法引用**与**术语同名**，索引无跨仓边、无词法命中表，故索引只能给出模块级候选面。

| # | 候选对象（模块 / 文件 / 类） | 索引来源 | 回源结论（`文件:行`） | 判定 |
|---|---|---|---|---|
| 1 | GITS 本体消费链 | `layer:` semantic/tooling | `apps/api/src/main/java/com/gien/gits/api/config/KnowledgeArchitectureConfig.java:171-175`（`ontologyPort` 绑 `specs/semantic/gits-core.owl.ttl`）；`:167` 注释声明 versions.ontology 由本体 SHA-256 派生 | 受影响 |
| 2 | KERT 钉值方 | `layer:` kert/domain | `examples/bank-front-knowledge-maps/90_control/schema/ontology_reference.json`（CTR-SEM-002 @sha256:705578d6…）；`.../90_control/ontology/PROVENANCE.json`（同哈希，pinnedAt 2026-09-16） | 受影响 |
| 3 | 合同登记 | specs | `specs/CONTRACT_INDEX.yaml:35`（CTR-SEM-001）、`:51`（CTR-SEM-002） | 受影响（Wave 2 拆条） |
| 4 | A-Box 前缀错配 | specs | `specs/knowledge-architecture/instances/product/products.ttl:1` = `https://gits.bank.example/ontology/core#`；本体前缀 = `https://gientech.com/gits/kno/`（`specs/data/customer-source-mapping.r2rml.ttl:2/:14`） | 受影响（真实缺陷） |

## 索引未覆盖、必须回源的盲区（本轮实际踩到的）

| # | 问题 | 索引为何答不了 | 回源位置（`文件:行`） |
|---|---|---|---|
| 1 | 哪些文件**词法引用**了 32 类名 / 34 属性名 / `gits:` 前缀 / ID 模式？ | 索引是符号与结构图，**无词法命中表**、无跨仓边 | 自建扫描器：`scripts/onto1_consumer_scan.py`（4818 文件 / 26690 命中，机读清单 `evidence/consumer-scan-hits.jsonl`） |
| 2 | 同名 token 究竟是不是本体消费？ | 索引无法区分"同名不同物" | 抽样回源：`adapters/persistence-relational/src/main/resources/mapper/foundation/ontology/OpportunityMapper.xml:62`（`customer_id = #{customerId}` ⇒ 库列，非本体属性）；`frontend/src/api/__tests__/engagement.spec.ts:13`（`import type { Customer } from '../../api/engagement'` ⇒ OpenAPI DTO） |
| 3 | `CTR-` 合同 ID 的引用面 | 索引未建 ID 模式检索 | 本轮新增扫描模式后检出（修复记录 `FAILURES.md` FAIL-2026-09-20-01 第 3 点） |

## 本批次新增的可复用结论（供下一 holder 免于重复通读源码）

| # | 结论 | 出处（`文件:行`） | 落地位置 |
|---|---|---|---|
| 1 | 基线本体哈希与计数可复现：`sha256 705578d6324abd0c…`、32 类 / 34 对象属性 / 1 数据属性 | `specs/semantic/gits-core.owl.ttl`（rdflib 复现，`evidence/baseline-v2-manifest.json`） | `LOOP.yaml` gate `wi_a1_baseline` |
| 2 | D3-A 残留实测为 **4 文件 5 处**，非复审包 09 号所述 3 处 | `src/kert/domain/knowledge_map.py:30`、`knowledge_source.py:64`、`ontology_assets.py:1`、`ontology_reference.py:1` 与 `:56` | `evidence/consumer-scan-dispositions.json`（`R-OBL-KERT-D3A`） |
| 3 | 复审包 09 号「`service_proposal.py:30` 为 ACTIVATION_CONTRACT」不准确：实测该行是 `PROPOSAL_SKILL_ID = "SP-20"` | `src/kert/application/service_proposal.py:30` | 同上（`R-OBL-KERT-SP20`） |
| 4 | `AC-` 前缀与银行账号号段**碰撞**（`AC-004` 为账号），裸 `AC-` 计数会严重虚高 | `scenario/seed/03_bank_data/transactions_20260101_20260708.csv:3` | 处置规则 `R-HOMONYM-AC-NUMERIC` |
| 5 | KERT 硬编码地图 ID 实测 7 处（`KM-CORP-RM-*`），与复审包 09 号一致 | `src/kert/application/skills.py:1005/1039/1073/1112/1144/1153` | 处置规则 `R-OBL-KERT-MAPID-HARDCODE` |
| 6 | 两仓仓根存在未跟踪运行时日志 `lightrag.log`（含合同 ID 引用），不构成本体迁移义务 | `lightrag.log`（两仓） | 处置规则 `R-RUNTIME-LOG` |
| 7 | 净迁移义务（file 级）共 **1052 行**：`CONTROL_PLANE_REQUIRED` 14 + `FOLLOW_MIGRATION` 1038 | `evidence/consumer-scan-obligations.csv` | WI-A2 报告 §3 |

## 本批次（2026-09-20T14:15Z，包 `W-1/review-submission`：送审程序与结论回收链路）

**索引用途**：本批次对象是**文书与程序**（复审包、送审函、签署页、状态机与门禁脚本），索引（节点/边）**给不出候选面**，故直接回源；`make index-status` 复跑 PASS（`nodes=5106, drift 0`）仅用于声明新鲜度。

| # | 回源位置（`文件:行`） | 结论（事实） |
|---|---|---|
| 1 | `docs/review/ARCH-ONTO-2026-001-rereview-package/MANIFEST.md:17-30` | 包内登记 **14 件**（01~14）+ 全量 SHA-256；01~12 与 V1.0 冻结值逐字一致 |
| 2 | `docs/review/ARCH-ONTO-2026-001-rereview-package/13-送审函-书面复审.md:44` | 反馈期限建议 **10 个工作日（至 2026-10-09）**，由秘书处汇总 |
| 3 | `.../14-书面复审决议签署页.md:11-13`、`:21-24`、`:30-35`、`:39-47`、`:51-56`、`:60-72` | 6 项决议；决议 1 三个可选项；决议 4/5/6 各有「有条件 / 要求修改 / 要求补充」分支 |
| 4 | `.../14-…签署页.md:92-98` | 签署表 5 位：主席 + 3 委员（语义/集成/数据）+ 秘书处汇总人 |
| 5 | `.../14-…签署页.md:78-80` | 知悉确认三项（条件 8 `IN_PROGRESS`；无实现/QA/激活声称；计数为 `SYSTEM_OBSERVATION`） |
| 6 | `docs/dispatch/ONTO-SPLIT-本体四层落地执行计划-V2.0.md:19-28` | 状态机与允许/禁止；「标 `DESIGN_APPROVED`/`FROZEN`」在复审前**明令禁止** |
| 7 | 同上 `:56` | `G-1` 条件①原文：书面复审结论 = `DESIGN_APPROVED` **或** `PASS_WITH_REQUIRED_CHANGES` **且条件已登记** |
| 8 | `docs/review/ARCH-ONTO-2026-001_整改复审意见_V1.0.md:112-132` | §5 十二项最小要求 + 两条路线（严格关闭 / 缩小批准范围，后者上限 `PASS_WITH_REQUIRED_CHANGES`） |
| 9 | 同上 `:134-157` | §6 书面复审四项重点；§7 允许/禁止清单（返工期间不得标 FROZEN / 不得启动拆分与重钉） |
| 10 | `scripts/onto1_review_package_check.py:26-41` | R1 **硬编码** 12 份冻结哈希；R2 要求 13/14 齐备；R3 校验 MANIFEST 登记自洽 |
| 11 | `scripts/loop_guard.py:100-123` | `NEXT_SESSION.holder` 必须等于 `ROLE_BOARD.baton.holder`；非 review 状态下 `STATE.implementation_actor` 必须等于 holder |
| 12 | `scripts/loop_guard.py:88-97` | Loop 目录内**禁止**残留三类字面量：双左花括号、`TEMPLATE` 加连字符前缀、英文「替换说明」占位句（三者任一即 FAIL ⇒ 新增文书须避开，**含本行自身的书写陷阱**） |
| 13 | `scripts/loop_guard.py:136-145` | `EVIDENCE.json` 的 gate 集合必须与 `LOOP.yaml.gates` **精确相等** ⇒ 新增文书**不得**顺手加 gate |
| 14 | `scripts/record_gate.py:59-63` | 每 gate 预算 5 次（记于 `memory/waves/W0-ITER.md`）；本批两 gate 用至 Attempt 2 |

**索引未覆盖（本轮踩到）**：`.ua/knowledge-graph.json` 不含 `docs/review/**` 的**内容级**信息（无条目级解析、无哈希），也无「包内件是否齐备」这类**集合完整性**判定 ⇒ 该问题只能由专用门禁（`onto1_review_package_check.py`）回答，本批次已回源并复算。

## 本批次（2026-09-20T15:05Z，包 `W1-prep/P-1-public-semantic-owner`：候任公共语义 Owner 能力准备）

**索引用途**：本批次对象是**文书（草稿）与基线语义回源**。索引（节点/边）**不含跨仓边、不含词法命中表**，对「某术语在哪被引用」「某属性 domain/range 实测值」既给不出也读不全 ⇒ 候选面靠索引无效，**全部回源本体/矩阵**。

| # | 回源位置（`文件:行`） | 结论（事实） |
|---|---|---|
| 1 | `specs/semantic/gits-core.owl.ttl:22-24`、`:27-30` | `gits:Customer` 为域引用类（映射 EDWCRM `A_ZHCX_CUST_BASE`，ADR-0010）；`gits:customerId` 为 DatatypeProperty（domain `Customer`，range `xsd:string`）—— 即矩阵登记的退役对象 |
| 2 | `specs/semantic/gits-core.owl.ttl:115-129` | `CorporateGroup:115-117`、`LegalEntity:119-121`、`GroupRelationship:123-125`（含 `relationshipType`/`ownershipRatio`）、`Product:127-129`（注释仍写「权威物理源为 KERT 产品卡」= 与设计 B-02 纠正口径不一致，注释未改写） |
| 3 | `specs/semantic/gits-core.owl.ttl:151-173` | `memberOfGroup` 实测 domain **`LegalEntity`** → range `CorporateGroup`；`relatesToGroup` domain `GroupRelationship`；`connectsFrom`/`connectsTo` 实测 range **`LegalEntity`** ⇒ 矩阵目标把它们放宽为 `Party`，属**扩大值域**，级别判定与复审包 07 号矩阵「放宽=minor」存在口径张力（待裁 O-3/O-5） |
| 4 | `specs/semantic/gits-core.linkml.yaml:25-36` | `Customer` 8 属性：`customer_id`(identifier)/`cust_name`/`cust_code`/`cert_no`/`cust_type`/`cust_status`/`region`/`brid` |
| 5 | `rg -n "playedBy"`（全仓） | 仅命中 `docs/review/…/03-逐术语权威矩阵-22字段.csv:5` 与 `evidence/attribution-45-v2.csv:5` 两处**文书括注**，**无本体/代码实据** ⇒ 若登记为命名对象属性则为第 **37** 条，与既有 36 条口径不自洽（待裁 O-2） |
| 6 | `grep -c "改指" evidence/attribution-45-v2.csv` → `5` | `range 改指 CustomerRole` 实测 **5 条**（`gateOfCustomer`/`ofCustomer`/`opportunityOfCustomer`/`profileOfCustomer`/`refersToCustomer`），另 1 条 `opportunityForProduct`→`ProductOffering`；**设计 §4.1 写「4 条」⇒ 设计文字与机读矩阵不一致**（待裁 O-4） |
| 7 | `grep -c "L1 公共业务语义核心" evidence/attribution-45-v2.csv` → `12` | L1 资产实测 **12 项 = 8 类 + 4 属性**，与设计 §4.2（8 类）+ 复审包 04-C（4 属性）分口径自洽 |
| 8 | `awk -F, '{print $NF}' evidence/attribution-45-v2.csv \| sort \| uniq -c` | 归属列分布：`基线映射 54` + `新增 33` = 87 行 = 45 模型资产 + 41 属性行 + 1 退役项，与 45/36/5/1 分口径自洽 |

**索引未覆盖（本批次踩到）**：① 术语的 **domain/range 实测值**须逐条读本体（索引无属性级约束信息）；② **同名 token 是否为本体消费**须回源分辨（索引不分同形异物）；③ **文书间口径一致性**（设计「4 条」vs 矩阵「5 条」）索引完全无法回答 —— 只能靠机读矩阵复算。

## 本批次（2026-09-20T14:21Z，包 `W-1/D2-pack`：D2 悬空产品引用的归一化决策包）

**索引用途**：本批次对象是**另一仓（KERT）产品卡正文与产品身份空间**，以及**跨仓词表碰撞**。
索引**无跨仓边、无语料级文本、无词表命中表** ⇒ 候选面靠索引无效，**全部回源**（卡片逐行读取 + 全文扫描 + 文件名定位）。
`make index-status` 复跑 PASS（`nodes=5106, drift 0`）**仅**用于声明新鲜度；KERT 侧 `INDEX_STALE(144)` ⇒ **未**据索引对 KERT 结构做任何新判断。

| # | 回源位置（`文件:行`） | 结论（事实） |
|---|---|---|
| 1 | `KERT:examples/product-recommendation-assets/03_core/*/version=*/product-cards/PROD-*.md:19,20,26,27,28,30`（13 张同构） | 三张关系字段与准入字段的**行号在 13 张卡中同构**（19/20/26/27/28/30）⇒ 后续按行号核对可复用，不必逐卡重读 |
| 2 | `KERT:…/PROD-CM-001.md:64-65`、`PROD-CM-003.md:65`、`PROD-CB-001.md:66`、`PROD-CB-002.md:65`、`PROD-FIN-001.md:77`、`PROD-FIN-002.md:72,75`、`PROD-FIN-003.md:75`、`PROD-IB-001.md:66`、`PROD-SET-001.md:65`、`PROD-SET-002.md:66`、`PROD-TF-001.md:66`、`PROD-TF-002.md:65` | 卡片**正文 §6** 给出每个悬空 token 的**中文语义名**（前置/配套/互斥/替代产品）——这是候选映射的决定性证据，**此前各裁定件（GK17 两组、D2 请求函）均未引用正文** |
| 3 | `KERT:src/kert/application/product_recommendation/eligibility.py:547,552`、`KERT:scripts/product_recommendation_golden_benchmark.py:8`、`KERT:tests/integration/test_sp15_contract_conformance.py:155` | `SETTLEMENT_ACCOUNT` 在**账户关系位**有**可执行消费者**：与客户 `accountRelationships` 事实比对；夹具由 `customer.hasAccount` 生成 ⇒ 该 token 至少跨三槽位（产品位 / 账户关系位 / 能力特性位） |
| 4 | `GITS:adapters/persistence-relational/src/main/resources/db/migration/h2/V021__corporate_product_knowledge_seed.sql:42,44,51,108` | GITS PI-0 种子另有**产品行**「对公结算账户」(:42)、「企业网上银行」(:51)、「外汇避险（远期结售汇）」(:108)；`SETTLEMENT_ACCOUNT` 还是**关键特性**取值 (:44) ⇒ 与 KERT `PROD-*` 身份空间**不重叠**，构成跨仓身份问题（不是缺失） |
| 5 | `GITS:specs/product-knowledge/product-taxonomy.yaml:68-69,167-168,197-200,203-204,215-218,221-222,229-232,239-240,265-268` | GITS 分类基线中与悬空取值**同物不同形**的族 / 品类：现金管理（族）、资金池、电子渠道（`has_products:false`）、承兑工具、票据贴现（`false`）、跨境结算、外汇服务（`false`）、流动资金、财务顾问（`false`）⇒ 交叉验证必须看品类层，只看产品层会漏 |
| 6 | `KERT:…/PROD-FIN-001.md:75`、`FIN-002.md:73`、`FIN-003.md:73`、`SET-001.md:64` 与 13 张卡 `:20` | `mutex_product_ids` **13/13 空**而正文仅 **4 处**叙述性互斥（含一处"无"）⇒ **零实例成立**；叙述**不得**充当实例 |
| 7 | `GITS:docs/architecture/GK17-产品卡引用空间裁定-V1.0.md:64-68,76,82-83`、`GK17-四项悬置口径裁定-V1.0.md:87-98` | 既有两组裁定的候选清单（5 条名称对应 + 族 + 工具/账户 + 未覆盖）与本批次**逐条对齐**；本批次**新增**的是"正文语义名 + 跨仓词表碰撞 + 证据强度 + 逐条机器校验"四件，**未**推翻既有候选 |

**索引未覆盖（本批次踩到）**：① **卡片正文**（§1~§11）的语义信息索引完全没有 ⇒ 候选映射必须读正文；
② **跨仓同名不同物**（`SETTLEMENT_ACCOUNT` / `CORPORATE_E_BANK` 在 GITS 侧另有身份）索引无跨仓边 ⇒ 只能回源种子与分类基线；
③ **产品族 / 品类层**与产品层的碰撞（`CASH_MANAGEMENT`）属**词表级**问题，索引答不了。

## 本批次（2026-09-20T15:20Z，包 `W-1/D4-pack`：D4 A-Box 权威确认决策包）

**索引用途**：本批次对象是**权威归属与来源系统**——属于「某能力/事实的权威在哪」类问题，索引 L0/L1 能给出**模块级候选面**（`specs/data`、`specs/semantic`、`docs/review`），但**给不出**「哪个系统是权威」「两套外部标识模型是否对齐」这类判定 ⇒ 候选面靠索引，**结论一律回源**。

| # | 回源位置（`文件:行`） | 结论（事实） |
|---|---|---|
| 1 | `specs/data/src-edwcrm-cust-base.v0.1.json:2-14` | 客户主数据源**已具名**：`system=EDWCRM`、`A_ZHCX_CUST_BASE`、`CUSTID`（`primary_key`）、`authority=AUTHORITATIVE`、`classification=SENSITIVE` ⇒ `CustomerRole` 候选 CR-1 为强证据 |
| 2 | `specs/data/customer-source-mapping.r2rml.ttl:4-15`；`specs/semantic/gits-core.owl.ttl:22-24` | 同一权威源在**R2RML 映射（CTR-MAP-001）**与**本体注释（ADR-0010）**两处一致 ⇒ 「值权威（源系统）/ 规则权威（映射合同）/ 存放（投影侧）」三列可分离 |
| 3 | `specs/data/source-contract.schema.json:7-26`；`specs/data/src-edwcrm-cust-base.v0.1.json:9-21` | 既有源合同已有 `system`/`owner`/`classification`/`effectiveFrom`/`objects[].{schema,name,authority,fields[].{name,role,mapsToSubject}}` ⇒ `SourceIdentifier` 六必填字段**可逐一对齐既有词汇，无需新造** |
| 4 | `specs/gk-ke/v1/examples/l1-1/positive/SemanticPackage.json:177-194` | GK-KE L1-1 **已登记** `core.ExternalIdentifier`（`scheme`/`value`/`issuedBy`，`identityRule=scheme+value`）⇒ 与 ONTO1 `SourceIdentifier` 并存构成两套外部标识模型（登记为 **O-D4-2**，MAJOR） |
| 5 | `docs/review/ARCH-ONTO-2026-001-committee-package/06-主设计文档-V1.2-送审快照.md:207-211` | 旧送审口径：「`Customer` 实例权威 = EDWCRM」但「`LegalEntity`/`CorporateGroup`/`GroupRelationship` 实例权威 = **GITS 运营库**」「`Product` = **KERT 产品卡**」 ⇒ 正是 B-02 要纠正的三处；须防回退（已在机读清单列为 `EXCLUDED`/`PROHIBITED`） |
| 6 | `docs/dd/mybatis-integration-spec.md:68` | `Customer`/`LegalEntity`/`GroupRelationship` 均属 `modules/operational-ontology`（运营库表）⇒ 运营库**存在**这些表，但只能作投影载体，不得作正式权威 |
| 7 | `docs/dd/gk-ke-contract/contracts/C01_系统边界与理论合同.md:10-14`、`:22`、`:41`、`:49-51` | 封版 C01 已给出同向口径（模拟源平台保管客户/产品主档；分析语义服务「不另存客户权威事实」；时间间隔左闭右开、业务日 Asia/Shanghai、记录时点 UTC；INV-01 每可变权威字段有唯一 ownerSystem） ⇒ 投影合同的时点与漂移条款有既有依据 |
| 8 | `specs/knowledge-architecture/instances/product/products.ttl:1`、`:9-12` | 该 A-Box 前缀为**占位根域** `https://gits.bank.example/ontology/core#`（本仓 `specs/` 下**唯一**命中），且自述「W3.1 投影产物」、含 13 个产品身份个体 ⇒ 若指定为 SIM 载体须先处置（登记为 **O-D4-6**） |
| 9 | `specs/data/oracle-to-gits-mapping.md:131-134` | 当前喂给系统的「客户主数据」来自 **Hermes 演示数据** ⇒ 这正是需要 SIM 临时权威声明的原因（无处权威 ≠ 无权威） |
| 10 | `docs/review/ARCH-ONTO-2026-001-rereview-package/03-逐术语权威矩阵-22字段.csv:6-7` + `specs/semantic/gits-core.owl.ttl:115-125` | 集团族（`EnterpriseGroup`/`GroupMembership`）仓内**只有角色级描述、零具名源系统、零源合同**；基线 `GroupRelationship` 的 `fromEntityId`/`toEntityId`/`ownershipRatio` 未绑定外部源 ⇒ **O-D4-7** |

**索引未覆盖（本批次踩到）**：① 「谁是权威」是**治理判定**，索引无权威字段；② 源合同的**字段级语义**（`role=primary_key`/`mapsToSubject`）索引未解析；③ 两套同名概念（`SourceIdentifier` vs `core.ExternalIdentifier`）的**跨包一致性**索引无法回答；④ 集团族的**缺失**（零证据）索引无法表达（"索引里没有" ≠ "不存在"，须回源确认）。

## P-3（D3 决策包）批次新增的可复用结论（供下一 holder 免于重复通读）

| # | 结论 | 出处（`文件:行`） | 落地位置 |
|---|---|---|---|
| 8 | 旧命名空间由脚本**从本体读取**（未硬编码）：`https://gientech.com/gits/kno/`；旧端术语 **67** = 32 类 + 34 对象属性 + 1 数据属性 | `specs/semantic/gits-core.owl.ttl:1`；`scripts/onto1_namespace_collision_check.py` `C-1a` | `evidence/iri-mapping-draft.csv`、决策包 §1 F1/F3 |
| 9 | 本体**无 `owl:versionIRI`、无 `owl:imports`** ⇒ 单版本闭包检查（C-3）当前**空转**，不得计为覆盖 | `specs/semantic/gits-core.owl.ttl`（全文件无该两谓词） | 决策包 §7.3-4；变异 `M4` / 元变异 `M-元` |
| 10 | 前缀缺陷实测 **2 处**（不是 1 处）：`C-2a` 前缀双绑定 + `C-2b` 同名不同 IRI（`gits:Product`） | `products.ttl:1`、`:10`、`:15`；`customer-source-mapping.r2rml.ttl:2` | `evidence/namespace-known-defects.json` |
| 11 | **`namespaces.json` 全仓不存在** ⇒ 碰撞检查输入只能取自映射草案；该文件属 D3 决策物，D3 未签期间**不得创建** | 仓根 `find . -name namespaces.json` → 无命中 | 决策包 §10.2-③ |
| 12 | 语义关系分布（机读复算，可复现）：`RETAINED 32`·`AUTHORITY_MOVED 4`·`REMODELED 23`·`TRANSFORMED 7`·`DEPRECATED 1`·新增 20；迁移域 67 | `evidence/iri-mapping-draft-summary.json` | 决策包 §5.1 |
| 13 | `RETAINED_AUTHORITY_MOVED` 实测 4 项：`LegalEntity`、`ProductKnowledgeCard`、`ProductKnowledgeVersion`、`supersedesVersion`（层迁移但短名与域/值域未变） | `evidence/iri-mapping-draft.csv` | 决策包 §5.3 `J-1`（待 TL 裁定） |
| 14 | 碰撞检查**当前 FAIL ⇒ 阻断发布**（C-2 未修）；`C-1b` 为 `NOT_EVALUATED` ⇒ D3 解除证据中的"碰撞检查绿"当前不可得 | `evidence/wi_a4_namespace_collision-20260920T142432Z.log` | 决策包 §7、NEXT_SESSION「三条硬事实」 |

> 本批次**未**使用索引做任何结构外推（gits `INDEX_FRESH` @71169042；KERT `INDEX_STALE(144)` 未刷新，KERT 结论一律回源 `文件:行`）。
> 本批次涉及的问题对象是"命名空间/前缀/IRI 集合"，索引**无前缀绑定表、无 IRI 集合视图**，故 8~14 全部由自建脚本从制品复算，属"索引未覆盖、必须回源"一类。

## 非声明

- 本文件是**派生线索 + 回源结论**的记录，不是权威职责定义；与 `specs/` 冲突时以 `specs/` 为准。
- 本文件不构成 `QA_PASS`，不作为 Gate/ADR 依据。
- KERT 索引漂移 144 提交未刷新 ⇒ **不得**据索引对 KERT 结构做新判断。

---

## W-1.5 收工｜索引声明与新增回源结论（2026-09-21T00:05Z）

**索引新鲜度声明（TL 角色强制）：`gits` = `INDEX_STALE`（本会话新增/改动脚本 8 个以上，索引未刷新）；`KERT` = `INDEX_STALE(144)`（未刷新）。**
**本批次未依赖索引定位**：PKG-A1/A2/A3 的审计范围由派工单 + HANDOFF 直接给定；全部结论由**自建脚本复算**或**逐条回源 `文件:行`**得出。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 15 | **E3 两条路径行为不同**（同冻结 revision `c5f7b671`）：删**声明行** ⇒ `exit=2` + `C-4_REQUIRED_PIN_MISSING`（具名 FAIL）；删**文件** ⇒ `exit=1` + `KeyError: 'refirement_gate_scope'`（**崩溃**）；删**范围外**钉值文件 ⇒ 仍 `[C-4] PASS（allow-list 4/4）` | TL 沙箱 `/tmp/a3root`（`--root` 副本）；`FAILURES.md` `W15A3-02/W15A3-03` |
| 16 | **PKG-A1 交付哈希与声明逐字一致且稳定**（4 秒两次取样不变）：脚本 `1982a9ec2017df97`、CSV `81e5ebc414df576c`、summary `325910baeac0a402`、报告 `89428f094a2af351` | `memory/handoffs/TL-AUDIT-W15-PKG-A1.md` §1 |
| 17 | **PKG-A1 门禁有牙齿**（TL 自建变异）：删 1 行 ⇒ `G2+G7`；证据行号改 999999 ⇒ `G4+G7`；Wave 改 `W9_BOGUS` ⇒ `G6`；还原 ⇒ `exit=0` 且 CSV 哈希**逐字回到** `81e5ebc4` | 同上 §4 |
| 18 | **PKG-A1 计数**：真义务 626 / 同名 0（"无可证明者"）/ 待回源 426 / 合计 1052；`tier` STRONG 626·MEDIUM 329·WEAK 97；Wave W3_CONSUMER_SWITCH 316·W2_SPLIT 291·W3_KERT_ASSETS 19；**P0（解析到本体/领域模型包）= 65** | `evidence/obligation-triage.csv`（TL 复算） |
| 19 | **"派工单弱面前缀在本批 0 行"属实**（严格 `path.startswith`）：`frontend/`·`tests/`·`adapters/persistence-relational/`·`evidence/`·`loops/` 全 0；易误判的是 `specs/.../tests/`、`specs/evidence/`（非顶层前缀） | 同上 |
| 20 | **`loop_guard` 禁止含 `echo ` / `printf ` 的命令**（`FORBIDDEN_COMMAND_PARTS`），故 D-11 的"日志自证 revision"**不能用 shell 拼** ⇒ 落地为 TL 工具自打印 | `scripts/loop_guard.py:33-34`；`FAIL-2026-09-20-W15TL-06` |
| 21 | **`record_gate.py` 以 `shell=True`/`/bin/bash` 在仓根执行门禁命令**，重跑会**留下 attempt 日志**（未登记即成孤儿，证据板 E2 拦下） | `scripts/record_gate.py:69`；`FAIL-2026-09-20-W15TL-07` |

## 2026-12-11 收工｜索引声明与新增回源结论（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`。** `.ua/` 目录不存在；`make index-status STRICT=1` RC=2 FAIL（F1 索引产物 `.ua/knowledge-graph.json` 缺失、F2 `merge-meta.json` 未记录 `kertCommit`）；`/usr/bin/ua` 是 Ubuntu Pro CLI，不是 understand-anything 生成器。刷新必须走 `docs/governance/CODE-FACT-INDEX-PROCESS.md` 的 IDE `/understand` 流程，本会话未伪造任何 DERIVED 产物。

**本批次未使用索引定位**：按 C1/C3，索引未覆盖即回源；结论不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据；`STATE.json:96-99` 登记的 `INDEX_FRESH@71169042` 与磁盘事实不一致，以磁盘与门禁实测为准。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 22 | **生成物与合同源一致 ≠ 权限合规**：`check()` 先比对逐文件哈希（本轮通过），再判可写位（本轮 61 文件 644 ⇒ FAIL）；`generate()` 的最终态是 `chmod(0o444)` | `scripts/contract_pipeline.py:330-339`、`:304` |
| 23 | **门禁链解释器继承**：`Makefile:7` 优先 `.venv/bin/python`，`run_gates.py:33` 以 `sys.executable` 传给全部子门禁 ⇒ 依赖必须在 venv 齐备，单跑系统 `python3` 的结论不可外推 | `Makefile:7`；`scripts/run_gates.py:33` |
| 24 | **棘轮只拦新增**：`--instances-check` 用 `baseline` 差集判 FAIL；`REVERSE-GATE` / `MANUAL-GATE` 仅为可见性打印，不参与判定 | `scripts/loop_guard.py:237-253`、`:329-349` |
| 25 | **Maven 卡顿根因是 NVD 下载而非带宽**：`dependency-check:12.1.0` 拉取 444,776 条记录；跳过该插件后 14 模块 29.5s BUILD SUCCESS | `/tmp/onto1-mvn-system-install.log`；`/tmp/onto1-mvn-skip-install.log` |

## 2026-12-11 路径 A 收工｜索引声明与新增回源结论（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`.ua/` 仍不存在）。本批次**未使用索引定位**：Wave 0 锚点与理想设计差距全部由 `文件:行`、哈希复算与只读门禁实测得出；按 C1/C3，结论不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据；两份交付物均标 `CANDIDATE`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 26 | **复审包当前未漂移**：01~14 逐件 sha256 与 `MANIFEST.md` 登记一致；`--gate` 报 R1 12/12、R2 两件、R3 14 件；`--selftest` 的 M1/M2 被拦、M0 对照 PASS | `docs/review/ARCH-ONTO-2026-001-rereview-package/MANIFEST.md:17-30`；`scripts/onto1_review_package_check.py` 本轮输出 |
| 27 | **本机缺 `zip` 命令**导致 `--dryrun` 与操作卡第 3 步失败；`--zip` 校验路径不调用 `zip`（脚本 `:56-83` 用 `zipfile` 读包），Python 标准库造包可等价替代且实测 `members=15 missing=0 extra=0 mismatch=0 / PASS` | `docs/dispatch/ONTO1-送审Owner操作卡-V1.0.md:49-58`；`scripts/onto1_zip_manifest_verify.py:88-95,133-139` |
| 28 | **磁盘侧仍是单一 32 类本体**：255 三元组 / 32 `owl:Class` / 0 `skos:Concept` / 0 `NamedIndividual`；`CONTRACT_INDEX` 仅 `CTR-SEM-001/002`，无 `003/004/005`；`onto_split_check.py` 与 `make conformance` 均不存在；`apps/api` 无 `SemanticQueryPort` 装配 | `specs/semantic/gits-core.owl.ttl`；`specs/CONTRACT_INDEX.yaml:35,51`；`apps/api/src/test/java/com/gien/gits/api/e2e/V1PrevisitChainTest.java:241` |
| 29 | **Wave 0 唯一硬阻塞是人类签署件**：A1~A9 锚点全 READY，A10 D3 签署件 NOT_READY（Wave 2 前置），A11 已签署 `14` BLOCKING；`V8` 独立性不通过时只能记 `OWNER_REVIEW` | `docs/dispatch/ONTO1-Wave0输入锚点核对表-V1.0-CANDIDATE.md` §1/§5；`memory/ROLE_BOARD.yaml:223-224` |

## 2026-12-11 Owner 决策收工｜索引声明与新增回源结论（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`.ua/` 仍不存在）。本批次未用索引定位；结论不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据；三份交付物均标 `CANDIDATE`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 30 | **「维持 `OWNER_REVIEW`」在既有台账中已有明确定位**：`§9.4 路径 A` 写明「不构成委员会批准 ⇒ Wave 0 仍 BLOCKED；若要推进须 Owner 以自身权限书面改写 `wave_0` 解锁条件，TL 不代改」 | `memory/OWNER-DECISIONS-2026-09-21-LANDING.md:194-207`；`LOOP.yaml:55,75`；`memory/ROLE_BOARD.yaml:224` |
| 31 | **V8 是 `OWNER_REVIEW` 情形下的确定性阻断**：V1~V7/V9 可通过，V8 记 `INVALID_RETURN`/退回补正 ⇒ 未先改写判据就交回签署页会导致门禁零动作；故「先签治理决议、再交回签署页」顺序不可颠倒 | `memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:38-44` |
| 32 | **演示数据不足以支撑 L1 八类的完整 A-Box**：13 个产品个体 + 3 条客户主档可得；`legal_entity`/`group_relationship` 仅表结构零种子行，`group_flag` 布尔与自然语言子公司描述不构成实例；`ontology_seed.json` 32 对象属 L3 不得混入 45 分口径计数 | `specs/knowledge-architecture/instances/product/products.ttl`；`demo-bootstrap/bundle/gits/db-migration/h2/V018__customer_seed_data.sql:4-30`；`V003__customer_context.sql:45-52,115-116`；`scenario/seed/05_knowledge/ontology_seed.json` |
| 33 | **SIM 具名载体与六必填已有 Owner 批准口径**（O-07）：`SIM-PRODUCT-CATALOG` / `SIM-CUSTOMER-MASTER` / `SIM-GROUP-REGISTRY`；`SourceIdentifier` 不另建载体；缺 `authorizationBasis` ⇒ `MISSING_SOURCE_IDENTIFIER`；freshness 相对 `scenarioAsOf` 判定 | `docs/architecture/ONTO1-SIM临时模拟权威声明草案.md:98-135` |

## 2026-12-11 附录 A 签署登记收工｜索引声明与新增回源结论（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0 + WARN F1/F2，`.ua/knowledge-graph.json` 仍缺失）。本批次未用索引定位；结论不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据；本轮只做 Loop 状态登记，交付物性质仍为 `CANDIDATE`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 34 | **附录 A 决议签署 ≠ 治理改写生效**：第 5 条要求「决议签署 + 有效签署页 `14` 回收 + V1~V9 判定 `ACCEPTED`」三项，当前仅第 1 项满足；且明写「TL / AI 不得代改上述治理文件、不得代签、不得据此提前提升门禁」⇒ `wave_0`、V8 判据、`gate_effect` 均须由 Owner 以自身权限改写 | `docs/dispatch/ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:63-100`（附录 A 第 2/3/5 条）；`LOOP.yaml:55,75`；`memory/ROLE_BOARD.yaml:224` |
| 35 | **冻结包内 `14` 填名会破哈希**：磁盘 sha256 `df2933d1e183b9d50e…` 与 `MANIFEST` 登记一致；`14` 签署表姓名/签字/日期列为空，四席沿用旧角色名 ⇒ 按 §2 口径 2 应在**纸质/另存签署件**上手写填写，冻结包文件不动 | `docs/review/ARCH-ONTO-2026-001-rereview-package/14-书面复审决议签署页.md`（签署表）；`memory/ROLE_BOARD.yaml` `outstanding_technical_items`；`docs/dispatch/ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:33-37` |
| 36 | **交回后的记账与判据位置**：归档命名 + `sha256` + `review-submission-verdict.json` 见预案 `:46-49`，V8 判据正文在 `:40`，V9 在 `:41`；三形态受理均先归档再判有效性 | `memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:40-49,82,110,142` |

## 2026-12-11 「授权代执行 ②」收工｜索引声明与新增回源结论（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`.ua/knowledge-graph.json` 仍缺失）。本批次未用索引定位；结论不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据；新增副本性质 `CANDIDATE / NOT_SIGNED / NOT_EFFECTIVE`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 37 | **AI 代勾/代签会自毁签署件有效性**：`agent_must_not` 禁止代替 Owner/委员会签署；最小方案 §6 禁止 AI 代填 `13`/`14` 签署栏与代勾六项结论；V8 明示预填/代勾 ⇒ 只能记 `OWNER_REVIEW` 并退回补正；V6 要求主席 + 汇总人签字与日期；V9 要求有效签署页 + V1~V8 全过才可申请提升 | `LOOP.yaml:68-75`；`docs/dispatch/ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:114-121`；`memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:38-41` |
| 38 | **另存副本不触碰冻结包**：`14` 蓝本 sha256 `df2933d1e183b9d50e…`；副本正文逐字一致、`- [x]` 0 处 / `- [ ]` 16 处 / 签署表 5 行全空；副本置于 `docs/dispatch/` 避免被误认为 ③ 已交回签署件（`docs/review/` 是归档目的地） | `docs/review/ARCH-ONTO-2026-001-rereview-package/14-书面复审决议签署页.md`；`docs/dispatch/ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md`；`MANIFEST.md:17-30` |

## 2026-12-11 L1~L4 SIM 制品收工｜索引声明与新增回源结论（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`.ua/knowledge-graph.json` 仍缺失）。本批次未用索引定位；制品性质 `CANDIDATE / SIMULATION_ONLY / NOT_AUTHORITATIVE / NOT_EFFECTIVE`，结论不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 39 | **理想设计的 45 项计数可由设计文档逐条回源**：L3 19 / L1 8 / L2 12 = 39 OWL 类，L4 1 SKOS + 5 Schema；36 对象属性 = 19+13+4，0 数据属性；32 基线类去向 19/10/3/0 | `docs/architecture/ONTOLOGY-SPLIT-DESIGN-V2.0-REVIEW.md:104-164,299-324`；`docs/review/ARCH-ONTO-2026-001-rereview-package/04-基线32项映射表.md` |
| 40 | **磁盘演示数据可支撑的 SIM A-Box 上限**：13 个产品身份（`products.ttl` 的 `prod:*`）、3 条客户主档（`V018` 的 `CUST-CORP-*`）、3 种 `task_type`（`tasks.jsonl`）；集团族零种子行、`authorizationBasis` 缺 ⇒ 具名拒绝而非发明数据 | `specs/knowledge-architecture/instances/product/products.ttl`；`demo-bootstrap/bundle/gits/db-migration/h2/V018__customer_seed_data.sql`；`scenario/seed/06_interactions/tasks.jsonl`；`docs/dispatch/ONTO1-D4-决策包-V1.0.md:127,135` |
| 41 | **SIM 制品可复现且与权威目录零耦合**：构建器只读 5 个权威输入并写 `PROVENANCE.json` 哈希；守卫 C1~C10 + 变异 M0~M8 全绿；二次构建 17 产物哈希逐字不变；`specs/`·`generated/`·`docs/review/`·`LOOP.yaml` 的 `git status` 为空 | `docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1/build_sim_artifacts.py`、`onto_split_sim_check.py`、`PROVENANCE.json`；本会话只读实测 |

## 2026-12-11 全波次演练收工｜索引声明与新增回源结论（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`.ua/knowledge-graph.json` 仍缺失）。本批次未用索引定位；演练产物性质 `CANDIDATE / SIMULATION_ONLY / NOT_AUTHORITATIVE / NOT_EFFECTIVE`，不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 42 | **理想设计的 Wave 0~G6 共有四类不可由 AI 闭合的权威动作**：`wave_0` 需有效签署页 `14` + V1~V9 `ACCEPTED`；Wave 2 需 D3 双 Owner 联签；`QA_PASS` 需独立 QA；`OWNER_ACTIVATED` 需四 Owner 分域激活签署。`agent_must_not` 明列「代替 Owner/委员会签署、批准契约激活、单人提升 ACTIVE、充当独立 QA、把建议结论登记为正式权威事实」 | `LOOP.yaml:55-60,68-75`；`docs/dispatch/ONTO-SPLIT-本体四层落地执行计划-V2.0.md:104-109` |
| 43 | **已撤回（见本文件条目 45）**：原称「全波次技术形态可构造且判据有牙齿、R1~R9 8/9、CQ4~CQ6 PASS」不成立。现口径：7 波次机读产物 + `--gate` 7/7 + `--selftest` 7/7 仅证明技术形态可构造；冻结 R1~R9 `NOT_EVALUATED (0/9 未执行)`、冻结 CQ4/5/6 `NOT_EVALUATED`、ACTIVE 五条件 0/5（未执行）；7 个权威文件演练前后哈希一致 | `docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1/wave_rehearsal.py`、`rehearsal/wave-rehearsal-report.json`；`08-CQ语义验收矩阵.md:41,53,65`；`ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:117,127,137` |




## 2026-12-11 独立只读评审发现｜先登记后修（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`.ua/knowledge-graph.json` 仍缺失）。本批次未用索引定位，全部回源 `文件:行` 与只读实测；评审意见为**候选**，不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。失败逐条登记见根 `FAILURES.md` 的 `FAIL-2026-12-11-02`。

| # | 回源结论（本次新增/更正） | 证据位置 |
|---|---|---|
| 44 | **更正旧结论 40**：磁盘实为 30 条 SIM 已批准关系实例 + 10 未解析（8 待补 / 2 作废）= 40 引用；`LOOP.yaml` 的 28 投影 / 12 隔离是配置 v1.1.0 之前口径，`quarantinedAliases` 现为空集。10 与 12 是版本口径差，不是同一事实两种说法 | `specs/knowledge-architecture/instances/product/sim/product-relations.SIM.ttl:1-7,25`；`specs/knowledge-architecture/instances/product/UNRESOLVED.json`；`specs/knowledge-architecture/instances/product/projection-config.json`；`LOOP.yaml:136-141` |
| 45 | **更正旧结论 41/43**：「守卫有牙齿」「CQ4~CQ6 PASS」「R1~R9 8/9」「ACTIVE 1/5」均不成立 —— 演练器 CQ/R/ACTIVE 编号为自创或写死，不是冻结 08 号矩阵与 R1-R9 DRAFT 的判定；9 个语义破坏变异曾全部放行 | `wave_rehearsal.py:124-127,211-242`；`08-CQ语义验收矩阵.md:41,53,65`；`ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:117,127,137`；`onto_split_sim_check.py:1-254` |
| 46 | **03 号 CSV 是属性 domain/range 的权威口径**：L2 三条新增属性与 L1 三条属性存在偏差；`segmentOf` 方向在 KERT 两流水线相反，须标「待裁定」，不得由 TL 裁定 | `03-逐术语权威矩阵-22字段.csv:66-69,77,81,82`；`04-基线32项映射表.md:60`；`ONTOLOGY-SPLIT-DESIGN-V2.0-REVIEW.md:322`；`Leibniz-KERT/src/kert/application/extract.py:248`；`scripts/seed_customer_knowledge.py:355` |
| 47 | **六必填以 D4 包为准**：`sourceSystem`/`objectType`/`originalId`/`validFrom`/`extractedAt`/`authorizationBasis`；SIM 旧稿丢 `validFrom`、多 `sourceVersion` | `docs/dispatch/ONTO1-D4-决策包-V1.0.md:122-127` |
| 48 | **解卡链自相矛盾**：附录 A 第 5 条令 V8 改写生效依赖 V1~V9 `ACCEPTED`，而 V8 改写前必然不通过 ⇒ 不存在「只差签 14」的直通路径；Owner 决定改走 SIM 车道 | `ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:59,94`；`OWNER-DECISIONS-2026-09-21-LANDING.md:236-238`；`NEXT_SESSION.md:707` |
| 49 | **引擎可真验证**：Jena 6.2.0 的 `ShaclValidator` 已有生产用法，可在 `adapters/semantic-jena` 测试里对 SIM 形状跑正反例，属 `LOOP.yaml:87-93` 授权的自动化测试 | `pom.xml:20`；`adapters/semantic-jena/src/main/java/com/gien/gits/adapter/jena/JenaSemanticRepositoryAdapter.java:42-45`；`LOOP.yaml:87-93` |

## 2026-12-11 A~F 整改收工｜索引声明与新增回源结论（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0，WARN F1/F2；`STRICT=1` RC=2 FAIL）。本批次未用索引定位，全部回源 `文件:行` 与只读实测；结论不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。

| # | 回源结论（本会话新增/更正） | 证据位置 |
|---|---|---|
| 50 | **产品关系事实可机读回源**：`product-relations.SIM.ttl` 30 条直接关系三元组；`UNRESOLVED.json` 记 `relationInstances=30`/`unresolvedReferenceCount=10`；`projection-config.json` v1.1.0 的 `quarantinedAliases` 空集、`formalRelationRelease=NOT_AUTHORIZED`；已写入 `PROVENANCE.json.inputFacts.productRelations` 并由守卫 C10 校验输入哈希 | `specs/knowledge-architecture/instances/product/sim/product-relations.SIM.ttl`；`specs/knowledge-architecture/instances/product/UNRESOLVED.json`；`specs/knowledge-architecture/instances/product/projection-config.json`；`PROVENANCE.json` |
| 51 | **冻结判据与沙箱探针的编号不可互换**：08 号矩阵的 CQ4/CQ5/CQ6 分别是 ActivationPlan planHash 重算、L4 四态可区分原因码、动作回执与 planHash 复算；R1-R9 DRAFT 的 R7/R8/R9 分别是元数据完备性、版本可追溯与影响面、引用完整性与 import closure。演练器旧的 CQ4/5/6 与 R1~R9 是自创编号 ⇒ 改称沙箱检查/探针，冻结判据一律 `NOT_EVALUATED` | `08-CQ语义验收矩阵.md:41,53,65`；`ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:117,127,137`；`wave_rehearsal.py`；`rehearsal/wave-rehearsal-report.json` |
| 52 | **Jena 6.2.0 可对候选形状做非空转验证**：`ShaclValidator.get().validate(shapesGraph, dataGraph)` 给出具名 `sh:message`；`sh:targetClass` 须从形状图按谓词取（6.2.0 的 `Shapes.getTargets().getTargetClasses()` 不直接暴露）；目标节点数 > 0 才能排除空转。8 个测试含形状哈希常量 `cd0a584a…` 可追溯到 `tbox/shapes.sim.ttl` | `adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1SimShapeValidationTest.java`；`adapters/semantic-jena/src/main/java/com/gien/gits/adapter/jena/JenaSemanticRepositoryAdapter.java:52`；`pom.xml:20`；`tbox/shapes.sim.ttl` |

## 2026-12-15 收工｜第一层解锁候选 Proposal（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0，WARN F1 索引产物缺失 / F2 kertCommit 未记录；`STRICT=1` FAIL）。本批次**索引未覆盖**，未用索引定位，全部按 GOV-CFI-001 §4 回源 `文件:行`。候选影响面：`docs/dispatch/ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md`（决议与 §2 口径）、`docs/dispatch/ONTO1-14签署页-填写副本-V1.0-CANDIDATE.md`（空白副本）、`loops/ONTO1-ontology-split/LOOP.yaml`（门禁）、`loops/ONTO1-ontology-split/STATE.json`（签署登记）、`docs/governance/ONTO1-三方评审召集规则-DRAFT.md`（T-8）、`Leibniz-KERT/specs/ontology/PROVENANCE.md`（目标形态）、`Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml`（同日决议）。本批次结论为**候选**，不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 53 | 附录 A 决议 `ONTO1-OWNER-2026-12-11-01` 已由 Owner 具名文字确认但**未生效**：第 5 条三项条件仅 1/3；`wave_0` 解锁条件、V8 判据、`gate_effect` 三项治理判据均未改 | `ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:11,66-101`；`loops/ONTO1-ontology-split/STATE.json`（`owner_decision_20261211.appendix_a_signature`） |
| 54 | `owner_activated` 与 Wave 0~3 均 `BLOCKED`；`no_premature_promotion` 禁止以自检 / `refalign exit=0` / Owner 发函提前提升门禁 | `loops/ONTO1-ontology-split/LOOP.yaml:55-60,75` |
| 55 | L1 A-Box 权威 / 投影生效的 hard veto 属**数据平台方**；KERT 目标形态为独立受保护语义契约库，GITS/KERT 均为单向钉值消费方 ⇒ 选项 C 只能落 `NOT_AUTHORITATIVE / NOT_EFFECTIVE` 的 SIM 暂定定义 | `docs/governance/ONTO1-三方评审召集规则-DRAFT.md:36,62,79`；`Leibniz-KERT/specs/ontology/PROVENANCE.md:66` |
| 56 | 同日 KERT Owner 决议维持 SIM 车道、禁签 14 / 备签署材料、`DEFER` 正式解锁与独立 QA、`non_decisions` 含「不修改 GITS 仓库」⇒ 与本会话最小授权档存在**须 Owner 明示择一**的张力，AI 不自行判定优先序 | `Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:47-86` |

**交付**：`docs/dispatch/ONTO1-第一层解锁候选Proposal-V1.0-CANDIDATE.md`（`CANDIDATE / NOT_SIGNED / NOT_EFFECTIVE`，含问题 1 = V8 与附录 A 第 5 条循环依赖、问题 2 = 同日 KERT 决议冲突、§7 空白签署区）。零门禁写入、零代签、零 KERT 写入、冻结包 `14` 哈希未变。**2026-12-15 措辞澄清**：§2/§4/§7 已改写为白话 + 可勾选 A/B/C 选项，术语「待裁 0」「冲突披露」对应「问题 1」「问题 2」；结论、口径、门禁与签署要求均未变。

## 2026-12-15 收工（二）｜Owner A/A 裁定后的候选影响面（tech_lead）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0 + WARN F1/F2）。索引未覆盖，未用索引定位，全部回源 `文件:行`。本批次结论仍为**候选登记**，不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。候选影响面（**仅定位，均未修改**）：`LOOP.yaml:55`、`memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:40`、`ROLE_BOARD.yaml` 的 `review_panel.record_consequence.gate_effect`、`scripts/onto1_signature_verify.py:30,83,119`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 57 | **V8 判据有三处治理载体 + 一处工具化实现**：① `LOOP.yaml:55` `wave_unlock.wave_0`；② 预案 V1.0 的 V8 原文（独立性不成立 ⇒ 只记 `OWNER_REVIEW` 并退回补正，`INVALID_RETURN` 门禁零动作）；③ `ROLE_BOARD.yaml` `gate_effect`；④ `scripts/onto1_signature_verify.py` 把 V8/V9 工具化（`OWNER_REVIEW_ONLY`、单签禁记委员会批准）。Owner 选 A 的「书面改写」需覆盖前三处；第四处属实现层，须另行点名授权 | `loops/ONTO1-ontology-split/LOOP.yaml:55`；`loops/ONTO1-ontology-split/memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:29,40,43-45`；`scripts/onto1_signature_verify.py:30,83,119`；`ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:73-78` |

**交付**：`docs/dispatch/ONTO1-附录A第5条生效时点补充决议-V1.0-CANDIDATE.md`（供签草稿）；Owner A/A 裁定登记于 `memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十一（状态登记，非生效声明）。零门禁写入、零代签、零 KERT 写入、冻结包 `14` 哈希 `df2933d1…` 未变。

## 2026-12-15 收工（三）｜治理判据改写落盘（覆盖旧结论 53 / 57 的"未改"陈述）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0 + WARN F1/F2）。索引未覆盖，全部回源 `文件:行`。本批次为 Owner 点名授权范围内的**判据文本改写**，不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。

| # | 回源结论（本会话新增 / 更正） | 证据位置 |
|---|---|---|
| 58 | **更正旧结论 53 与 57 中「三项治理判据均未改」「第四处须另行点名」**：Owner 2026-12-15 点名授权后，三处治理载体 + 一处工具化实现均已改写；`wave_0` 为 `BLOCKED（当前状态）→ CONDITIONAL`（条件=OWNER_REVIEW 有效签署页 14 + V1~V7/V9 全过 + V8 记 OWNER_REVIEW 不作为 FAIL），V8 判据在单人已签场景输出 `OWNER_REVIEW_RECORDED` 而非 `FAIL`，`gate_effect` 与 `wave_0` 条件同步。**判据改写 ≠ 状态提升**：`gate_state.current` 仍 `RETURN_TO_HLD`、Wave 0~3 与 `owner_activated` 仍 BLOCKED、禁记委员会批准不变 | `loops/ONTO1-ontology-split/LOOP.yaml:55`；`loops/ONTO1-ontology-split/memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:31,42`；`loops/ONTO1-ontology-split/memory/ROLE_BOARD.yaml:224`；`scripts/onto1_signature_verify.py:20-24,81-97,167-172`；`memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十二 |

**复现实测**：`--gate` 5/5、`--selftest` 6/6（M5 `V8=OWNER_REVIEW_RECORDED`、冻结 14 `V8=FAIL`）；`make memory-check` / `evidence-check` PASS；`onto1_review_package_check.py --gate` PASS；`make check` RC=0（`gate-injection-tests` 声明无法判定，不计为通过）。

## 2026-12-15 收工（四）｜会话内文字确认 vs 有效签署页（回源）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0 + WARN F1/F2）。索引未覆盖，全部回源 `文件:行`。本批次为**状态登记**，不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 59 | **Owner 会话内具名文字确认（含「授权解锁」意图）不构成有效签署页 14，也不构成门禁提升理由**：V6 须主席 + 秘书处汇总人签字与日期；V8 须本人手写勾选、不得预填/代勾；V9 明写「自检通过 / `refalign exit=0` / **Owner 发函均不构成理由**」；`no_premature_promotion` 同义；KERT D4 前置条件未变（四席独立具名 + 有效签署页 14 + V1~V9 `ACCEPTED` + NOT_MET/INCONCLUSIVE 处置）。附录 A 第 3 条禁止借组织形式改写放宽技术内容 ⇒ 要改变该口径须 Owner **另行点名书面改写 V9 / `no_premature_promotion` / V6 / D4**，而非由 TL 直接改状态位 | `memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:40,42,43`；`loops/ONTO1-ontology-split/LOOP.yaml:68-75`；`ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:79-83`；`Leibniz-KERT/specs/onto1-owner-decision-2026-12-15.yaml:74-77`；`AI_GUIDE.md:19` |

**登记**：Owner 声明与意图见 `memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十三、`memory/NEXT_SESSION.md` 收工（四）。零状态位写入、零代签、零受理判定、冻结包 14 哈希 `df2933d1…` 未变。

## 2026-12-16 收工（五）｜Owner 指定值誊写件与 V6 缺口（回源）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0 + WARN F1/F2）。索引未覆盖，全部回源 `文件:行`。本批次为**候选制品 + 状态登记**，不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 60 | **Owner 会话内逐项指定结论值 ≠ 有效签署页**：V6 要求签署表含**主席 + 秘书处汇总人签字与日期**；12-11 已明文拒绝「代填姓名、签字、日期」；`agent_must_not` 禁「代替 Owner 或委员会签署」。故秘书处按本人指定值机械誊写的候选件可保留 9 处勾选，但签署表 5 行必须留空 ⇒ 不构成 ③ 交回、不进 V1~V9 受理；V9 与 `no_premature_promotion` 仍要求有效签署页 + 九项全过 | `memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:40,43`；`loops/ONTO1-ontology-split/LOOP.yaml:68-75`；`STATE.json.owner_authorization_20261211_fill_copy.declined`；`docs/dispatch/ONTO1-14签署页-Owner指定值誊写件-V1.0-CANDIDATE.md:1-2`；`memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十四 |

**复现实测**：`body_checkboxes_x=9`、`body_checkboxes_empty=7`、`d1_d4_ticked=4`、`signature_rows_empty=5`；冻结包 `14` sha256 `df2933d1e183b9d50e…` 未变、空白副本未改；`make memory-check` / `evidence-check` 见收工验证。

## 2026-12-16 收工（六）｜③ 交回完成 + 工具口径差（回源）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0 + WARN F1/F2）。索引未覆盖，全部回源 `文件:行`。本批次为 ③ 交回与状态登记，不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 61 | **③ 交回完成 ≠ ④ 受理 `ACCEPTED`**，且判据文本与工具化实现存在既存口径差：`onto1_signature_verify.py` 的 `REQUIRED_SEATS` 用新版四席名，14 号签署表沿用旧版角色名 ⇒ 对已签归档件输出 `INCOMPLETE` / `seats_filled=1` / `v8_verdict=FAIL`；该差异此前已登记为 `ROLE_BOARD.yaml:230` 未决项（统一角色名需重发 V1.2 包）。V6 文本判据（主席 + 汇总人签字与日期）与改写后 V8 文本判据（单人已签 ⇒ `OWNER_REVIEW_RECORDED`）均满足；TL 未擅自改工具或重发包 | `scripts/onto1_signature_verify.py:28,46-53`；`loops/ONTO1-ontology-split/memory/ROLE_BOARD.yaml:230`；`memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:40,42,43,48-51`；`docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:1-4`；`memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十五 |

**复现实测**：签署表 5 行完整、正文 9 勾 / 7 空、D1~D4 四格 `☑`；归档件 sha256 `e37c8f3ede72f42beeca3fa84035baf401c81ec05f2ccd351095805ab1e6b9ca`；`review-submission-verdict.json` 不存在；冻结包 `14` 哈希 `df2933d1…` 未变。（**该「不存在」为 ④ 判定前快照，2026-12-16 已按授权写入，见条目 62**）

## 2026-12-16 收工（七）｜④ 受理判定 + 专用 Loop 启用（回源）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0 + WARN F1/F2）。索引未覆盖，全部回源 `文件:行`。本批次为受理判定与证据记账，不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 62 | **受理 `ACCEPTED` ≠ 门禁提升**：V1~V9 文本判据逐项判定通过（V3/V5 N/A）⇒ `ACCEPTED`；但 V9 与 `no_premature_promotion` 要求「有效签署页 + V1~V8 全过」仅为**申请提升的理由**，形态 A 的 T+2~4h 状态位更新属 `HUMAN_GATE`，上一轮「不得提升 Gate」限定未解除 ⇒ 门禁零动作。方案 C 下 `onto1_signature_verify.py` 的 `INCOMPLETE` 属 **A-7 工具化形式口径**（工具自述不验真实独立自然人），不进入 V1~V9 文本判据；专用 Loop 启用与模型路由亦不改变主 Loop 权威顺序 | `memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:33-45,50,59`；`ONTO1-W-1-送审操作清单-V1.0.md:142`；`scripts/onto1_signature_verify.py:2-18,28`；`loops/ONTO1-ontology-split/memory/ROLE_BOARD.yaml:230`；`docs/dispatch/ONTO1-V1-V9受理判定表-V1.0-CANDIDATE.md`；`loops/ONTO1-unattended-longhaul/memory/BLOCKED.md`；`memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十六 |

**登记**：`evidence/review-submission-verdict.json`、`EVIDENCE.md` §16、`docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md` §11；专用 Loop `loops/ONTO1-unattended-longhaul/`（`in_progress` / `longhaul` / 13 角色白名单 / `HIGH_MODEL=hy4std`、`LOW_MODEL=hy4flash`）。冻结包 `14` 哈希 `df2933d1…` 未变。

## 2026-12-16 收工（八）｜R2 目标态变更：L1 A-Box 权威迁入 KERT（回源）

**索引新鲜度声明：`INDEX_ABSENT`**（`make index-status` RC=0 + WARN F1/F2）。索引未覆盖，全部回源 `文件:行`。本批次为**约定更新**，不进 Gate 判定、不作 ADR 依据、不记 `QA_PASS`。

| # | 回源结论（本会话新增） | 证据位置 |
|---|---|---|
| 63 | **Owner 强制把目标态改为选项 B（L1 A-Box 权威迁入 KERT）**，覆盖此前选项 C 与 `PROVENANCE.md:66` 的旧目标形态。但权威迁入要合法生效，先过 **S1.5**：ADR + 三方评审 **T-8 数据平台方书面同意回执** + `CONTRACT_INDEX.yaml` 合同源变更 + `make generate`/`check` + 专用 Loop/数据所有者授权。**hard veto 条目不删除、不静默改写，只以书面同意满足**；未取得前权威仍归数据平台方，AI 不得宣称迁移生效或伪造同意 | `ONTO1-三方评审召集规则-DRAFT.md:36,62,79`；`Leibniz-KERT/specs/ontology/PROVENANCE.md:66`；`ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:79-83`；`AI_GUIDE.md:19`；`loops/ONTO1-ontology-split/LOOP.yaml:68-75`；`memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十七；`docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md` R2 §0/§2/§3/§9/§11 |

**交付**：R2 提示词（新增 S1.5、流程图 `AUTH`/`HG8`/`G4B`、S4 权威实例落 KERT、角色/路由/禁止声明同步），供 Owner 新开会话执行。冻结包 `14` 哈希 `df2933d1…` 未变；`gate_state.current=RETURN_TO_HLD` 未变。
