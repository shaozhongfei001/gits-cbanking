# W19｜独立判定报告（AGENT_ISSUED）

| 项 | 值 |
|---|---|
| 出具身份 | `AGENT_ISSUED` · `independent-qa-agent`（独立智能体会话，与 `implementation_actor=tech_lead` 不同；授权文档 §9 口径） |
| 授权 | `OWNER_OVERRIDE_20261216_FINAL` / F-05 `GRANTED`（独立判定条件式授权）、F-08 `GRANTED`（判据处置）、F-12 沿用 W10 `AGENT_ISSUED` 回执 |
| 日期 / Loop | 2026-12-16 · `ONTO1-unattended-longhaul` |
| 判定对象 | CQ1~CQ6 / R1~R9 共 15 项冻结判据、`semantic-consumption`(G-1)、`gate-injection-tests`、`e2e-owner` 回滚预案复核 |
| 结论 | `INDEPENDENT_JUDGEMENT_VERDICT=NO_S5_ACCEPTANCE`；15 项均 `NOT_EVALUATED`，不得计为通过 |
| 索引新鲜度 | `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；结论全部回源 `文件:行` |

> 本报告以**独立智能体自身角色身份**出具：**不冒充**人类、架构**委员会**或**四 Owner**，不填 `signedBy` / `attendees[].name` / `namedIndependentQA`，不记 `QA_PASS`、不记 `ARCHITECTURE_COMMITTEE_APPROVED`，不放宽 `scripts/qa_attest.py:20-56` 通道、不重复写 `EVIDENCE.json.independent_qa`。

## 1. 判定口径

- 冻结判据按 `W5-ACCEPTANCE-TABLE.md` 的编号原义判定，回源 `docs/review/ARCH-ONTO-2026-001-rereview-package/08-CQ语义验收矩阵.md` 与 `docs/architecture/ONTO1-L1-建模规则R1-R9修订版-DRAFT.md` §1；不改表内冻结判据与判定列。
- `NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_MET` / `WAIVED_FOR_DEVELOPMENT` **不得**当通过；开发侧证据载体不得外推为验收通过。F-08 只授权把 `INCONCLUSIVE` / `NOT_MET` **如实披露、不计入生效判据**，不授权把 `NOT_EVALUATED` 改写成通过。
- 判定只依据已落盘证据（W11~W18）；缺证据即写明缺口并保持 `NOT_EVALUATED`。

## 2. CQ1~CQ6 / R1~R9 逐项判定矩阵（15 项）

| 编号 | 冻结判据（回源） | 可用证据 | 判定 | 缺口 |
|---|---|---|---|---|
| CQ1 | 法人经 `SourceIdentifier` 关联 `CustomerRole`，缺项具名拒绝 `MISSING_SOURCE_IDENTIFIER`（08 号 §CQ1） | W12/W13 形状与候选数据图验证 | `NOT_EVALUATED` | 无 L1 图投影查询、无 SPARQL/夹具执行日志 |
| CQ2 | `GroupMembership` 业务日有效性与来源，过期不得返回有效（§CQ2） | 无 | `NOT_EVALUATED` | 无有效期查询实现与变异复验日志 |
| CQ3 | `describesProduct` 有效版本 / 悬空引用 `DANGLING_PRODUCT_REF`；D2 未决期间保持未判定（§CQ3） | 无 | `NOT_EVALUATED` | 无产品卡投影与悬空引用夹具 |
| CQ4 | 重算 `planHash` 与版本子块，缺 ontology 字段拒绝 `PLAN_VERSION_INCOMPLETE`（§CQ4） | 无 | `NOT_EVALUATED` | 无 ActivationPlan 重算脚本执行日志 |
| CQ5 | 能力四态原因码 `NOT_PUBLISHED`/`NO_ENDPOINT`/`UNAUTHORIZED`/`VERSION_INCOMPATIBLE`（§CQ5） | 无 | `NOT_EVALUATED` | 无注册中心/API 查询与变异复验 |
| CQ6 | 确认人、回执、planHash 复算；无 `HumanConfirmation` 具名失败 `ACTION_WITHOUT_CONFIRMATION`（§CQ6） | 无 | `NOT_EVALUATED` | 无动作/回执链路执行日志 |
| R1 | 命名空间/IRI 唯一性白名单、`PENDING:` 占位纪律、前缀碰撞与动态 IRI 禁止 | 无 | `NOT_EVALUATED` | 无 `namespaces.json` 白名单检查日志 |
| R2 | 本体头 `owl:versionIRI`/`dcterms:hasVersion`/`rdfs:label`/`rdfs:comment` 齐备率 100%；R2.1 等效字段对照表 | 无 | `NOT_EVALUATED` | 无头三元组齐备率统计、等效字段对照表未出具 |
| R3 | Turtle 权威序列化、JSON-LD 导出成功、导出物哈希入 `PROVENANCE.json` 且禁手改 | 无 | `NOT_EVALUATED` | 无 `make export-jsonld` 与钉值日志 |
| R4 | Shape 由验证场景决定；场景清单 + 覆盖矩阵入 `REFERENCE-ALIGNMENT.md` 附录；空转不得给绿；Shape 由生成链产出禁手改 | W11 Jena `ShaclValidator` 原生执行、正负例、6 项变异复验；W12 合同先行链使嵌套具名码进入报告、`targetNodeCount=2`；W13 运行时加载/计数/形状验证链 | `NOT_EVALUATED` | `REFERENCE-ALIGNMENT.md` 附录与全量覆盖矩阵未出具；已有证据仅为开发侧载体，不得外推为 R4 通过 |
| R5 | 值域与状态词汇封闭；`UNKNOWN` 禁伪造值、`CONFLICT` 须引用冲突案 | W12/W13 形状验证覆盖部分枚举 | `NOT_EVALUATED` | 无 R5 值域门禁执行日志 |
| R6 | 来源标识与证据回链必填、fail-closed 具名拒绝 | W12 使 `ONTOLOGY_AUTHORITY_LEVEL_INVALID` 进入顶层报告；W13 fail-closed `CODE_MISSING`/`CODE_MALFORMED` | `NOT_EVALUATED` | 非 R6 全量门禁，无独立执行日志 |
| R7 | 兼容级别与 major/minor/patch 变更判定 | 无 | `NOT_EVALUATED` | 无 `07-兼容性矩阵` 执行日志 |
| R8 | 版本跃迁与状态模型一致性 | 无 | `NOT_EVALUATED` | 无 `06-验证状态模型与状态跃迁表` 执行日志 |
| R9 | 变异复验：每个判据注入已知故障要求判 FAIL | W18 门禁 10 类具名码变异复验、W11 6 项变异复验 | `NOT_EVALUATED` | 未覆盖 R1~R9 / 六 CQ 的**逐判据**变异矩阵 |

逐项核对结果：`15/15 NOT_EVALUATED`，无一项具备可判 `PASS` 的冻结判据执行证据 ⇒ `NO_S5_ACCEPTANCE`。

## 3. G-1 与 F-08 判据处置（如实披露、不计入生效判据）

| 判据 | 现状 | 独立判定 | 依据 |
|---|---|---|---|
| `semantic-consumption` | `NOT_MET` | **保持 `NOT_MET`**；历史真实 LLM 观测的独立判定，本机无 `KERT_LLM_BASE_URL`/`KEY`/`MODEL`，无法在无人值守下重判；按 F-08 如实披露、**不计入生效判据**，不刷成 PASS、不改写独立判定载体 | `scripts/gk_ke_semantic_consumption.py:105-112,264-287`；`evidence/gk-ke-semantic-consumption/observations.json`（sha256 `af32e44b…` 未变）；`make check` `READINESS NOT MET: ['semantic-consumption']` |
| `gate-injection-tests` | `INCONCLUSIVE` | **保持 `INCONCLUSIVE`**；Coverage incomplete 导致无法判定，属结构性已知不可解锁项；按 F-08 如实披露、**不计入生效判据**，不改判定载体、不得在汇报中计为通过 | `scripts/gate_injection_tests.py:799-813`；`docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md` P7 |

## 4. e2e-owner 回滚预案复核（独立智能体以自身身份）

- 复核对象：`W18-dual-pin-gate.py` 的可执行门禁证据（`W18-dual-pin-gate-*.log`：`FINDINGS=[]`、10 项变异 `DETECTED=True`、`REPLAY_DETERMINISTIC=True`、`ROLLBACK_CONSISTENT=True`、`NO_ENDPOINT_CALLS=True`、`TRACE_SHA256=a2715a38…`）与 `W7-rollback-rehearsal.py` 演练轨迹、`W7-S4-REHEARSAL-TABLE.md` 判据对照。
- 结论：`E2E_OWNER_ROLLBACK_REVIEW=AGENT_ISSUED_REPRODUCIBLE_WITHIN_CONTROLLED_FIXTURE` —— **受控夹具内回滚预案可复现**，双侧钉值一致性具备跨仓机读门禁（P10 处置成立）。
- 边界：复核为 `AGENT_ISSUED` 独立智能体判定记录，**不等于**人类 `e2e-owner` 签署页、**不等于** S4 消费切换已生效；不连真实端点、不产生业务副作用。

## 5. 不变式核验与结论

| 不变式 | 结果 |
|---|---|
| `scripts/qa_attest.py` sha256 `377dc1f2…` | 未变；本波未重跑该通道、未重复写 `EVIDENCE.json.independent_qa` |
| `EVIDENCE.json.independent_qa=pass`（`independent-qa-agent`） | 未被改写 |
| `evidence/gk-ke-semantic-consumption/observations.json` sha256 `af32e44b…` | 未被改写 |
| hard veto 三行、`agent_must_not` 五条、`forbidden_now` 八条、`role_holders` | 原文 PRESERVED |
| `gate_state.current=DESIGN_APPROVED`（A-09 上限）、`owner_activated`/`wave_unlock` BLOCKED | 未变 |
| `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA` | 仍 `null` |
| 五合同、W17 四条 `superseded_by_kert`、形状/manifest/T-Box 哈希 | 未变 |

结论：`INDEPENDENT_JUDGEMENT_VERDICT=NO_S5_ACCEPTANCE`；`NO_S5_ACCEPTANCE` 不等于「授权生效侧禁止登记」——F-04 的投影/权威实例生效登记是另一条点名范围（W20），F-08 已点名把 `INCONCLUSIVE`/`NOT_MET` 排除出生效判据；但 15 项 `NOT_EVALUATED`、`owner_activated` BLOCKED、生产就绪 `NO`、索引 `INDEX_ABSENT` 一律**不得**计为通过，不宣称 S5 验收通过、不宣称生产就绪。
