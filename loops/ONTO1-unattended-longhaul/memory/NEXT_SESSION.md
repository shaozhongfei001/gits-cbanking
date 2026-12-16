# ONTO1-unattended-longhaul｜Next Session Baton

| 字段 | 值 |
|---|---|
| **Updated** | `2026-12-16T14:04:45+00:00` |
| **holder** | `independent_qa` |
| **packet** | `ONTO1-unattended-longhaul` |
| **wave** | `W10`（独立智能体判定/回执完成；`status=qa_pass`，`qa_actor=independent-qa-agent`） |
| **index_basis** | `memory/INDEX_BASIS.md`：`INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2；索引未覆盖，全部回源） |
| **do_not_start** | REAL_E2E_PASS、BUSINESS_SIGNED、`specs/` 权威迁移合同源变更、冒充人类签署、`owner_activated` 解锁 |

短提示词：你是 `independent_qa` Baton holder（判定角色 `independent-qa-agent`）。依 `OWNER_OVERRIDE_20261216_SCOPE_QA` 独立复核证据链、以自身身份出具判定与回执；不冒充人类，不放宽 `qa_attest.py` 通道。

## R2 启动会话交接（2026-12-16）

- **Baton 未交接**：`holder` 仍 `tech_lead`；`STATE.json.status=blocked`，`blocked=true`，`blocking_reason` 见 `STATE.json`。下一 holder 仍是 `tech_lead`，但**在人类动作完成前不得推进 S1.5 及以后**。
- 已完成：开场纪律与索引声明（`INDEX_ABSENT`）、W0 PLAN（`memory/waves/W0-PLAN.md`）、两项 ITER 红测（`FAILURES.md` + `evidence/`）、三门禁执行与哈希证据（`EVIDENCE.json` / `memory/waves/W0-ITER.md`）、`memory/MODEL_ROUTING.md`、`memory/INDEX_BASIS.md` 回源落盘。
- **未 ACCEPT 本波**：S1.5 前置未齐，按 R2 §5 `:182,189` 停在合法状态；不记任何治理 PASS、不提升 `gate_state.current`、不代签。
- **阻塞**：T-8 数据平台方书面同意回执 `ABSENT`、已批准 ADR `ABSENT`、数据所有者授权 `ABSENT`；`ONTO1-三方评审召集规则-DRAFT.md:36,62,79` hard veto 完好。选项 B（L1 A-Box 权威迁入 KERT）仍是**目标态，非生效**。
- 下一 holder 第一件事：核验 `memory/BLOCKED.md` 本会话段所列人类动作是否已具名完成；未完成则继续停在 `blocked`，不得自行放宽判据。
- **一次性授权入口**：`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md`（A-01~A-12）。Owner 要求长程无人值守不中途打断、AI 主导设计、人类不参与细节设计；所有剩余人类动作已收敛为该一张授权页。授权回执登记后再恢复 `STATE.json` 并连续执行，清单内不再请示。
- **本会话（Owner 同意建议后）**：Owner 已采纳架构师建议组合，并预填 `memory/authorization-receipt.CANDIDATE.json`；但开工前条件核验 `evidence/W1-prestart-condition-check-20261216T025235Z.log` 判 `CONDITIONS_NOT_MET / HUMAN_GATE(T-8)`，**未开工**。下一 holder 第一件事：核验数据平台方 T-8 具名书面同意回执与授权页签名是否已落盘（回执由候选转正式）；未落盘则继续停在 `blocked`，不提问、不代签、不提升门禁；落盘后按采纳组合连续无人值守执行。
- **`OWNER_OVERRIDE_20261216` 覆盖上述待办**：Owner 邵钟飞点名决议已解除 T-8 前置（授权文档 §6 + 回执 `override_record`）；`STATE.json` 已解阻为 `in_progress`；hard veto 原文保留、非静默忽略；W1 红测→复跑绿 14/14。下一 holder 不再核验 T-8 回执，直接按采纳组合连续无人值守推进 S1.5 合同先行链；架构 Findings P1~P6（授权文档 §7）供 Owner 裁决，**不作为停工理由、不向人类提要求**。
- **W2 交接**：`memory/waves/W2-PLAN.md` / `W2-readiness-test.py` / `W2-S15-GATE-TABLE.md` / `W2-artifacts.json`，`docs/dispatch/ONTO1-S1.5-ADR候选草案-V1.0-CANDIDATE.md`、`docs/dispatch/ONTO1-S1.5-合同影响面与合同源差分-V1.0-CANDIDATE.md` 已落盘；红测 `evidence/W2-ITER-red-readiness-20261216T125514Z.log` → 复跑绿（见 `evidence/`）。下一 holder 继续 W3：按采纳组合与阶段判定表推进，仍不提问、不代签、不记 `QA_PASS`、不越 `LOOP.yaml.scope`。

- **W3/W4 交接**：`CTR-ONTO1-ABOX-001`（L1 A-Box 权威定义）、`CTR-ONTO1-LAYERS-001`（四层发布）、`CTR-ONTO1-SKOS-001`（TaskType 词表）已按 `specs/` 源 → `make generate` → `make check` 落地；四层实例、KERT 侧 `L1-ABOX-AUTHORITY.json` / `LANDING.md`、`docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md` 均为 `CANDIDATE` / `NOT_EFFECTIVE`。红测与复跑绿见 `evidence/W3-ITER-*`、`W4-ITER-*`（W4 复跑 48/48）。
- **W5 交接**：`memory/waves/W5-PLAN.md`、`W5-acceptance-test.py`、`W5-fixture-validator.py`、`W5-ACCEPTANCE-TABLE.md` 与 `specs/ontology/shapes/l1-abox-authority.shacl.ttl`、正负例夹具已落盘；`CTR-ONTO1-SHACL-001` 已注册（`turtle`、`generated=[]`、`CANDIDATE`）。红测 `evidence/W5-ITER-red-acceptance-20261216T133359Z.log`（exit 2, 11/24）→ 复跑绿 `evidence/W5-ITER-green-acceptance-20261216T133627Z.log`（exit 0, 65/65）；命令证据 `W5-generate`/`W5-check`/`W5-contract-verify`/`W5-index-gate-tests`/`W5-fixture-validator` 全部 exit 0。
- **W6 待办**：按最终目标继续推进，优先闭合 `semantic-consumption` 就绪缺口与运行时 A-Box / `SemanticQueryPort` 消费侧实现；每波仍 `PLAN → ITER 红测 → 定位 → 修复 → 复跑绿`。`W5-ACCEPTANCE-TABLE.md` 的 CQ1~CQ6 / R1~R9 共 15 项仍 `NOT_EVALUATED`，Jena `ShaclValidator` / `pyshacl` 本机不可用，不得外推为通过；`make check` 的 `gate-injection-tests` INCONCLUSIVE 不计为通过。Baton 仍 `tech_lead`，未交接；不提问、不代签、不记 `QA_PASS`、不提升 `gate_state.current`。

- **W6 交接**：`CTR-ONTO1-PROJECTION-001`（`json_schema`、归一化目标 `generated/ontology/l1-abox-projection.schema.json`）、`specs/ontology/l1-abox-projection.schema.json`、正负例夹具、`specs/ontology/instances/projection-L1-GITS.json`、`memory/waves/W6-S4-CONSUMPTION-TABLE.md`、`W6-projection-validator.py` 已落盘。红测 `evidence/W6-ITER-red-consumption-20261216T134025Z.log`（exit 2, 15/29）→ 复跑绿 `evidence/W6-ITER-green-consumption-20261216T134209Z.log`（exit 0, 77/77）；`W6-generate`/`W6-check`/`W6-contract-verify`/`W6-projection-validator` 均 exit 0。
- **W7 待办**：在 `LOOP.yaml.scope.include` 内继续候选材料（KERT 侧 L1 A-Box 权威实例候选登记、回滚预案可复现演练）；不写 `modules/` / `adapters/` / `apps/`、不改 `evidence/gk-ke-semantic-consumption/` 独立判定、不宣称投影生效。`semantic-consumption`（独立执行者 G-1）、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、`owner_activated` BLOCKED 均属人类门/独立角色，AI 不得代判。Baton 仍 `tech_lead`，未交接。

- **W7 交接**：`memory/waves/W7-PLAN.md`、`W7-rollback-rehearsal.py`、`W7-S4-REHEARSAL-TABLE.md`、`W7-s4-test.py` 已落盘；红测 `evidence/W7-ITER-red-s4-20261216T134516Z.log`（exit 2, 34/39）→ 复跑绿 `evidence/W7-ITER-green-s4-20261216T134556Z.log`（exit 0, 47/47）。演练 `evidence/W7-rollback-rehearsal-20261216T134533Z.log` 给出 `DRIFT_DETECTED=True` / `ROLLBACK_CONSISTENT=True` / `REPLAY_DETERMINISTIC=True`，`TRACE_SHA256` 在测试内独立重算一致；`W7-check` exit 0。
- **下一 holder**：scope 内可持续的候选材料已收敛；剩余最终目标动作全部属 `HUMAN_GATE` / 独立角色（投影生效登记、KERT 权威实例生效、`e2e-owner` 复核、独立 QA 具名与 `QA_PASS`、四 Owner 签署、门禁提升、`semantic-consumption` 独立判定），或位于 `LOOP.yaml.scope.include` 之外（`modules/`/`adapters/`/`apps/` 运行时装配，扩 scope 属架构治理裁决）。清单见 `memory/BLOCKED.md` 末段。**不得**由 AI 代判/代签/放宽判据；不提问，停在合法状态并如实披露。Baton 仍 `tech_lead`，未交接。

- **W8~W10 交接（角色切换后）**：`OWNER_OVERRIDE_20261216_SCOPE_QA` 落盘（授权文档 §9 + 回执 `scope_qa_override_record`），scope 扩运行时模块、独立智能体角色注册；`apps/api/src/main/java/com/gien/gits/api/config/SemanticQueryConfig.java` 装配 `SemanticQueryPort`（JUnit `Tests run: 2, Failures: 0`）；`evidence/INDEPENDENT-QA-AGENT-REPORT.md` 与 `memory/waves/W10-INDEPENDENT-AGENT-DECISION.md` 由独立智能体自身出具，`qa_attest.py` 登记 `independent_qa=pass`，`gate_state.current=DESIGN_APPROVED`（A-09 上限，`wave_unlock`/`owner_activated` 仍 BLOCKED）。10 个波次测试全量复跑绿（`evidence/W10-FINAL2-retest-*`）。
- **下一 holder 待办**：`semantic-consumption` 的独立执行者判定（G-1）、`gate-injection-tests` INCONCLUSIVE 条件消除、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、`e2e-owner` 回滚复核均为未闭合项，一律不得计为通过；投影仍 `NOT_EFFECTIVE`，不宣称选项 B 生效或生产就绪。Baton holder 仍 `independent_qa`，未交接；不提问、不代签人类、不放宽机读通道。

## 启用登记（2026-12-16，Owner 点名授权）

- 专用 Loop 已启用：`status=in_progress`、`mode=longhaul`、Baton `tech_lead`、`parallel_allowed` 已登记 13 个角色（7 个 `pilot-*` + 6 个协作角色），`dispatch_record` 指向长程无人值守提示词。
- 模型路由：`HIGH_MODEL=hy4std`、`LOW_MODEL=hy4flash`。
- 下一 holder 第一件事：按提示词 §5 的 PLAN → ITER → max_attempts 启动 S0；**不得提升 Gate、不得记 `QA_PASS`**；`HUMAN_GATE` 写 `memory/BLOCKED.md` 并停。

- **W11 交接（20261216T142148Z，角色切换后）**：显式切换 `independent-qa-agent`（判定角色）→ `adapter-engineer`（`parallel_allowed` 内实现侧角色），**Baton 未交接**，`holder` 仍 `independent_qa`。波次按 `W11-PLAN.md` 完成 PLAN → ITER 红测 → 定位 → 修复 → 复跑绿：`Onto1L1AboxShapeValidationTest.java` 5/5 绿（Jena 6.2.0 `ShaclValidator` 原生执行 `CTR-ONTO1-SHACL-001`），正负例数据图与权威夹具逐字段一致，`publication-intake` 场景 `targetNodeCount=1` 非空转，6 项变异复验以具名码检出，生产 `JenaSemanticRepositoryAdapter` 路径一致；`W11-shacl-native-test.py` 55/55 绿、`W11-check` exit 0。证据载体表 `W11-SHACL-NATIVE-TABLE.md` 如实登记**设计不合理点**：Jena 对 `sh:node` 只生成父级违规，嵌套 `ONTOLOGY_AUTHORITY_LEVEL_INVALID` 未进报告（fail-closed 具名拒绝在该场景退化），W11 按边界不改合同源。
- **下一 holder 待办**：W12 合同先行链候选（`specs/ontology/shapes/l1-abox-authority.shacl.ttl` 的嵌套具名码遮蔽修复，须先改合同源 → `make generate` → `make check` → 再改测试）；其余未闭合项不变：`semantic-consumption` NOT_MET（独立执行者 G-1）、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、`e2e-owner` 回滚复核 `NOT_EVALUATED`、投影 `NOT_EFFECTIVE`、`owner_activated` BLOCKED。一律不得计为通过；不提问、不代签人类、不放宽机读通道、不宣称生产就绪或选项 B 生效。

- **W12 交接（20261216T142756Z）**：Baton 仍 `independent_qa`（未交接，本波继续以 `parallel_allowed` 内 `adapter-engineer` 执行）。按 `W12-PLAN.md` 走**合同先行链**：红测 26/40 → 改 `specs/ontology/shapes/l1-abox-authority.shacl.ttl`（`gits:EvidenceRefShape` 补 `sh:targetClass gits:EvidenceRefTarget`）与 `specs/CONTRACT_INDEX.yaml` 的 `CTR-ONTO1-SHACL-001.note` → `make generate` / `make check`（各 2 次 exit 0）→ 才改 JUnit 常量/断言与数据图资源 → JUnit 5/5 绿 → 波次 45/45 绿。12 个波次测试全量复跑全绿（`W12-FINAL-retest-*`），无历史口径失配。修复了 W11 披露的嵌套具名码遮蔽，`ONTOLOGY_AUTHORITY_LEVEL_INVALID` 已进入报告；目标数口径 revision（1→2）见 `W12-CONTRACT-FIRST-TABLE.md`，W11 原记录保留。
- **下一 holder 待办**：`semantic-consumption` NOT_MET（独立执行者 G-1，需真实 LLM 观测；AI 不得代判/改写）、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、`e2e-owner` 回滚复核 `NOT_EVALUATED`、投影 `NOT_EFFECTIVE`、`owner_activated` BLOCKED 均未闭合。可继续在 scope 内做实现侧证据载体（如运行时 A-Box 个体/消费链），但一律不得计为通过、不提问、不代签人类、不放宽机读通道、不宣称生产就绪或选项 B 生效。

- **W13 交接（20261216T143242Z）**：Baton 仍 `independent_qa`（未交接，`adapter-engineer` 执行）。`Onto1L1AboxRuntimeLoadingTest.java` 4/4 绿，复用既有 `JenaOntologyAdapter`（内容哈希派生版本 + `ABOX_INDIVIDUAL_COUNT=2`）与 `JenaSemanticRepositoryAdapter`（W12 形状验证、负例具名码 `ONTOLOGY_AUTHORITY_LEVEL_INVALID` 可见）、fail-closed `CODE_MISSING`/`CODE_MALFORMED` 两类态；波次 37/37、`W13-check` exit 0、13 波全量复跑全绿。载体表 `W13-RUNTIME-ABOX-TABLE.md` 明确口径区分：受控候选数据图可加载/计数/验证 ≠ 生产运行时已加载，运行时 A-Box 个体仍为 0。
- **下一 holder 待办**：剩余最终目标项均为人类门 / 独立判定条件：`semantic-consumption` NOT_MET（G-1，需真实 LLM 观测且独立执行者重判）、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、投影 `NOT_EFFECTIVE`、`e2e-owner` 回滚复核 `NOT_EVALUATED`、ADR 批准 / 四 Owner 分域激活签署 / `owner_activated` 解锁。可由独立智能体角色以自身身份复核 W11~W13 证据链并出具独立判定记录（不冒充人类、不放宽 `qa_attest.py` 通道、不提升门禁），然后如实收口；一律不得计为通过、不提问、不代签人类、不宣称生产就绪或选项 B 生效。

## W14 交接（20261216T143640Z，独立复核收口）

- **角色与 Baton**：`adapter-engineer` → `independent-qa-agent`（显式切换、重确认 Loop 状态）；Baton `holder=independent_qa` 未交接。`STATE.json.status=qa_pass`、`qa_actor=independent-qa-agent`、`blocked=false`，`gate_state.current=DESIGN_APPROVED`（A-09 上限，未再提升）。
- **独立复核结论**：`evidence/W14-INDEPENDENT-REVIEW-REPORT.md` 与 `memory/waves/W14-INDEPENDENT-DECISION.md`（`AGENT_ISSUED`）判定 `INDEPENDENT_REVIEW_VERDICT=NOT_EFFECTIVE`，**目标态未生效、选项 B 未达成**。W11~W13 证据链完整（红测/复跑绿/命令证据/失败登记/红线保留），14 波最终全量复跑全绿（`W14-FINAL2-retest-*`），但均属开发侧证据载体，不构成 Gate ACCEPT 或生效声明。
- **剩余条件（人类门 / 独立角色，AI 不得代替）**：`../Leibniz-KERT/specs/ontology/PROVENANCE.md` §4 生效路径——已批准 ADR（现 `ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md` 为 `CANDIDATE`）、`CONTRACT_INDEX.yaml` 的 `authority_source` / `migration_status` 变更、独立 QA 与消费方钉值重钉、四 Owner 分域激活签署与 `owner_activated` 解锁、先解决「独立契约库」方向与 KERT「不建立第二份本体权威」冲突；`semantic-consumption` 需独立执行者（G-1）在真实 LLM 观测下重判；`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、`e2e-owner` 回滚复核 `NOT_EVALUATED` 均未闭合。
- **下一 holder 第一件事**：核验上述人类门/独立判定条件是否已具名落盘；未落盘则继续停在 `qa_pass` / `blocked=false` 合法状态，不提问、不代签、不放宽 `qa_attest.py` 通道、不提升门禁、不宣称选项 B 生效或生产就绪。索引 `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）。

## W15 交接（20261216T145953Z，建议已落盘，待 Owner 点名授权）

- **本波**：角色延续 `independent-qa-agent`（独立复核/建议），Baton `holder=independent_qa` 未交接。按 Owner「还是你提供建议，我来授权」落 `docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md`（架构 Findings P7~P12、F-01~F-08 点名授权项、最小采纳组合、授权模板、授权后 W16~W21 执行顺序草案）与 `memory/authorization-receipt.FINAL-TARGET.CANDIDATE.json`（预填、`PENDING_HUMAN_SIGNATURE`、`authorizationScope` 全 `PENDING`）；红测 19/25 → 复跑绿 46/46，`W15-check` exit 0。
- **下一 holder 第一件事**：核验 `authorization-receipt.FINAL-TARGET.CANDIDATE.json` 是否已由 Owner 点名授权并具名 `signedBy`/`signedAt`、`authorizationScope` 是否已逐项 `GRANTED`/`DEFERRED`/`DENIED`；**未落盘则继续停在 `qa_pass` / `blocked=false` 合法状态，不启动建议页 §5 的任何波次**，不提问、不代签、不放宽 `qa_attest.py` 通道、不提升门禁、不解锁 `owner_activated`、不宣称选项 B 生效或生产就绪。
- **建议的最小采纳组合**：F-01/F-02/F-03/F-04/F-05/F-07/F-08 `GRANTED`（F-07 保持 `gateCeiling=DESIGN_APPROVED` 不新设上限；F-08 取「如实披露、不计入生效判据」），F-06 由 Owner 本人签署或按 §9 方式点名覆盖为独立智能体判定记录（仍不等于人类签署页），真实 LLM 凭据/隔离资产/索引刷新/生产激活 `DEFERRED`。
- 索引 `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；未闭合项（`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE`、`e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` BLOCKED）一律不得计为通过。

## W15 交接后核验（20261216T150239Z，收工声明）

- 角色 `independent-qa-agent`，Baton `holder=independent_qa` 未交接；`STATE.json` / `ROLE_BOARD.yaml` 无状态变更（仍 W14 终态 `qa_pass` / `blocked=false` / `DESIGN_APPROVED`）。本次为核验，不是新波次、不是 Gate ACCEPT。
- 核验结果：授权回执仍 `CANDIDATE_NOT_EFFECTIVE` / `PENDING_HUMAN_SIGNATURE`，F-01~F-08 全 `PENDING`、`signedBy` / `signedAt` / `namedIndependentQA` 为 `null`，无正式回执 → **不启动 §5 W16~W21**。
- 收工检查：`make evidence-check LOOP=ONTO1-unattended-longhaul` 与 `make memory-check LOOP=ONTO1-unattended-longhaul` 均 `loop-guard: PASS`；`make index-status` RC=0（WARN F1/F2）；15 波全量复跑 `evidence/W15-FINAL-retest-summary-20261216T150239Z.log` 全绿（`EXIT_CODE=0`），见 `EVIDENCE.md` W15 交接后核验段。首次复跑命令链中断已先登记 `FAILURES.md` 20261216T150228Z 段。
- **下一 holder 第一件事不变**：核验 Owner 点名授权是否具名落盘（`signedBy` / `signedAt` 与 `authorizationScope` 逐项 `GRANTED` / `DEFERRED` / `DENIED`）；未落盘则继续停在 `qa_pass` / `blocked=false` 合法状态，不提问、不代签、不放宽 `qa_attest.py` 通道、不提升门禁、不解锁 `owner_activated`、不宣称选项 B 生效或生产就绪。若授权正式化，W15 波次「全 `PENDING`」断言需同步口径，不视作实现回归。
- 索引新鲜度 `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；未闭合项（`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE`、`e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` BLOCKED）一律不得计为通过。

## W16 交接（20261216T151120Z，Owner 点名授权已落盘）

- **授权**：Owner 原话「我同意授权，完成生效侧的全部内容」，采纳最小采纳组合，marker `OWNER_OVERRIDE_20261216_FINAL`；授权文档 §10、正式回执 `authorization-receipt.FINAL-TARGET.json`（7 项 `GRANTED`、F-06 `DEFERRED`）、ADR 点名批准登记、KERT 侧「选项 B 优先」裁决页已落盘；候选回执与全部原文 PRESERVED。
- **本波**：角色 `independent-qa-agent`，Baton `holder=independent_qa` 未交接；红测 20/32 → `make check` exit 0 → 复跑绿 46/46；`STATE.json.current_phase=w16_authorization_landed`（`qa_pass` / `blocked=false` 不变）。载体表 `W16-AUTH-LANDING-TABLE.md`。
- **下一 holder 第一件事（W17）**：按建议页 §5 走**合同先行链**——先改 `specs/CONTRACT_INDEX.yaml` 的 `authority_source` 与四条 `migration_status`（沿用既有词表 `superseded_by_kert`，见 `ADR-0018:127`，不新造状态字符串）→ `make generate` → `make check` → `make contract-verify`；同步 `W2-artifacts.json.artifact_revisions` 与历史波次「四条 `pending_kert_landing`」断言口径（口径同步不视作实现回归），`generated/` 只经 make。每波 PLAN → ITER 红测 → 修复 → 复跑绿 → 证据 → 收工，无 ITER 红测不得 ACCEPT。
- **红线不变**：不代填人类签名字段、不冒充人类/委员会/四 Owner、不放宽 `qa_attest.py`、不提升 `gate_state.current` 超 `DESIGN_APPROVED`、不解锁 `owner_activated`（F-06 `DEFERRED`）、不启用隔离资产、不手改 `generated/`、不宣称生产就绪；`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律如实披露、不计为通过。索引 `INDEX_ABSENT`。

## W17 交接（20261216T151517Z，合同先行链完成）

- **本波**：合同源先改 → `make generate` → `make check` → `make contract-verify`（三条命令证据均 exit 0）；4 条 `authority_source` 改指 KERT 同内容副本、4 条 `migration_status` → 既有 `superseded_by_kert`（`ADR-0018:127`）；ABOX note 与 `generated/contract-catalog.json` 同步；15 个历史波次口径同步 + 15 条 W17 revision 登记；红测 22/34 → 复跑绿 34/34，17 波全绿。`STATE.json.current_phase=w17_contract_chain_complete`（`qa_pass` / `blocked=false` 不变，Baton `independent_qa` 未交接）。
- **下一 holder 第一件事（W18）**：把 W7 `SIMULATION_ONLY` 的回滚演练升级为**可执行双侧钉值一致性门禁**——校验 `versionIRI` + `contentHash` 与 `EndpointBinding` / `ConsumerBinding` 双侧一致、正/负例与变异复验具名检出、回滚预案可复现复核；仍不连真实端点、不改 `evidence/gk-ke-semantic-consumption/` 独立判定载体。每波 PLAN → ITER 红测 → 定位 → 修复 → 复跑绿 → 证据 → 收工，无 ITER 红测不得 ACCEPT。
- **红线不变**：F-03 工程动作不等于权威迁入生效；不代填 `signedBy` / `attendees[].name` / `namedIndependentQA`、不冒充人类/委员会/四 Owner、不放宽 `qa_attest.py`、不提升 `gate_state.current` 超 `DESIGN_APPROVED`、不解锁 `owner_activated`（F-06 `DEFERRED`）、不启用隔离资产、不手改 `generated/`、不宣称生产就绪；未闭合项一律如实披露、不计为通过；索引 `INDEX_ABSENT`。

## W18 交接（20261216T151822Z，双侧钉值门禁完成）

- **本波**：`W18-dual-pin-gate.py` 可执行门禁（10 类具名码、正例 `FINDINGS=[]`、10 项变异全检出、重放确定/回滚一致/无端点调用）与 `make check` 证据均 exit 0；红测 16/26 → 复跑绿 30/30（首次 29/30 措辞口径已登记并修）；载体表 `W18-DUAL-PIN-TABLE.md`；`STATE.json.current_phase=w18_dual_pin_gate_complete`，`qa_pass` / `blocked=false` 不变，Baton `independent_qa` 未交接。
- **下一 holder 第一件事（W19）**：由点名独立智能体角色（沿用 §9 口径，以自身身份）出具 `AGENT_ISSUED` 判定记录：CQ1~CQ6 / R1~R9 共 15 项、G-1 对 `semantic-consumption` 的口径、F-08 对 `INCONCLUSIVE`/`NOT_MET` 的如实披露处置、`e2e-owner` 对回滚预案的独立复核；不得改写 `evidence/gk-ke-semantic-consumption/observations.json`，不得冒充人类/委员会/四 Owner，不得把 `NOT_MET`/`INCONCLUSIVE` 刷成 PASS。随后 W20 生效登记、W21 门禁上限处理与全量收口。每波 PLAN → ITER 红测 → 定位 → 修复 → 复跑绿 → 证据 → 收工，无 ITER 红测不得 ACCEPT。
- **红线不变**：不代填人类签名字段、不冒充人类/委员会/四 Owner、不放宽 `qa_attest.py`、不提升 `gate_state.current` 超 `DESIGN_APPROVED`、不解锁 `owner_activated`（F-06 `DEFERRED`）、不启用隔离资产、不手改 `generated/`、不宣称生产就绪；未闭合项一律如实披露、不计为通过；索引 `INDEX_ABSENT`。

## W19 交接（20261216T152115Z，独立判定完成）

- **本波**：`AGENT_ISSUED` 报告与判定记录，15 项 `NOT_EVALUATED` ⇒ `NO_S5_ACCEPTANCE`；`NOT_MET`/`INCONCLUSIVE` 按 F-08 如实披露、不计入生效判据；`e2e-owner` 回滚复核为独立智能体判定（受控夹具内可复现）。红测 17/24 → 复跑绿 35/35，`W19-check` exit 0；`STATE.json.current_phase=w19_independent_judgement_complete`，`qa_pass` / `blocked=false` 不变，Baton `independent_qa` 未交接。
- **下一 holder 第一件事（W20）**：按 F-04 点名范围做投影 / KERT 权威实例**生效登记**与消费方钉值重钉。注意 `specs/ontology/l1-abox-projection.schema.json` 的 `additionalProperties=false` 与 `status` 仅 `CANDIDATE`（`W6-S4-CONSUMPTION-TABLE.md` §4）：**不得**在合同实例里发明 `effective` 字段或新状态词汇；生效登记写入独立登记载体（落盘覆盖、原文 PRESERVED），并用 W18 门禁钉值复现做机读核验。随后 W21 门禁上限处理与全量收口。每波 PLAN → ITER 红测 → 定位 → 修复 → 复跑绿 → 证据 → 收工，无 ITER 红测不得 ACCEPT。
- **红线不变**：不代填人类签名字段、不冒充人类/委员会/四 Owner、不记 `QA_PASS`、不放宽 `qa_attest.py`、不提升 `gate_state.current` 超 `DESIGN_APPROVED`、不解锁 `owner_activated`（F-06 `DEFERRED`）、不启用隔离资产、不手改 `generated/`、不宣称生产就绪；未闭合项一律如实披露、不计为通过；索引 `INDEX_ABSENT`。

## W20/W21 交接（20261216T152805Z，生效侧收口）

- **W20**：按 F-04 完成投影 / KERT 权威实例 `EFFECTIVE_WITHIN_AUTHORIZED_SCOPE` 登记与消费方钉值重钉（`EFFECTIVITY_VERIFY=PASS`），登记载体为 `W20-EFFECTIVITY-REGISTRY.json` / `W20-EFFECTIVITY-REGISTRATION.md` / KERT `LANDING.md` W20 段；合同实例不改 `status=CANDIDATE`、不发明 `effective` 字段；红测 20/31 → 绿 40/40。
- **W21**：F-06 `DEFERRED` 边界与 F-07 上限收口登记、`AGENT_ISSUED` 最终独立复核、20 波最终全量复跑全绿、`W21-check` exit 0；红测 21/31 → 绿 39/39。`STATE.json.current_phase=w21_closure_complete`、`ROLE_BOARD.yaml.baton.wave=W21`，Baton `holder=independent_qa` **未交接**。
- **最终结论**：`FINAL_REVIEW_VERDICT=EFFECTIVITY_REGISTERED_WITHIN_AUTHORIZED_SCOPE_ACTIVATION_DEFERRED` —— 授权范围内生效侧全部内容已落盘，但四 Owner 分域激活签署与 `owner_activated` 解锁未授权（F-06 `DEFERRED`），不构成生产激活或完整治理生效声明；停在 `qa_pass` / `blocked=false` 合法状态。
- **下一 holder 第一件事**：核验 F-06 是否由 Owner 本人签署页 14 或明确按 §9 方式点名覆盖为独立智能体判定记录（仍不等于人类签署页），并核验四席独立具名 / V1~V9 ACCEPTED / `NOT_MET`/`INCONCLUSIVE` 处置；未落盘则继续停在本合法状态，不提问、不代签、不放宽 `qa_attest.py`、不提升门禁、不解锁 `owner_activated`、不宣称生产就绪。索引 `INDEX_ABSENT`；未闭合项一律如实披露、不计为通过。

## W22 交接（20261216T153702Z，F-06 方案建议已落盘，待 Owner 点名授权）

- **本波**：角色延续 `independent-qa-agent`（独立复核/建议），Baton `holder=independent_qa` 未交接。按 Owner「还是你提方案建议我授权」落 `docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md`（F-06 作用=控制面/治理激活；路线 ① 人类签署页 14 / ② §9 点名覆盖为 `AGENT_ISSUED` 判定记录且**不等于人类签署页** / ③ 继续 `DEFERRED`；最小采纳组合、7 项逐项点名模板、授权模板、不接受的授权形式）与 `memory/authorization-receipt.F-06.CANDIDATE.json`（预填、`PENDING_HUMAN_SIGNATURE`、3 项路线与 7 项 `waveUnlockNaming` 全 `PENDING`）；红测 25/31 → 复跑绿 57/57，`W22-check` exit 0。`STATE.json` / `ROLE_BOARD.yaml` 无状态变更（仍 `qa_pass` / `w21_closure_complete` / `wave=W21`），本波不是 Gate ACCEPT。
- **下一 holder 第一件事**：核验 `authorization-receipt.F-06.CANDIDATE.json` 是否已由 Owner 点名授权并具名 `signedBy` / `signedAt`、`authorizationScope` 与 `waveUnlockNaming` 是否已逐项点名；**未落盘则继续停在 `qa_pass` / `blocked=false` 合法状态，不启动建议页 §7 的任何步骤**，不提问、不代签、不放宽 `qa_attest.py` 通道、不提升门禁、不解锁 `owner_activated` / `wave_unlock`、不宣称生产激活或生产就绪。若授权正式化，W22 波次「全 `PENDING`」断言需同步口径，不视作实现回归。
- **授权前需 Owner 核对的状态不清项**：KERT D4 四席独立具名 + 有效签署页 14 + V1~V9 ACCEPTED（复审决议 `:133` 写「受理判定未执行」，受理判定表 `:10,26,46` 写「综合 `ACCEPTED`（受理判定）」）+ `NOT_MET`/`INCONCLUSIVE` 处置；AI 不代判、不外推为满足。
- 索引 `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；未闭合项（`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED` + `NO_S5_ACCEPTANCE`、运行时 A-Box 个体 0、人类 `e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` BLOCKED、生产就绪 `NO`）一律不得计为通过。`hard veto` 三行与 `agent_must_not` 五条原文 PRESERVED。

## W23 交接（20261216T154320Z，路线 ① 已点名、解锁前置未齐；停在合法状态）

- **本波**：角色延续 `independent-qa-agent`，Baton `holder=independent_qa` 未交接。Owner 会话点名 `OWNER_OVERRIDE_20261216_F06` 采纳路线 ① 并要求按建议页 §7 执行；开工核验后落 `docs/dispatch/ONTO1-F-06-Owner点名授权落盘登记-V1.0.md`（授权原文逐字 PRESERVED，含 `＿＿＿＿＿`）、`evidence/W23-F06-UNLOCK-GAP-REVIEW.md`（`AGENT_ISSUED`，`UNLOCK_NOT_EXECUTED`）、候选回执 `ownerNamedAuthorization` 字段；红测 32/39 → 复跑绿 49/49，`W23-check` exit 0。`STATE.json` / `ROLE_BOARD.yaml` 无状态变更，本波不是 Gate ACCEPT。
- **下一 holder 第一件事**：核验 ① `authorization-receipt.F-06.CANDIDATE.json.waveUnlockNaming` 的 7 项是否已由 Owner 逐项点名（当前全 `PENDING`、授权原文留 `＿＿＿＿＿`）；② 四席独立具名的书面意见与有效签署页 14 是否具名落盘（现归档件为 `OWNER_REVIEW` 四席同一自然人、`PASS_WITH_REQUIRED_CHANGES` 条件未关）；③ V1~V9 逐项核对与 `NOT_MET`/`INCONCLUSIVE` 处置是否已「另行列明」；④ `signedBy` / `signedAt` 是否由 Owner 本人填写。**四项未落盘则继续停在 `qa_pass` / `blocked=false` 合法状态，不回执正式化、不改 `wave_unlock` 状态位、不解锁 `owner_activated`**；不提问、不代签、不冒充、不放宽 `qa_attest.py`、不提升门禁、不宣称生产激活或生产就绪。若后续正式点名齐备，W22/W23 波次「全 `PENDING`」「不解锁」断言需同步口径（相位/口径同步不视作实现回归），并按建议页 §7 步骤 3~5 逐波 ITER 红测 + 复跑绿 + 证据齐后 ACCEPT。
- 索引 `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；`hard veto` 三行、`agent_must_not` 五条、授权文档哈希 `c091ed3b…4e`、`LOOP.yaml` 哈希 `677477330c…`、冻结包 14 `df2933d1e…` 原文 PRESERVED；未闭合项与 `NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律不得计为通过。

## W24 交接（20261216T155106Z，二次点名授权已登记；解锁仍不执行）

- **本波**：角色延续 `independent-qa-agent`，Baton `holder=independent_qa` 未交接。Owner 二次点名「让解锁继续执行，落盘你提到的四项，signedBy / signedAt 我授权填写」⇒ `OWNER_OVERRIDE_20261216_F06_FILL`；落 `docs/dispatch/ONTO1-F-06-Owner二次点名授权落盘登记-V1.0.md`、`memory/authorization-receipt.F-06.json`（正式授权回执，`signedBy=邵钟飞` / `signedAt=2026-12-16` 机械誊写标注 `OWNER_REVIEW`）、`evidence/W24-F06-V1-V9-ITEMIZED-REVIEW.md`（`AGENT_ISSUED` 逐项核对）；红测 25/32 → 复跑绿 47/47，`W24-check` exit 0。`STATE.json` / `ROLE_BOARD.yaml` 无状态变更，本波不是 Gate ACCEPT、不是解锁。
- **下一 holder 第一件事**：核验 `authorization-receipt.F-06.json.blockingMissing` 四项是否已被具名落盘：① 建议页 §5 的 7 项 `wave_unlock` 逐项点名取值（仍全 `PENDING`，首次授权原文留 `＿＿＿＿＿`）；② 四席独立具名书面意见与有效签署页 14（`attendees[].name` 仍 `null`，现归档件 `OWNER_REVIEW` 四席同一自然人、`PASS_WITH_REQUIRED_CHANGES` 条件未关）；③ V1~V9 `ACCEPTED` 的人类/独立受理判定（W24 仅 `AGENT_ISSUED` 逐项核对）；④ `NOT_MET`/`INCONCLUSIVE` 具体处置的责任方/窗口点名。**四项未落盘则继续停在 `qa_pass` / `blocked=false` 合法状态**，不改 `wave_unlock` 状态位、不解锁 `owner_activated`；不提问、不代签、不冒充、不放宽 `qa_attest.py`、不提升门禁、不宣称生产激活或生产就绪。若后续正式点名齐备，W22/W23/W24 波次的「全 `PENDING`」「不解锁」「候选回执签名字段为空」断言需同步口径（口径同步不视作实现回归），再按建议页 §7 步骤 3~5 逐波 ITER 红测 + 复跑绿 + 证据齐后 ACCEPT。
- 索引 `INDEX_ABSENT`；`FINAL-TARGET` 正式回执 F-06 仍 `DEFERRED` / `signedBy=null`、F-06 候选回执全 `PENDING` / 签名字段空、`attendees[].name` / `namedIndependentQA` 仍 `null`、6 项 `wave_unlock` `BLOCKED`、`gateCeiling=DESIGN_APPROVED`；hard veto 三行与 `agent_must_not` 五条原文 PRESERVED；未闭合项与 `NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律不得计为通过。
