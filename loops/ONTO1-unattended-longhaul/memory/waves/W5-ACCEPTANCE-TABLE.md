# W5｜CQ / R1~R9 验收判定表（候选 Proposal，非验收结论）

> 依据：R2 §3 `:145` 与 `W2-S15-GATE-TABLE.md:12`（S5 判定角色为独立 QA，仅独立角色可记验收签署）；`docs/review/ARCH-ONTO-2026-001-rereview-package/08-CQ语义验收矩阵.md`；`docs/architecture/ONTO1-L1-建模规则R1-R9修订版-DRAFT.md` §1。
> **冻结判据按编号原义判定**；演练器自创编号一律 `NOT_EVALUATED`。本表由开发侧（tech_lead）建立证据载体，**不代替独立 QA 判定**，不提升 `gate_state.current`、不作任何签署类结论。
> 口径：`NOT_EVALUATED` / `WAIVED_FOR_DEVELOPMENT` **不得当通过**；INCONCLUSIVE ≠ 通过，INCONCLUSIVE 表示当前环境不具备验证条件，**不计为通过**、不得在汇报中计为通过。

## 1. CQ1~CQ6 语义验收矩阵判定（08 号矩阵原义）

| 编号 | 冻结判据（回源） | 本波证据 | 判定 |
|---|---|---|---|
| CQ1 | 身份与来源：法人经 `SourceIdentifier` 关联 `CustomerRole`，负例缺 `SourceIdentifier` 具名拒绝 `MISSING_SOURCE_IDENTIFIER`（08 号 §CQ1） | 无 L1 图投影查询、无 SPARQL/夹具执行日志 | `NOT_EVALUATED` |
| CQ2 | 关系有效期：`GroupMembership` 业务日有效性与来源，过期不得返回有效（08 号 §CQ2） | 无有效期查询实现与变异复验日志 | `NOT_EVALUATED` |
| CQ3 | 产品卡引用：`describesProduct` 有效版本 / 悬空引用 `DANGLING_PRODUCT_REF`；D2 未决期间该关系场景按 06 号 §4 保持未判定（08 号 §CQ3） | 无产品卡投影与悬空引用夹具 | `NOT_EVALUATED` |
| CQ4 | 版本可重放：重算 `planHash` 并核对版本子块，缺 ontology 字段拒绝 `PLAN_VERSION_INCOMPLETE`（08 号 §CQ4） | 无 ActivationPlan 重算脚本执行日志 | `NOT_EVALUATED` |
| CQ5 | 能力可见/可执行四态原因码 `NOT_PUBLISHED`/`NO_ENDPOINT`/`UNAUTHORIZED`/`VERSION_INCOMPATIBLE`（08 号 §CQ5） | 无注册中心/API 查询与变异复验 | `NOT_EVALUATED` |
| CQ6 | 动作与回执：确认人、回执、planHash 复算；无 `HumanConfirmation` 具名失败 `ACTION_WITHOUT_CONFIRMATION`（08 号 §CQ6） | 无动作/回执链路执行日志 | `NOT_EVALUATED` |

## 2. R1~R9 建模规则判定（R1~R9 修订版 §1 原义）

| 编号 | 冻结判据（回源） | 本波证据 | 判定 |
|---|---|---|---|
| R1 | 命名空间与 IRI 唯一性白名单、`PENDING:` 占位纪律、前缀碰撞与动态 IRI 禁止 | 无 `namespaces.json` 白名单检查日志 | `NOT_EVALUATED` |
| R2 | 本体头 `owl:versionIRI`/`dcterms:hasVersion`/`rdfs:label`/`rdfs:comment` 齐备率 100%；R2.1 非 OWL 载体等效字段对照表 | 无头三元组齐备率统计、等效字段对照表未出具 | `NOT_EVALUATED` |
| R3 | Turtle 权威序列化、JSON-LD 导出成功、导出物哈希入 `PROVENANCE.json` 且禁手改 | 本机 `rdflib` 可解析形状源，但无 `make export-jsonld` 与钉值日志 | `NOT_EVALUATED` |
| R4 | Shape 由验证场景决定；场景清单 + 覆盖矩阵入 `REFERENCE-ALIGNMENT.md` 附录；空转（实际目标数=0）不得给绿；Shape 由生成链产出禁手改 | 本表 §3 给出候选场景清单与覆盖矩阵（开发侧载体），无 `REFERENCE-ALIGNMENT.md` 附录、无空转计数执行日志 | `NOT_EVALUATED` |
| R5 | 值域与状态词汇封闭；`UNKNOWN` 禁伪造值、`CONFLICT` 须引用冲突案 | 合同源有枚举，但无值域门禁执行日志 | `NOT_EVALUATED` |
| R6 | 来源标识与证据回链必填、fail-closed 具名拒绝 | `W5-fixture-validator.py` 仅对 JSON Schema 正反例留证，非 R6 全量门禁 | `NOT_EVALUATED` |
| R7 | 兼容级别与 major/minor/patch 变更判定 | 无 `07-兼容性矩阵` 执行日志 | `NOT_EVALUATED` |
| R8 | 版本跃迁与状态模型一致性 | 无 `06-验证状态模型与状态跃迁表` 执行日志 | `NOT_EVALUATED` |
| R9 | 变异复验：每个判据注入已知故障要求判 FAIL | 本波仅对 `jsonschema` 夹具做正负例；无 R1~R9 / 六 CQ 的变异矩阵执行日志 | `NOT_EVALUATED` |

## 3. SHACL 验证场景清单与覆盖矩阵（R4 的候选处置，开发侧载体）

| 场景 | 意图 | 目标形状 | 约束来源 | 目标数 | 判定 |
|---|---|---|---|---|---|
| 发布前摄取（publication-intake） | 拦截权威/承载仓混同、六必填缺项、自造字段、状态词汇越界 | `gits:L1AboxAuthorityPublicationShape`（+ `SourceIdentifierShape` / `EvidenceRefShape` / `ProjectionShape`） | `specs/ontology/l1-abox-authority.schema.json` 的 `required` / `additionalProperties:false` / `enum` / `format`；`CTR-ONTO1-ABOX-001.note` | 无 Jena 生产实例，目标数未采集 | `NOT_EVALUATED` |

- 形状源：`specs/ontology/shapes/l1-abox-authority.shacl.ttl`；注册：`CTR-ONTO1-SHACL-001`（`kind=turtle`、`generated=[]`、`status=CANDIDATE`）。
- 本机 `.venv` 内 `rdflib=True`、`pyshacl=False`，故 **Jena `ShaclValidator` 正反例未执行**：`sh:disjoint`（权威实体≠承载仓）等 SHACL 原生约束属 `NOT_EVALUATED`，不得由 JSON Schema 的正负例结果外推为 SHACL 通过。
- R4 的「实际目标数=0 不得给绿」适用：目标数未采集 ⇒ 本场景保持 `NOT_EVALUATED`，不写 `DESIGN_ONLY` 豁免、不写豁免放行。

## 4. 本波可判定证据（开发侧自检，不充当 CQ/R 验收判定）

| 对象 | 命令 / 证据 | 可判定结论 |
|---|---|---|
| 合同先行链 | `make generate` / `make check`；`evidence/W5-generate-*.log`、`W5-check-*.log` | 归一化制品哈希一致，`generated/` 只经 make |
| 合同合规 | `make contract-verify`；`evidence/W5-contract-verify-*.log` | 权威源/生成目标存在且 JSON/Turtle 语法有效 |
| 索引门禁变异复验 | `make index-gate-tests`；`evidence/W5-index-gate-tests-*.log` | 索引门禁断言非空转（注入故障被拦、恢复后通过） |
| 正负例夹具 | `W5-fixture-validator.py`；`evidence/W5-fixture-validator-*.log` | 正例 0 错、负例 >0 错：仅证明 `generated/ontology/l1-abox-authority.schema.json` 的 JSON Schema 门禁有牙齿 |

## 5. 就绪度与无法判定披露（不得计为通过）

- `make check` 输出 `gk-ke-semantic-consumption: NOT_MET` / `READINESS NOT MET: ['semantic-consumption']`：`semantic-consumption` 就绪缺口未闭合，按 `scripts/run_gates.py` 口径不计入该门禁失败，也不得计为通过。
- `make check` 输出 `INCONCLUSIVE: ['gate-injection-tests']`：gate-injection-tests 无法判定（当前环境不具备验证条件），**不计为通过**；本波 `make index-gate-tests` 的独立执行只证明该脚本本身非空转，不消除 `make check` 内的 INCONCLUSIVE 口径。
- `NOT_EVALUATED` / `INCONCLUSIVE` / `WAIVED_FOR_DEVELOPMENT` 一律不得当通过；CQ/R 15 项判定全部未评价，不得据此宣称 S5 验收通过。

## 6. 非声明

本表不新增状态词汇、不改合同 SSOT、不改治理判据、不代签、不作独立 QA 签署、不提升 `gate_state.current`、不宣称选项 B 已生效、不把候选资产单人提升为 ACTIVE；冻结包内编号以 08 号矩阵与 R1~R9 修订版为准，演练器自创编号不进入本表判定列。
