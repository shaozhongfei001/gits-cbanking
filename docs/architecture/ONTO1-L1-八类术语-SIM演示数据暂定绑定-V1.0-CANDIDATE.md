# ONTO1｜L1 公共业务语义 · SIM 演示数据暂定绑定 V1.0（CANDIDATE）

| 项 | 值 |
|---|---|
| 文档编号 | `ONTO1-W-1-L1-SIM-BINDING-01` / V1.0-CANDIDATE |
| 日期 | 2026-12-11 |
| 编制角色 | `tech_lead`（Wave -1 只读准备；Baton 未交接） |
| 触发 | Owner 2026-12-11「公共语义定义目前没有真正业务人员，只能根据演示数据和设计暂时定义一份」 |
| 状态 | **`CANDIDATE` / `NOT_AUTHORITATIVE` / `SIMULATION_ONLY` / `NOT_EFFECTIVE`** |
| T-Box 来源 | `docs/architecture/ONTO1-L1-八类术语定义稿-DRAFT.md`（8 类 × 22 字段已齐全；本文**不改写**其任何取值） |
| 治理依据 | `docs/architecture/ONTO1-SIM临时模拟权威声明草案.md` 附录 A.1~A.4（O-07/O-08 已批准的 SIM 路线）、设计 V2.0 §3.2、复审包 `03`/`04` |
| 当前门禁 | `RETURN_TO_HLD`；Wave 0~3 全 `BLOCKED`；D2/D3/D4 未签 |

> **本文只补 A-Box 侧的「暂定实例绑定」**：T-Box 定义沿用既有 DRAFT，IRI 一律保持 `PENDING:{NS-L1}#X` 占位（D3 未签，不得填任何正式根域）。**不入 `specs/`、不入 `generated/`、不进 `evidence/`、不作 Gate 依据、不反写 T-Box、不得标 `ACTIVE`。**

---

## 1. 编制口径与硬边界

| 项 | 规则 |
|---|---|
| 取值优先级 | ① 已钉值机读矩阵 `evidence/attribution-45-v2.csv`（`05ec849e57a163a5…`）→ ② 复审包 `03`/`04`/`05` → ③ 设计 V2.0 → ④ **演示数据回源（本文新增，全部标 `[SIM 暂定]`）** |
| 严禁 | 不发明字段、不改写已登记取值、不用占位根域、不把演示数据外推为银行正式口径、不把 SIM 实例写成 L1 类定义、不混入 L2/L3 对象计数 |
| 权威 IRI | 全部 `PENDING:{NS-L1}#<短名>`；**不发布任何新中立 IRI** |
| 失效条件 | D2 / D4 正式签署、或 SIM 声明按 §2.3 退出条件废止 ⇒ **本文整体作废**，须由正式权威矩阵替换 |
| 约束 | 投影合同 `NOT_EFFECTIVE`；CQ1/CQ2/CQ3 保持 `NOT_EVALUATED`；`WAIVED_FOR_DEVELOPMENT` 不作激活依据 |

---

## 2. 演示数据回源清单（本轮实测）

| # | 资产 | 内容 | 回源 | 等级 |
|---|---|---|---|---|
| D-1 | 产品身份实例 | **13 个** `PROD-*` 产品，个体 `prod:prod_*` 类型 `gits:Product` | `specs/knowledge-architecture/instances/product/products.ttl`（sha256 `e1b6e09e57d5834a…`） | `SYSTEM_OBSERVATION` |
| D-2 | 客户主档种子 | **3 条** `customer` 记录 | `demo-bootstrap/bundle/gits/db-migration/h2/V018__customer_seed_data.sql:4-30` | `VERIFIED` |
| D-3 | 法人/集团表结构 | `legal_entity`、`group_relationship` 表**存在但零种子行** | `demo-bootstrap/bundle/gits/db-migration/h2/V003__customer_context.sql:34,45-52,115-116`；全量 `INSERT` 检索无命中 | `VERIFIED` |
| D-4 | 运营域对象清单 | `ontology_seed.json` 32 个对象名（`Account`/`Opportunity`/`Claim`…） | `scenario/seed/05_knowledge/ontology_seed.json` | `SYSTEM_OBSERVATION` |
| D-5 | 数据包基线 | 导出时间 `2026-12-03T12:51:16Z`，模式 `full`，18 类 / 1201 文件 | `demo-bootstrap/bundle/DATA_MANIFEST.md:7-14` | `VERIFIED` |

> **D-4 的口径警示**：这 32 个对象是**运营域（L3）对象**，不是 L1 公共语义类。把它们当作 L1 八类实例会直接破坏「39 OWL + 1 SKOS + 5 Schema = 45」的分口径计数。本文**明确不计入 L1**。

### 2.1 可用的 13 个产品身份实例（`ProductOffering` 暂定绑定）

| # | 产品编码 | 名称 | # | 产品编码 | 名称 |
|---|---|---|---|---|---|
| 1 | `PROD-CB-001` | 跨境人民币结算 | 8 | `PROD-FIN-003` | 订单融资 |
| 2 | `PROD-CB-002` | 内保外贷 | 9 | `PROD-IB-001` | 并购贷款 |
| 3 | `PROD-CM-001` | 现金池 | 10 | `PROD-SET-001` | 单位结算账户 |
| 4 | `PROD-CM-002` | 资金归集 | 11 | `PROD-SET-002` | 国内保理 |
| 5 | `PROD-CM-003` | 法人账户透支 | 12 | `PROD-TF-001` | 银行承兑汇票 |
| 6 | `PROD-FIN-001` | 流动资金贷款 | 13 | `PROD-TF-002` | 国内信用证 |
| 7 | `PROD-FIN-002` | 应收账款质押融资 | | | |

> 产品**关系**（`requiresProduct` / `complementsProduct` / `mutuallyExclusiveWith`）**不在本绑定内**：O-06 已把 40 处全部 `QUARANTINED_UNRESOLVED`，见 `specs/knowledge-architecture/instances/product/UNRESOLVED.json` 与 `sim/product-relations.SIM.ttl`。

### 2.2 可用的 3 条客户主档（`CustomerRole` 暂定绑定，带语义差异声明）

| `customer_id` | 名称 | 统一社会信用代码 | `group_flag` | 行业 | 关系起始 |
|---|---|---|---|---|---|
| `CUST-CORP-0001` | 华东精工装备集团有限公司 | `91330000MA27DEMO` | `TRUE` | `MANUFACTURING` | 2018-06-01 |
| `CUST-CORP-0002` | 深圳创新科技有限公司 | `91440300MA5FXXX8B` | `FALSE` | `TECHNOLOGY` | 2021-03-15 |
| `CUST-CORP-0003` | 北京绿源环保集团 | `91110000MA1FL8XX5N` | `TRUE` | `ENERGY` | 2015-09-01 |

**必须标注的三点**：① 统一社会信用代码含 `DEMO`/`XXX` 等**演示构造值，非真实工商登记**；② 这张表是「客户主档」，而 L1 `CustomerRole` 是**带时间区间的角色**（`validFrom`/`validTo` 强制），演示数据只有 `relationship_since` 单时点 ⇒ **不能直接充当 `CustomerRole` 实例**，只能作为 SIM 夹具的来源记录；③ 描述里的「集团本部及 3 家子公司」「旗下 5 家子公司」是**自然语言**，不是 `GroupMembership` 实例。

---

## 3. 八类暂定绑定表（三档，不夸大可得性）

| 术语（短名） | T-Box 定义 | SIM 具名载体（O-07 A.1） | 演示数据可得性 | 本轮暂定绑定 |
|---|---|---|---|---|
| `ProductOffering` | 见 DRAFT §2.7 | `SIM-PRODUCT-CATALOG` | **S1 可得**：13 实例 | `[SIM 暂定]` 绑定 §2.1 的 13 个 `PROD-*`，个体取自 `products.ttl` |
| `CustomerRole` | DRAFT §2.4 | `SIM-CUSTOMER-MASTER` | **S1 部分可得**：3 条主档，但缺 `validFrom`/`validTo` | `[SIM 暂定]` 仅作夹具来源；**不声称 CQ1 可评**，CQ1 保持 `NOT_EVALUATED` |
| `SourceIdentifier` | DRAFT §2.8 | 随上述载体生成（A.1 明确不另建载体） | **S1 可构造但不完整**：`authorizationBasis` 缺 | `[SIM 暂定]` 见 §4；缺任一必填 ⇒ 具名拒绝 `MISSING_SOURCE_IDENTIFIER` |
| `Party` | DRAFT §2.1 | `SIM-CUSTOMER-MASTER` | **S2 仅结构**：无独立主体实例 | 不绑定实例；登记为待 D4 |
| `Organization` | DRAFT §2.2 | `SIM-CUSTOMER-MASTER` | **S2 仅结构** | 不绑定实例；登记为待 D4 |
| `LegalEntity` | DRAFT §2.3 | `SIM-CUSTOMER-MASTER` | **S2 仅结构**：`legal_entity` 表存在但零种子行 | 不绑定实例；统一社会信用代码为演示构造值 |
| `EnterpriseGroup` | DRAFT §2.5 | `SIM-GROUP-REGISTRY` | **S2 仅结构**：无集团实体表/零种子行；`group_flag` 是布尔不是实体 | 不绑定实例；登记为待 D4 |
| `GroupMembership` | DRAFT §2.6 | `SIM-GROUP-REGISTRY` | **S2 仅结构**：`group_relationship` 表存在但零种子行，且缺 `validFrom`/`validTo`/来源 | 不绑定实例；登记为待 D4 |
| — | — | — | **S3 不可得**：A-Box Owner 正式具名、授权投影合同、freshness 实测、真实工商登记 | **本轮不填、不猜** |

**结论**：基于演示数据只能把 **8 类中的 2 类 + 1 个标识类**填到「暂定夹具」级别；其余 5 类只有表结构、零实例。这正是「没有真正业务人员」造成的缺口，**不能用 AI 判断补齐**。D4 签署的权威矩阵仍是唯一合法补充途径。

---

## 4. `SourceIdentifier` 六必填暂定取值（A.2 口径）

| 字段 | 产品侧示例 | 客户侧示例 | 状态 |
|---|---|---|---|
| `sourceSystemId` | `SIM-PRODUCT-CATALOG` | `SIM-CUSTOMER-MASTER` | 可填 |
| `sourceObjectType` | `ProductOffering` | `Customer`（演示表原名） | 可填，客户侧需 D4 裁定是否改 `CustomerRole` |
| `sourceRecordId` | `PROD-CB-001` | `CUST-CORP-0001` | 可填 |
| `sourceVersion` | `projection-config.json` 的配置版本 `1.0.0` | `V018` | 可填 |
| `observedAt` | `scenarioAsOf` | `scenarioAsOf` | 可填（**不得用机器当前时间**） |
| `authorizationBasis` | — | — | **缺**：D4 未签 ⇒ 具名拒绝 `MISSING_SOURCE_IDENTIFIER` |

> A.2 明确禁止把业务有效期 `effectiveFrom`/`effectiveTo` 塞进 `SourceIdentifier`。`relationship_since` 属业务时间，**不得**混入本标识。

**freshness（A.3，相对 `scenarioAsOf`）**：`ProductOffering` / `Party` / `CustomerRole` ≤ 24h；`Organization` / `LegalEntity` / `EnterpriseGroup` / `GroupMembership` ≤ 7d。本轮**无实测值**，因为 SIM 声明 `NOT_EFFECTIVE`、投影未启动。

---

## 5. 与既有待决项的关系（不改写、不关闭）

| 待决项 | 本文处置 |
|---|---|
| DRAFT §3 O-1（`ProductOffering` 权威物理源口径不一致） | 维持登记；SIM 绑定按设计口径（产品主数据/数据产品），**不改写基线 TTL 注释** |
| DRAFT §3 O-2（`playedBy` 未登记，计数 36 vs 37） | 维持登记；本文不引入任何新属性 |
| DRAFT §3 O-3/O-5（range/domain 放宽级别） | 维持登记；本文不判定兼容性级别 |
| DRAFT §3 O-4（range 改指 4 条 vs 5 条） | 维持登记；以机读矩阵 5+1=6 为准 |
| D2（40 处产品关系） | 维持 O-06 隔离 `QUARANTINED_UNRESOLVED`，本文只绑定 13 个**身份**，不碰关系 |
| D3（中立 IRI 根域） | 不批准根域字面量；全部 `PENDING:{NS-L1}#X` |
| D4（A-Box 权威） | 维持 `NOT_EFFECTIVE` / CQ1·CQ2 `NOT_EVALUATED`；本文不代签、不生效投影合同 |
| O-D4-2 | 沿用 O-08「B 过渡 → A 目标」；CQ1 不得 `PASS` |

---

## 6. 非声明与失效

- 本文**不是**受控定义、不是 L1 发布、不是 `DESIGN_APPROVED` / `IMPLEMENTED` / `QA_PASS` / `OWNER_ACTIVATED`，不代表公共语义 Owner 已正式任命（现仍 `interim`）。
- **不得**把演示数据、SIM 载体或暂定绑定外推为银行正式口径、生产权威或生产写回许可；`simulationOnly=true`、无生产写回。
- 与 `specs/` 冲突以 `specs/` 为准；与设计 V2.0 / 复审包冲突以后者为准；`DRAFT` 的 22 字段取值**未被本文修改**。
- 不含任何国标条款级声称或 `CONFORMANCE` 表述；R1~R9 仅作内部规则/参照对齐名义。
- **失效**：D2/D4 正式签署、SIM 声明按退出条件废止、或 Wave 1 正式契约库设立 ⇒ 本文整体作废，须由正式权威矩阵替换，不得就地改写为「已生效」。
