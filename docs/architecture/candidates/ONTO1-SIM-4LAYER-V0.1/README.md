# ONTO1｜L1~L4 四层 SIM 本体制品 V0.1（CANDIDATE）

| 项 | 值 |
|---|---|
| 性质 | **SIMULATION_ONLY / NOT_AUTHORITATIVE / SIM_DESIGN_ONLY / NOT_EFFECTIVE** |
| 编制角色 | `tech_lead`（Wave -1 只读准备；Baton `tech_lead`，未交接） |
| 授权口径 | Owner 2026-12-11「基于演示数据进行设计、要有实际本体交付物、不耗在文档签署上」；落在附录 A 第 4 条 / O-07 SIM 暂定路线 |
| 理想设计来源 | `docs/architecture/ONTOLOGY-SPLIT-DESIGN-V2.0-REVIEW.md` §4、§4.5、附录 A；`docs/dispatch/ONTO-SPLIT-本体四层落地执行计划-V2.0.md` |
| 门禁 | `RETURN_TO_HLD`；Wave 0~3 与 `owner_activated` 仍 `BLOCKED`（`LOOP.yaml:19,55`） |
| 索引新鲜度 | `INDEX_ABSENT`（未用索引定位，全部回源 `文件:行` 与只读实测） |
| 不入库结论 | 本目录**不入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不是 `make check` 的 `gates/` 判据、不记 `DEV_SELF_CHECK_PASS`/`QA_PASS`** |

## 0. 这是什么 / 不是什么

这是**可解析、可校验、可复现**的四层本体候选制品（Turtle / SKOS / SHACL / JSON Schema / A-Box 夹具），用于把「理想设计与磁盘事实差距矩阵」中标为**零**的制品形态补成 SIM 级实体，供 Owner 在无严谨业务确认的前提下基于演示数据查看设计。

**不是**：不是权威四层拆分，不是 `specs/` 合同源，不是 `generated/` 制品，不是 `gits-operational.owl.ttl` 的替代品，没有 `owl:imports` 接线生产消费入口，没有 IRI 重钉、没有 `DESIGN_APPROVED`、没有 ACTIVE 契约库。用户可见的「差距」在**权威层面**仍是零关闭，理由见 `LOOP.yaml:23-33` `forbidden_now` 与 `:75` `no_premature_promotion`。

## 1. 目录与制品

| 层 | 文件 | 内容 |
|---|---|---|
| L1 | `tbox/l1-public-core.sim.ttl` | 8 个 `owl:Class`（Party / Organization / LegalEntity / CustomerRole / EnterpriseGroup / GroupMembership / ProductOffering / SourceIdentifier）+ 4 对象属性；`Organization ⊑ Party`、`LegalEntity ⊑ Organization` |
| L2 | `tbox/l2-kert-metamodel.sim.ttl` | 12 类 + 13 对象属性（基线 6 + 新增 7），`owl:imports` L1；`describesProduct: ProductKnowledgeCard → ProductOffering`；3 条产品关系 range 指 L1 |
| L3 | `tbox/l3-gits-operational.sim.ttl` | 19 类 + 19 对象属性，`owl:imports` L1；4 条 range 改指 `CustomerRole`、`opportunityForProduct` 指 `ProductOffering` |
| 跨层 | `tbox/shapes.sim.ttl` | SHACL `SourceIdentifierShape`：`sourceSystem` / `objectType` / `originalId` / `validFrom` / `extractedAt` / `authorizationBasis` 六必填（D4 包 §2），逐字段具名码 + `sh:datatype` / `sh:minLength` / `sh:minCount`，`originalId` 另有 `sh:pattern`；缺任一 ⇒ `MISSING_SOURCE_IDENTIFIER` |
| L4 | `l4/tasktype-scheme.skos.ttl` | 1 个 `skos:ConceptScheme` `TaskTypeScheme` + 3 个 `skos:Concept`（`FOLLOW_UP` / `BANK_DELIVERABLE` / `SPECIALIST_COLLAB`，源自 `scenario/seed/06_interactions/tasks.jsonl`） |
| L4 | `l4/schema/*.schema.json` | 5 个 Draft 2020-12 Schema 对象（含 `examples` 可校验实例）：ActivationContract / CapabilityPublication / EndpointBinding / ConsumerBinding / ContractVersion |
| A-Box | `abox/sim-products.ttl` | 13 个 `ProductOffering` 个体（源自 `specs/knowledge-architecture/instances/product/products.ttl`，载体 `SIM-PRODUCT-CATALOG`） |
| A-Box | `abox/sim-customers.ttl` | 3 个 `CustomerRole` 个体（源自 `V018__customer_seed_data.sql`，载体 `SIM-CUSTOMER-MASTER`） |
| A-Box | `abox/sim-knowledge-cards.ttl` | 13 个 `ProductKnowledgeCard` + 13 条 `describesProduct` 链接 |
| 映射 | `mapping.sim.json` | 32 项基线映射（19 保留 / 10 迁移重构 / 3 转制品 / 0 退役）+ 13 项净新增 + 等价性政策，解析自复审包 `04-基线32项映射表.md` |
| 治理 | `namespaces.json` / `PROVENANCE.json` / `VERSION` | SIM 命名空间、输入哈希、实测计数、六必填、具名拒绝、开放项、`0.1.0-SIM` |
| 工具 | `build_sim_artifacts.py` / `onto_split_sim_check.py` / `wave_rehearsal.py` | 可复现构建器 / **16 判据守卫 + 40 组变异复验** / 全波次沙箱演练器（12 判据 + 17 组变异） |

**合计**：39 OWL 类 + 1 SKOS 概念体系 + 5 Schema 对象 = **45 模型资产**；36 对象属性、0 数据属性；2 条 `owl:imports`（L2/L3 → L1）。与 `ONTOLOGY-SPLIT-DESIGN-V2.0-REVIEW.md:151-164` 的分口径计数一致。

## 2. 演示数据回源（不发明字段/权威）

| 事实 | 来源 |
|---|---|
| 基线 32 类 / 34 对象属性 / 1 数据属性、属性 domain/range | `specs/semantic/gits-core.owl.ttl`（`PROVENANCE.json` 记 sha256） |
| 13 个 `PROD-*` 产品身份与中文名 | `specs/knowledge-architecture/instances/product/products.ttl` |
| 3 条 `CUST-CORP-*` 客户主档 | `demo-bootstrap/bundle/gits/db-migration/h2/V018__customer_seed_data.sql` |
| 3 种 `task_type` | `scenario/seed/06_interactions/tasks.jsonl`（与 `V014__v11_seed_data.sql` 一致） |
| 32→45 逐项映射与净新增 | `docs/review/ARCH-ONTO-2026-001-rereview-package/04-基线32项映射表.md` |

**具名拒绝（fail-closed）**：演示数据没有 `authorizationBasis`，故 `SourceIdentifier` 个体数为 **0**，不伪造授权依据，判 `MISSING_SOURCE_IDENTIFIER` / `MISSING_AUTHORIZATION_BASIS`（`ONTO1-D4-决策包-V1.0.md:127,135`）。`legal_entity` / `group_relationship` 仅表结构零种子行（`V003__customer_context.sql:45-52`），`group_flag` 布尔不构成实例 ⇒ `EnterpriseGroup` / `GroupMembership` 个体数 **0**；产品关系**不是「40 处全隔离、零实例」**：磁盘另有 30 条 SIM 已批准关系三元组（12 `requiresProduct` + 18 `complementsProduct`，见 `specs/knowledge-architecture/instances/product/sim/product-relations.SIM.ttl`）与 10 条未解析引用（8 `PENDING_PRODUCT_CARD` + 2 `VOID_BY_OWNER_DECISION`，见 `UNRESOLVED.json`）；`projection-config.json` v1.1.0 的 `quarantinedAliases` 已为空集，`LOOP.yaml:136-141` 的 12 是旧配置口径（28 投影 / 12 隔离 = 40 引用），10 与 12 属版本口径差。正式关系发布仍 `NOT_AUTHORIZED`，**本 SIM 目录 A-Box 未投影关系实例（0）**。CQ1/CQ2/CQ3 仍 `NOT_EVALUATED`。

## 3. 运行

```bash
cd /home/szf/dev/gits-cbanking/docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1
/home/szf/dev/gits-cbanking/.venv/bin/python build_sim_artifacts.py
/home/szf/dev/gits-cbanking/.venv/bin/python onto_split_sim_check.py --gate
/home/szf/dev/gits-cbanking/.venv/bin/python onto_split_sim_check.py --selftest
```

守卫判据 C1~C16 覆盖：分层类/属性计数与**具名名单**、SKOS 具名概念、Schema 示例校验、32→45 映射**逐条内容回源 04 表**、imports 与 IRI 政策、A-Box 夹具（`describesProduct` 目标须为产品身份）、SourceIdentifier fail-closed（合法六字段个体不误杀）、**词边界标签/大小写与分隔符无关 + 键名与中文词干 + 逐行白名单 + verdict PASS** 的内容级状态纪律、输入哈希回源、**03 CSV 全部 36 条对象属性与 T-Box 交叉核对**（写「见基线OWL」回基线取）、**SHACL 具名码/datatype/minLength/pattern**、**具名类与 domain/range 完整性**、**`inputFacts` 30/10/0 输入文件实算且不得回到 40 处口径**、**Jena 测试资源与候选形状逐字同步**、**notDone 明示未记任何门禁结论（含 DEV_SELF_CHECK_PASS）**；C9 同时检查 JSON 数组内的字符串元素（不再漏掉放进数组的肯定式声明）。变异复验在临时副本做 40 组（M0~M8 结构、S1~S9 语义破坏、T1~T21 语义破坏与第三轮加固、P0 合法正例）并逐组断言具名判据；`wave_rehearsal.py --selftest` 另有 17 组（含磁盘汇总分叉、R 标题退回、R executed 与汇总串变异）。独立顾问 72 项对抗电池三组 escaped 均为空。**声明不覆盖（Owner 2026-12-13 决定维持 SIM 车道，不再加固；battery5 实测 44 个 held-out 同义改写 0 拦下、7 个对照全拦下）**：① 状态检查仍依赖固定词表，换词即漏，例如 `"phase": "approved"`、`"gate_result": "passed"`、`"signed_off": true`、「已上线」「已验收」「Owner has signed off.」；② `scan_claims()` 只读 `.json`、`.md`、`.ttl`（`onto_split_sim_check.py:262-267`），`.txt`、无后缀、`.yaml`、大写后缀文件不扫描；③ 演练器输出里的说明文字与未校验字段改动不拦，例如 `note`、`reason`、新增 `executedCount`、契约库 `PROVENANCE.json` 的 `status`。以上不覆盖项已登记 `FAILURES.md` 的 `FAIL-2026-12-14-01`，不构成 Gate 判定或通过结论。

## 4. 命名空间与 IRI 政策

全部使用 `https://onto1.sim.invalid/`，`.invalid` 为保留不可解析 TLD；`namespaces.json` 的 `authoritativeRootDomain` 为 `null`，`versionIRIPin` 为 `null`。IRI 政策仍是 `PENDING:{NS-L1}#X`（D3 未双 Owner 联签，`ADR-ONTO1-namespace-neutral-iri-DRAFT.md` 仅 DRAFT）。生产命名空间 `https://gientech.com/gits/kno/` 未出现在任何 SIM 制品中，无 `owl:versionIRI` 钉值、无正式重钉。

## 5. 口径方向与技术决策候选（2026-12-11，独立只读评审后更正）

**候选，非 Gate 结论**：以下仅为 TL 建议方向，均 `NOT_CONFIRMED` / `SIMULATION_ONLY`。Owner 明确 **D2、D5 不予确认**；其余四项方向保留。不得称「技术设计基线定型」或「冻结为设计基线」，也不再新增候选文档。

| # | 状态 | 口径 |
|---|---|---|
| D1 | 方向保留 | 框架栈：Jena 6.2.0 (arq+shacl) + rdflib 7.6 + jsonschema；Wave 2 前拟引入官方 LinkML 运行时；不引入 owlready2/OWLAPI/HermiT/Openllet/RDF4J/Fuseki/TDB2/ROBOT/skosify。**pySHACL 与 Kuzu 在本仓未安装未使用 ⇒ 未验证**（仅 KERT 侧声明 pySHACL 0.40.1 / Kuzu 0.11.3） |
| D2 | **NOT_CONFIRMED** | 45 项口径与 L1/L2/L3 SIM T-Box、L2 新增 7 条属性 domain/range **不作冻结**；逐条差异见下表与 `PROVENANCE.json.attributeRegistry` |
| D3 | 方向保留 | `refersToCustomer`：domain=`LegalEntity`、range=`CustomerRole`，登记 `REMODELED`，禁用 `owl:equivalentClass` |
| D4 | 方向保留 | 缺 `authorizationBasis` ⇒ 零 `SourceIdentifier` 个体 + 具名拒绝，不发明授权依据；六必填以 `ONTO1-D4-决策包-V1.0.md:122-127` 为准 |
| D5 | **NOT_CONFIRMED** | SIM 四层制品 + 全波次演练**不等于**技术设计基线定型；本批次仅为未越界的沙箱演练，只改现有文件 |
| D6 | 方向保留 | SKOS 用 rdflib 编写 + SHACL 校验；Shape 按 publish/ingest/runtime 三场景 |

### 5a. 属性 domain/range 与 03 号 CSV 逐条对照（暂定解释，不得冻结）

权威口径为复审包 `03-逐术语权威矩阵-22字段.csv` 的「域/值域」列；`SIM` 列为本目录 T-Box 的**暂定解释**。每条都在 `PROVENANCE.json.attributeRegistry` 机读登记，守卫 C11 用 CSV 与 T-Box 双向交叉核对。L1 的 03 CSV / 04 表:60 为 `Party`，设计附录 A:322 写 `LegalEntity`，二者本身不一致，故只登记不裁定。

| 属性 | 层 | 03 CSV 域→值域（`文件:行`） | SIM T-Box 域→值域 | 状态 |
|---|---|---|---|---|
| `describesProduct` | L2 | `ProductKnowledgeCard→ProductOffering`（03 CSV:76） | 同 | MATCH |
| `segmentOf` | L2 | `KnowledgeItem→Segment`（03 CSV:77） | `Segment→KnowledgeItem` | **待裁定**：方向相反；KERT 两流水线也相反（`Leibniz-KERT/src/kert/application/extract.py:248` 对 `scripts/seed_customer_knowledge.py:355`），TL 不裁定、不冻结 |
| `sourcedFrom` | L2 | `KnowledgeItem→KnowledgeSource`（03 CSV:78） | 同 | MATCH |
| `interprets` | L2 | `ProductInterpretation→ProductOffering`（03 CSV:79） | 同 | MATCH |
| `rulesFor` | L2 | `RuleBundle→ProductOffering`（03 CSV:80） | 同 | MATCH |
| `projectionOf` | L2 | `Projection→服务版本`（03 CSV:81） | `Projection→KnowledgeMapDefinition` | 偏差已登记（`服务版本` 不是 CSV 中的 OWL 类） |
| `evidenceOf` | L2 | `EvidenceBundle→目标对象`（03 CSV:82） | `EvidenceBundle→KnowledgeItem` | 偏差已登记（`目标对象` 未指定类型） |
| `memberOfGroup` | L1 | `Party→EnterpriseGroup`（03 CSV:66） | `LegalEntity→EnterpriseGroup` | 偏差已登记（附录 A:322 用 LegalEntity） |
| `relatesToGroup` | L1 | `GroupMembership→EnterpriseGroup`（03 CSV:67） | 同 | MATCH |
| `connectsFrom` | L1 | `GroupMembership→Party`（03 CSV:68） | `GroupMembership→LegalEntity` | 偏差已登记 |
| `connectsTo` | L1 | `GroupMembership→Party`（03 CSV:69） | `GroupMembership→LegalEntity` | 偏差已登记 |

`SourceIdentifier` 六必填（D4 权威口径）：`sourceSystem` / `objectType` / `originalId` / `validFrom` / `extractedAt` / `authorizationBasis`。旧稿丢 `validFrom`、多 `sourceVersion`，已按 `ONTO1-D4-决策包-V1.0.md:122-127` 改正；`tbox/shapes.sim.ttl` 对六字段给出具名码、`sh:datatype`、`sh:minLength`、`sh:minCount/maxCount`，`originalId` 另加 `sh:pattern`。

仅剩两类**外部依赖**（需你的数据/签署，不是技术选择）：D3 正式根域、D2/D4 会签；独立 QA 与分域激活签署。

## 5b. 全波次演练器（Wave 0~G6）

`wave_rehearsal.py` 把理想设计的剩余波次在 `rehearsal/` 沙箱里做**沙箱技术形态演练**（不是文档推演，也不是权威落地），产出 `wave-rehearsal-report.json` 与各波次机读产物；冻结判据一律 `NOT_EVALUATED`，不产生 Gate 结论：

| 波次 | 沙箱产物 | 技术形态 | 权威判定 |
|---|---|---|---|
| Wave 0 | `wave0/baseline-v2.sim.json`（5 输入哈希 + 基线提交 + A1~A12 锚点 + 3 条失败条件） | 技术形态已构造 | `BLOCKED`（A11 签署页 14 空白） |
| Wave 1 | `wave1/contract-library/`（README / MODELING-RULES / REFERENCE-ALIGNMENT / namespaces.json / VERSION / CHANGELOG / PROVENANCE.json）+ `active-five-conditions.json` | 技术形态已构造 | `BLOCKED`，ACTIVE 五条件 0/5（未执行核验；沙箱副本不构成独立版本线） |
| Wave 2 | `wave2/CONTRACT_INDEX.sim.json`（`CTR-SEM-003/004/005` 草案）、`split-check.sim.json`（32/32 覆盖、19/10/3/0、等价性禁用、IRI 碰撞 0）、`wave2/shapes/{publish,ingest,runtime}.sim.ttl` | 技术形态已构造 | `BLOCKED`（`specs/` 未改、D3 未联签） |
| Wave 3 | `wave3/ontology_reference.sim.json`（4 层内容哈希 + `planHash` + `oldPinPreserved`）、`atomic-window-plan.sim.json`（先钉→后切→旧值只读，`executed=false`） | 技术形态已构造 | `BLOCKED`（消费入口未切） |
| Wave 4 | `wave4/internal-rules.json`（7 项沙箱内部形态检查 7/7 + 冻结 R1~R9 `NOT_EVALUATED (0/9 未执行)`）、`cq-harness.json`（6 项 rdflib SPARQL 沙箱探针 + 冻结 CQ4/5/6 `NOT_EVALUATED` + 变异矩阵） | 技术形态已构造 | `BLOCKED`（冻结 R1~R9 与 08 号 CQ4/5/6 均未执行） |
| Wave 5 | `wave5/active-verification.sim.json` | 技术形态已构造 | `NOT_MET` |
| G6 | `g6/state-machine.sim.json`（`IMPLEMENTED` / `QA_PASS` / `OWNER_ACTIVATED` 三跃迁及未达成理由） | 技术形态已构造 | `NOT_ATTAINED` |

守卫 `G1~G11` 额外校验：**7 个权威文件（含 KERT `ontology_reference.json`）演练前后哈希逐字不变**、所有波次如实标 BLOCKED、**冻结 08 号矩阵 CQ4/CQ5/CQ6 与冻结 R1~R9 一律 `NOT_EVALUATED`（未执行）**、`authoritativeLanding=0`。沙箱内部 7 项形态检查 7/7、6 项 SPARQL 探针只报测量值（`SANDBOX_PROBE_MEASURED` / `NOT_EVALUATED`），**不得折算为 CQ 或 R 判据的通过数**。`--selftest` 的 M0~M11 断言「伪造波次通过 / 篡改权威哈希 / 违反等价性 / 伪造冻结 CQ 或 R 通过 / 伪造 G6 跃迁 / 伪造 ACTIVE 五条件 / 改 Gate 状态或汇总字符串」都会被具名判据拦下。

> 口径更正（`08-CQ语义验收矩阵.md:41,53,65` 与 `ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:117,127,137`）：旧稿的「CQ4/5/6 PASS」「R1~R9 8/9」「ACTIVE 1/5」是演练器自创编号与写死布尔值，不是冻结判据的执行结果，已改为 `NOT_EVALUATED` / 未执行 / 0/5。

```bash
/home/szf/dev/gits-cbanking/.venv/bin/python wave_rehearsal.py --gate
/home/szf/dev/gits-cbanking/.venv/bin/python wave_rehearsal.py --selftest
```

> 演练器只证明**技术形态可构造**；`判据有牙齿` 这一旧表述已被独立评审否决，现由 `onto_split_sim_check.py` 的 16 判据 + 40 组变异与 `wave_rehearsal.py` 的 12 判据 + 17 组变异给出可核验证据。它不改变 `LOOP.yaml:23-33` `forbidden_now`、`:55` `wave_unlock`、`:68-75` `agent_must_not`，也不产生 `DESIGN_APPROVED` / `QA_PASS` / `OWNER_ACTIVATED`。

## 6. 未做（红线）

未改 `specs/` · `generated/` · `specs/CONTRACT_INDEX.yaml` · 冻结复审包 01~14 · `LOOP.yaml` · `ROLE_BOARD.yaml` 治理规则；未新增 `CTR-SEM-003/004/005`；未跑 `make generate`；未切换消费入口、未标 `ACTIVE` / `FROZEN` / `DESIGN_APPROVED` / `QA_PASS`；未签发国标符合性表述；未代签、未代勾六项技术结论；未把本目录写入 `evidence/` 或 Gate 判定。`make check` 的 `semantic-consumption` 仍 `NOT_MET`，本目录的 SIM 示例**不构成**其闭合证据。
