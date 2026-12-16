# ONTO1-unattended-longhaul｜Evidence index

机器可判定的唯一证据板为 `EVIDENCE.json`。本文件只提供人类导航，不复制状态。

- 命令日志：`evidence/`
- 失败记录：`FAILURES.md`
- 波次迭代：`memory/waves/`
- 独立QA：必须由非implementation actor写入 `EVIDENCE.json.independent_qa`

## 2026-12-16 R2 启动会话｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| 本波 PLAN（合同影响面 / 预期红测 / max_attempts） | `memory/waves/W0-PLAN.md` |
| ITER 红测 1（G-1 锚点，exit=2） | `evidence/W0-ITER-red-wave0-readiness-20261216T020654Z.log` |
| ITER 红测 2（S1.5 前置核验，exit=2） | `evidence/W0-ITER-red-S15-preconditions-20261216T020711Z.log` |
| ITER attempt / 哈希 | `memory/waves/W0-ITER.md`（由 `scripts/record_gate.py` 追加） |
| 门禁原始输出 | `evidence/contract_generate-20261216T020735Z.log`、`evidence/contract_check-20261216T020736Z.log`、`evidence/security_check-20261216T020757Z.log` |
| 失败先记录 | `FAILURES.md` 两条 |
| 阻塞登记 | `memory/BLOCKED.md` 本会话段 |
| 模型路由 triage | `memory/MODEL_ROUTING.md` |
| 回源结论 | `memory/INDEX_BASIS.md` |
| 一次性授权请求 + AI 主导设计建议（候选 Proposal） | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` |
| 开工前条件核验（exit=2） | `evidence/W1-prestart-condition-check-20261216T025235Z.log` |
| 预填待签机读回执 | `memory/authorization-receipt.CANDIDATE.json` |
| Owner 点名决议覆盖 + 架构 Findings P1~P6 | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §6/§7 |
| W1 PLAN / ITER 测试 | `memory/waves/W1-PLAN.md`、`memory/waves/W1-override-landing-test.py` |
| W1 红测 / 复跑绿 | `evidence/W1-ITER-red-override-landing-20261216T034919Z.log`、`evidence/W1-ITER-green-override-landing-20261216T035058Z.log` |
| W2 计划/测试/阶段判定表/材料哈希 | `memory/waves/W2-PLAN.md`、`W2-readiness-test.py`、`W2-S15-GATE-TABLE.md`、`W2-artifacts.json` |
| W2 候选制品 | `docs/dispatch/ONTO1-S1.5-ADR候选草案-V1.0-CANDIDATE.md`、`docs/dispatch/ONTO1-S1.5-合同影响面与合同源差分-V1.0-CANDIDATE.md` |
| W2 红测 / 复跑绿 | `evidence/W2-ITER-red-readiness-20261216T125514Z.log`（exit 2, 10/30）、`evidence/W2-ITER-green-readiness-20261216T125711Z.log`（exit 0, 35/35） |

如实声明：`make check` 输出 `READINESS NOT MET: ['semantic-consumption']` 与 `INCONCLUSIVE: ['gate-injection-tests']`（按 `run_gates.py` 口径不计入该门禁失败，但不得计为通过）；`generated/` 无漂移。三门禁的执行结果以 `EVIDENCE.json` 为唯一机读证据板；本波未作 ACCEPT 判定。

## 2026-12-16 W3~W5｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| W3 合同先行链（L1 A-Box 权威定义） | `specs/ontology/l1-abox-authority.schema.json`；`CTR-ONTO1-ABOX-001`；`evidence/W3-generate-20261216T131446Z.log`、`W3-check-20261216T131446Z.log`；红/绿 `W3-ITER-*-contract-chain-*.log` |
| W4 四层发布 + SKOS + KERT 落地 | `specs/ontology/layer-publication.schema.json`、`specs/semantic/task-type-scheme.ttl`、`specs/ontology/instances/layer-L{1,2,3,4}.json`、`../Leibniz-KERT/specs/ontology/l1-abox-authority/`、`docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md`；`CTR-ONTO1-LAYERS-001` / `CTR-ONTO1-SKOS-001`；`W4-generate`/`W4-check` 与 `W4-ITER-*` |
| W5 SHACL 形状 / 正负例夹具 | `specs/ontology/shapes/l1-abox-authority.shacl.ttl`、`specs/ontology/examples/l1-abox-{positive,negative}.json`、`CTR-ONTO1-SHACL-001`、`memory/waves/W5-fixture-validator.py`、`evidence/W5-fixture-validator-20261216T133618Z.log` |
| W5 验收判定表 | `memory/waves/W5-ACCEPTANCE-TABLE.md`（CQ1~CQ6 / R1~R9 共 15 项一律 `NOT_EVALUATED`） |
| W5 命令证据 | `evidence/W5-generate-20261216T133519Z.log`、`W5-check-20261216T133523Z.log`、`W5-contract-verify-20261216T133550Z.log`、`W5-index-gate-tests-20261216T133609Z.log`（均 exit 0） |
| W5 红测 / 复跑绿 | `evidence/W5-ITER-red-acceptance-20261216T133359Z.log`（exit 2, 11/24）、`evidence/W5-ITER-green-acceptance-20261216T133627Z.log`（exit 0, 65/65）；`FAILURES.md` W5 段先登记后修 |

## 2026-12-16 W8~W10｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| W8 授权落盘 | 授权文档 §9（`OWNER_OVERRIDE_20261216_SCOPE_QA`）、回执 `scope_qa_override_record`、`LOOP.yaml.scope.include` 四项扩展、`ROLE_BOARD` 独立智能体角色；红测 `W8-ITER-red-scope-*` → 复跑绿 `W8-ITER-green-scope-*` (43/43)、`W8-check-*` |
| W9 运行时装配 | `apps/api/src/main/java/com/gien/gits/api/config/SemanticQueryConfig.java`、`apps/api/src/test/java/.../SemanticQueryConfigTest.java`；红测 `W9-ITER-red-junit-*` (exit 1) → 复跑绿 `W9-ITER-green-junit-*` (`BUILD SUCCESS`, `Tests run: 2, Failures: 0`)；`W9-ITER-red/green-runtime-*`、`W9-check-*` |
| W10 独立角色判定 | `evidence/INDEPENDENT-QA-AGENT-REPORT.md`、`memory/waves/W10-INDEPENDENT-AGENT-DECISION.md`、`W10-qa-attest-20261216T140139Z.log`、`W10-check-20261216T140200Z.log`、`W10-ITER-red/green-independent-*` (54/54) |
| 证据载体 revision | `memory/waves/W2-artifacts.json.artifact_revisions`（2 条追加登记，原冻结哈希不动）；`evidence/W10-FINAL-retest-*`（修复前失败登记）、`W10-FINAL2-retest-*`（10 个波次测试全绿） |

如实声明：独立智能体以自身身份出具报告与判定记录，**不冒充**人类、委员会或四 Owner；`signedBy` / `attendees[].name` 仍为 `null`；`qa_attest.py` 通道未放宽；`gate_state.current=DESIGN_APPROVED` 仅按 A-09 上限提升，`forbidden_now` / `wave_unlock` / `owner_activated` 历史文本未解锁；hard veto 三行与 `agent_must_not` 五条原文保留。`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE` 一律不得计为通过。

## 2026-12-16 W7｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| PLAN / 演练脚本 / 对照表 / 红测 | `memory/waves/W7-PLAN.md`、`W7-rollback-rehearsal.py`、`W7-S4-REHEARSAL-TABLE.md`、`W7-s4-test.py` |
| 演练留证 | `evidence/W7-rollback-rehearsal-20261216T134533Z.log`（`SIMULATION_ONLY`，`DRIFT_DETECTED=True`、`ROLLBACK_CONSISTENT=True`、`REPLAY_DETERMINISTIC=True`、`TRACE_SHA256=247ecb9cc386a6c…`） |
| 命令证据 | `evidence/W7-check-20261216T134533Z.log`（exit 0） |
| 红测 / 复跑绿 | `evidence/W7-ITER-red-s4-20261216T134516Z.log`（exit 2, 34/39）、`evidence/W7-ITER-green-s4-20261216T134556Z.log`（exit 0, 47/47）；`FAILURES.md` W7 段先登记后修 |

如实声明：演练只重放候选钉值、无端点调用与业务副作用，`TRACE_SHA256` 在 `W7-s4-test.py` 内独立重算一致；`e2e-owner` 对「回滚预案可复现」的复核、投影生效登记仍 `NOT_EVALUATED` / `HUMAN_GATE`，`semantic-consumption` 与 `gate-injection-tests` 口径不变，不得计为通过。

## 2026-12-16 W6｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| 授权投影合同 | `specs/ontology/l1-abox-projection.schema.json`、`CTR-ONTO1-PROJECTION-001`、`generated/ontology/l1-abox-projection.schema.json` |
| 夹具与实例 | `specs/ontology/examples/l1-abox-projection-{positive,negative}.json`、`specs/ontology/instances/projection-L1-GITS.json`、`memory/waves/W6-projection-validator.py`、`evidence/W6-projection-validator-20261216T134206Z.log` |
| S4 处置表 | `memory/waves/W6-S4-CONSUMPTION-TABLE.md`（钉值/绑定/回滚步骤一律 `NOT_EVALUATED`，投影 `NOT_EFFECTIVE`） |
| 命令证据 | `evidence/W6-generate-20261216T134127Z.log`、`W6-check-20261216T134129Z.log`、`W6-contract-verify-20261216T134150Z.log`（均 exit 0） |
| 红测 / 复跑绿 | `evidence/W6-ITER-red-consumption-20261216T134025Z.log`（exit 2, 15/29）、`evidence/W6-ITER-green-consumption-20261216T134209Z.log`（exit 0, 77/77）；`FAILURES.md` W6 段先登记后修 |

如实声明：W6 夹具校验器负例 4 错（`additionalProperties` / `pattern` / `enum` / `const`），只证明候选投影合同的 JSON Schema 门禁有牙齿；不外推为 S4 消费切换已生效。`W6-S4-CONSUMPTION-TABLE.md` §3 明确 `semantic-consumption` 由独立执行者判定（G-1）、`gate-injection-tests` INCONCLUSIVE、`owner_activated` BLOCKED，均不得计为通过。

如实声明：W5 的 `make check` 仍输出 `READINESS NOT MET: ['semantic-consumption']` 与 `INCONCLUSIVE: ['gate-injection-tests']`，不计入该门禁失败、**也不得计为通过**；`make index-gate-tests` 的独立执行只证明该脚本非空转，不消除上述 INCONCLUSIVE 口径。Jena `ShaclValidator` / `pyshacl` 本机不可用，形状原生约束判定 `NOT_EVALUATED`；`W5-fixture-validator.py` 只证明 JSON Schema 门禁有牙齿（正例 0 错、负例 3 错）。以上均为开发侧候选自检留证，非 Gate ACCEPT、非独立 QA 签署。

## 2026-12-16 W11｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W11-PLAN.md`、`W11-shacl-native-test.py` |
| Jena 原生验证测试 | `adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1L1AboxShapeValidationTest.java`（5 项） |
| 数据图资源 | `adapters/semantic-jena/src/test/resources/onto1-l1-abox/l1-abox-{positive,negative}.ttl`（头注释回源权威夹具与 sha256） |
| 证据载体表 | `memory/waves/W11-SHACL-NATIVE-TABLE.md`（`targetNodeCount=1`、conforms、具名码分层、遮蔽发现、未闭口披露） |
| TDD 红测 | `evidence/W11-ITER-red-shacl-20261216T141603Z.log`（exit 2, 19/31）、`W11-ITER-red-junit-20261216T141712Z.log`（编译 exit 1） |
| JUnit 迭代（失败先登记） | `W11-ITER-green-junit-20261216T141806Z.log` / `…141853Z.log` / `…141921Z.log`（均 exit 1，2 项 FAIL） |
| 复跑绿 | `evidence/W11-ITER-green-junit-20261216T141953Z.log`（`BUILD SUCCESS`、`Tests run: 5, Failures: 0`）、`W11-ITER-green-shacl-20261216T142148Z.log`（exit 0, 55/55） |
| 命令证据 | `evidence/W11-check-20261216T142011Z.log`（`make check` exit 0） |
| 失败记录 | `FAILURES.md` W11 段（红测 + 3 次 JUnit 迭代 + 波次自引用悖论，原记录保留不覆盖） |

如实声明：本波仅建立**开发侧证据载体**，不代替独立 QA 判定，不改 `W5-ACCEPTANCE-TABLE.md` 的 15 项 `NOT_EVALUATED` 判定列，不改 `specs/` 合同源、不手改 `generated/`、不提升 `gate_state.current`、不记 `QA_PASS`、不解锁 `owner_activated`。`make check` 仍输出 `READINESS NOT MET: ['semantic-consumption']` 与 `INCONCLUSIVE: ['gate-injection-tests']`（22/23 通过、1 项无法判定），二者**均不得计为通过**；运行时 A-Box 个体仍 0、投影仍 `NOT_EFFECTIVE`、`e2e-owner` 复核仍 `NOT_EVALUATED`，不宣称选项 B 生效或生产就绪。

## 2026-12-16 W12｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W12-PLAN.md`、`W12-contract-first-test.py` |
| 合同先行链 | `specs/ontology/shapes/l1-abox-authority.shacl.ttl`（补 `sh:targetClass gits:EvidenceRefTarget`）、`specs/CONTRACT_INDEX.yaml:1133`（note 同步 W11/W12 事实） |
| 生成链证据 | `evidence/W12-generate-*.log`（2 次，均 exit 0）、`W12-check-*.log`（2 次，均 exit 0）；`generated/manifest.json.source_hashes["CTR-ONTO1-SHACL-001"]=071c066b…` 与源实测一致 |
| 实现侧 | `Onto1L1AboxShapeValidationTest.java`（`SHAPE_SHA256`、root shape 2、目标数 2、嵌套具名码可见）、`l1-abox-{positive,negative}.ttl`（`a gits:EvidenceRefTarget`） |
| 红测 / 复跑绿 | `evidence/W12-ITER-red-contract-20261216T142506Z.log`（exit 2, 26/40）、`W12-ITER-green-junit-20261216T142642Z.log`（5/5）、`W12-ITER-green-contract-20261216T142756Z.log`（exit 0, 45/45） |
| 证据载体表 | `memory/waves/W12-CONTRACT-FIRST-TABLE.md`（合同先行顺序、修复前后对照、目标数口径 revision、未闭口披露） |
| 全量复跑 | `evidence/W12-FINAL-retest-*.log`：12 个波次测试全部 exit 0（14/14、35/35、29/29、48/48、65/65、77/77、47/47、43/43、36/36、54/54、55/55、45/45） |
| 失败记录 | `FAILURES.md` W12 段（红测 + 波次首次复跑 43/45 的措辞/断言口径，原记录保留不覆盖） |

如实声明：本波按合同先行（先改 `specs/` 两处权威源 → `make generate` → `make check` → 才改实现），`generated/` 只经 make；修复了 W11 披露的 `sh:node` 遮蔽，使 `ONTOLOGY_AUTHORITY_LEVEL_INVALID` 进入报告，属**开发侧证据载体**，不代替独立 QA 判定、不外推为 CQ/R 验收通过、不改 `W5-ACCEPTANCE-TABLE.md` 的 15 项 `NOT_EVALUATED` 判定列。`make check` 仍输出 `READINESS NOT MET: ['semantic-consumption']` 与 `INCONCLUSIVE: ['gate-injection-tests']`（22/23 通过、1 项无法判定），二者**均不得计为通过**；运行时 A-Box 个体仍 0、投影仍 `NOT_EFFECTIVE`、`e2e-owner` 复核仍 `NOT_EVALUATED`、`owner_activated` 仍 BLOCKED，不宣称选项 B 生效或生产就绪。

## 2026-12-16 W13｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W13-PLAN.md`、`W13-runtime-abox-test.py` |
| 运行时加载测试 | `adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1L1AboxRuntimeLoadingTest.java`（4 项，复用 `JenaOntologyAdapter` / `JenaSemanticRepositoryAdapter`） |
| 证据载体表 | `memory/waves/W13-RUNTIME-ABOX-TABLE.md`（`ABOX_INDIVIDUAL_COUNT=2`、fail-closed 两类态、口径区分、未闭口披露） |
| 红测 / 复跑绿 | `evidence/W13-ITER-red-runtime-20261216T143101Z.log`（exit 2, 17/24）、`W13-ITER-green-junit-20261216T143140Z.log`（4/4、`ABOX_INDIVIDUAL_COUNT=2`）、`W13-ITER-green-runtime-20261216T143242Z.log`（exit 0, 37/37） |
| 命令证据 | `evidence/W13-check-20261216T143149Z.log`（`make check` exit 0） |
| 全量复跑 | `evidence/W13-FINAL-retest-*.log`：13 个波次测试全部 exit 0（14/14、35/35、29/29、48/48、65/65、77/77、47/47、43/43、36/36、54/54、55/55、45/45、37/37） |
| 失败记录 | `FAILURES.md` W13 段（红测 + 波次首次复跑 35/37 的常量引用口径，原记录保留不覆盖） |

如实声明：本波证明**受控候选 L1 A-Box 数据图**可由既有运行时 Port/Adapter 加载、计数（2 个体）、按 W12 修复后形状验证，属开发侧证据载体；**不等于**生产运行时已加载个体——`apps/api` 的 `SemanticQueryPort` 仍为 `FailClosedSemanticQueryGuard`、shadow 占位计数，故 `PROVENANCE.md:66` 口径的**运行时 A-Box 个体仍为 0**。`make check` 仍输出 `READINESS NOT MET: ['semantic-consumption']` 与 `INCONCLUSIVE: ['gate-injection-tests']`，二者**均不得计为通过**；CQ/R 15 项 `NOT_EVALUATED`、投影 `NOT_EFFECTIVE`、`e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` BLOCKED 均未闭合，不宣称选项 B 生效或生产就绪。

## 2026-12-16 W14｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W14-PLAN.md`、`W14-independent-review-test.py` |
| 独立复核报告 | `evidence/W14-INDEPENDENT-REVIEW-REPORT.md`（`AGENT_ISSUED`、`INDEPENDENT_REVIEW_VERDICT=NOT_EFFECTIVE`、W11~W13 逐波复核、红线/通道不变式、生效条件核对表、未闭口披露） |
| 独立判定记录 | `memory/waves/W14-INDEPENDENT-DECISION.md`（`AGENT_ISSUED`、目标态未达成、`HUMAN_GATE` 清单、不冒充人类） |
| 复核命令证据 | `evidence/W14-review-20261216T143501Z.log`（`make check` exit 0 + 首次 14 波复跑）、`W14-review-20261216T143618Z.log`（报告落盘后 14 波复跑） |
| 红测 / 复跑绿 | `evidence/W14-ITER-red-independent-20261216T143447Z.log`（exit 2, 19/25）、`W14-ITER-green-independent-20261216T143621Z.log`（exit 0, 41/41） |
| 最终全量复跑 | `evidence/W14-FINAL2-retest-summary-20261216T143640Z.log` + `W14-FINAL2-retest-*`：14 个波次测试全部 exit 0（14/14、35/35、29/29、48/48、65/65、77/77、47/47、43/43、36/36、54/54、55/55、45/45、37/37、41/41） |
| 失败记录 | `FAILURES.md` W14 段（红测 + 全量复跑中 W14 波次的证据时序失败，原记录保留不覆盖） |

如实声明：独立智能体以自身身份出具报告与判定记录，**不冒充**人类、委员会或四 Owner；`signedBy` / `attendees[].name` / `namedIndependentQA` 仍为 `null`；`qa_attest.py` 哈希未变、本波未重跑该通道、`EVIDENCE.json.independent_qa` 未被改写；`gate_state.current=DESIGN_APPROVED`（A-09 上限，未再提升）。**目标态未生效（选项 B 未生效）**：`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE`、`e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` BLOCKED 一律不得计为通过，不宣称生产就绪。

## 2026-12-16 W15｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W15-PLAN.md`、`W15-auth-proposal-test.py` |
| 授权建议页（候选 Proposal） | `docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md`（P7~P12 Findings、F-01~F-08 点名授权项、最小采纳组合、授权模板、授权后执行顺序、不接受的授权形式） |
| 预填机读回执候选 | `memory/authorization-receipt.FINAL-TARGET.CANDIDATE.json`（`PENDING_HUMAN_SIGNATURE`、`authorizationScope` 全 `PENDING`、`signedBy=null`、建议页哈希入 `artifacts`） |
| 红测 / 复跑绿 | `evidence/W15-ITER-red-auth-20261216T145746Z.log`（exit 2, 19/25）、`W15-ITER-green-auth-20261216T145953Z.log`（exit 0, 46/46） |
| 命令证据 | `evidence/W15-check-20261216T145928Z.log`（`make check` exit 0） |
| 失败记录 | `FAILURES.md` W15 段 |

如实声明：本波只出**候选建议 + 预填回执**，待 Owner 点名授权；未写成已生效决议、未启动建议页 §5 的执行顺序。不改 `specs/` 合同源、`generated/`、`ontology-split/LOOP.yaml`、`EVIDENCE.json.independent_qa`、`qa_attest.py` 与既有回执签名字段；不代签、不冒充人类、不提升门禁、不解锁 `owner_activated`、不宣称选项 B 生效或生产就绪。`make check` 仍为 22/23 通过 + 1 项 INCONCLUSIVE、`READINESS NOT MET: ['semantic-consumption']`，不得计为通过。

## 2026-12-16 W15 交接后核验｜证据导航（提交 `b72b8bb2`）

| 类别 | 位置 |
|---|---|
| 授权核验 | `memory/authorization-receipt.FINAL-TARGET.CANDIDATE.json` 仍 `CANDIDATE_NOT_EFFECTIVE` / `PENDING_HUMAN_SIGNATURE`，`signedBy` / `signedAt` / `namedIndependentQA` 为 `null`，`authorizationScope` F-01~F-08 全 `PENDING`；无更新的正式回执 |
| 收工校验 | `make evidence-check LOOP=ONTO1-unattended-longhaul` exit 0（`loop-guard: PASS`）、`make memory-check LOOP=ONTO1-unattended-longhaul` exit 0、`make index-status` exit 0（WARN F1/F2，`INDEX_ABSENT`） |
| 15 波全量复跑 | `evidence/W15-FINAL-retest-summary-20261216T150239Z.log`：15 波全部 `RC=0`、末行 `EXIT_CODE=0`（14/14、35/35、29/29、48/48、65/65、77/77、47/47、43/43、36/36、54/54、55/55、45/45、37/37、41/41、46/46） |
| 失败记录 | `FAILURES.md` 20261216T150228Z 段（首次复跑命令 shell 链中断，先登记后修复；首批日志保留不覆盖、不作最终汇总引用） |

如实声明：本次仅为**交接落盘后的收工核验**，不是新波次、不是 Gate ACCEPT；未改 `STATE.json` / `ROLE_BOARD.yaml` / 门禁 / 合同源 / `generated/` / `qa_attest.py`，Baton 仍 `independent_qa`，`STATE.json.status=qa_pass` / `blocked=false`。Owner 点名授权仍未落盘，故不启动建议页 §5 的 W16~W21。`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE`、`e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` BLOCKED 一律不得计为通过；`INDEPENDENT_REVIEW_VERDICT=NOT_EFFECTIVE`、选项 B 未达成，不宣称生产就绪。

## 2026-12-16 W16｜证据导航（提交 `b72b8bb2`，Owner 点名授权后）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W16-PLAN.md`、`W16-authorization-landing-test.py` |
| 授权落盘覆盖登记 | `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §10（`OWNER_OVERRIDE_20261216_FINAL`、Owner 原话、覆盖对象/方式/位置、非声明） |
| 正式授权回执 | `memory/authorization-receipt.FINAL-TARGET.json`（`verdict=APPROVED`、7 项 `GRANTED`、F-06 `DEFERRED`、人类签名字段仍 `null`）；候选回执保留不覆盖 |
| ADR 批准登记 | `docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md`（`APPROVED_BY_OWNER_POINT_NAME`，签署栏仍空） |
| KERT 侧方向裁决 | `../Leibniz-KERT/specs/ontology/OWNER-AUTHORIZATION-LANDING.md`（选项 B 优先、原文 PRESERVED、不改 45 份只读副本） |
| 证据载体表 | `memory/waves/W16-AUTH-LANDING-TABLE.md` |
| 红测 / 复跑绿 | `evidence/W16-ITER-red-authorization-20261216T150933Z.log`（exit 2, 20/32）、`W16-ITER-green-authorization-20261216T151120Z.log`（exit 0, 46/46） |
| 命令证据 | `evidence/W16-check-20261216T151056Z.log`（`make check` exit 0） |
| 失败记录 | `FAILURES.md` 20261216T150933Z 段 |

如实声明：本波只做**授权/裁决/批准方式的落盘登记**，不改 `specs/CONTRACT_INDEX.yaml` 的 `authority_source` / `migration_status`（留 W17）、不手改 `generated/`、不放宽 `qa_attest.py`、不提升 `gate_state.current`、不解锁 `owner_activated`、不填任何人类签名字段、不冒充委员会或四 Owner、不启用隔离资产、不宣称生产就绪。`make check` 仍为 22/23 通过 + 1 项 INCONCLUSIVE、`READINESS NOT MET: ['semantic-consumption']`；索引 `INDEX_ABSENT`；未闭合项一律不得计为通过。

## 2026-12-16 W17｜证据导航（提交 `b72b8bb2`，合同先行链）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W17-PLAN.md`、`W17-contract-migration-test.py` |
| 合同源变更 | `specs/CONTRACT_INDEX.yaml` 四条 `authority_source` → KERT 侧同内容受控副本、四条 `migration_status` → `superseded_by_kert`（`ADR-0018:127`）、`CTR-ONTO1-ABOX-001.note` 事实同步 |
| 生成链证据 | `evidence/W17-generate-20261216T151353Z.log` / `W17-check-20261216T151353Z.log` / `W17-contract-verify-20261216T151353Z.log`，均 `EXIT_CODE=0`；`generated/` 只经 make |
| 口径同步 | 15 个历史波次测试断言同步为 W17 授权终态；`W2-artifacts.json.artifact_revisions` 追加 15 条 W17 revision（冻结哈希原值保留） |
| 载体表 | `memory/waves/W17-CONTRACT-MIGRATION-TABLE.md` |
| 红测 / 复跑绿 | `evidence/W17-ITER-red-contract-migration-20261216T151327Z.log`（exit 2, 22/34）、`W17-ITER-green-contract-migration-20261216T151517Z.log`（exit 0, 34/34） |
| 失败记录 | `FAILURES.md` 20261216T151327Z 段 |

如实声明：合同源变更属 F-03 `GRANTED` 的工程动作，**不得据以宣称权威迁入已生效**；`make check` 仍为 22/23 通过 + 1 项 INCONCLUSIVE、`READINESS NOT MET: ['semantic-consumption']`，不得计为通过。17 个波次测试全量复跑全绿；不手改 `generated/`、不新造状态词汇、不改 45 份 KERT 只读副本、不提升门禁、不解锁 `owner_activated`、不代签、不冒充人类/委员会/四 Owner、不启用隔离资产、不宣称生产就绪；索引 `INDEX_ABSENT`。

## 2026-12-16 W18｜证据导航（提交 `b72b8bb2`，双侧钉值门禁）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W18-PLAN.md`、`W18-dual-pin-test.py` |
| 可执行门禁 | `memory/waves/W18-dual-pin-gate.py`（10 类具名拒绝码、正例/变异复验、回滚轨迹两次重放） |
| 门禁证据 | `evidence/W18-dual-pin-gate-*.log`（`GATE_MODE=EXECUTABLE`、`FINDINGS=[]`、10 项 `DETECTED=True`、`TRACE_SHA256=a2715a38…`、均 `EXIT_CODE=0`） |
| 命令证据 | `evidence/W18-check-20261216T151749Z.log`（`make check` exit 0） |
| 载体表 | `memory/waves/W18-DUAL-PIN-TABLE.md` |
| 红测 / 复跑绿 | `evidence/W18-ITER-red-dual-pin-20261216T151701Z.log`（exit 2, 16/26）、`W18-ITER-green-dual-pin-*.log`（终态 exit 0, 30/30；首次复跑 29/30 的措辞口径已登记） |
| 失败记录 | `FAILURES.md` 20261216T151701Z 段及 W18 首次复跑条目 |

如实声明：门禁通过**不等于** S4 消费切换生效、投影生效或选项 B 生效；`e2e-owner` 回滚复核属 W19 独立判定。不连真实端点、不改 `specs/` 合同源 / `generated/` / 45 份 KERT 只读副本 / `MANIFEST.json` 原文 / `observations.json`；`make check` 仍 22/23 通过 + 1 项 INCONCLUSIVE、`READINESS NOT MET: ['semantic-consumption']`，不得计为通过；索引 `INDEX_ABSENT`，其余未闭合项一律不得计为通过。

## 2026-12-16 W19｜证据导航（提交 `b72b8bb2`，独立智能体判定）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W19-PLAN.md`、`W19-independent-judgement-test.py` |
| 独立判定报告 | `evidence/W19-INDEPENDENT-JUDGEMENT-REPORT.md`（`AGENT_ISSUED`；15 项矩阵、G-1、F-08 披露、`e2e-owner` 复核） |
| 独立判定记录 | `memory/waves/W19-INDEPENDENT-DECISION.md`（`NO_S5_ACCEPTANCE`） |
| 载体表 | `memory/waves/W19-INDEPENDENT-JUDGEMENT-TABLE.md` |
| 红测 / 复跑绿 | `evidence/W19-ITER-red-independent-judgement-20261216T152017Z.log`（exit 2, 17/24）、`W19-ITER-green-independent-judgement-20261216T152115Z.log`（exit 0, 35/35） |
| 命令证据 | `evidence/W19-check-20261216T152115Z.log`（`make check` exit 0） |
| 失败记录 | `FAILURES.md` 20261216T152017Z 段 |

如实声明：判定 `INDEPENDENT_JUDGEMENT_VERDICT=NO_S5_ACCEPTANCE`，15 项 CQ/R 仍 `NOT_EVALUATED`；`semantic-consumption` `NOT_MET` / `gate-injection-tests` `INCONCLUSIVE` 按 F-08 如实披露、**不计入生效判据**，不得刷成 PASS。`e2e-owner` 复核为 `AGENT_ISSUED` 独立智能体判定（受控夹具内可复现），不等于人类签署页或 S4 消费切换生效。不冒充人类/委员会/四 Owner、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不放宽 `qa_attest.py`、不重复写 `EVIDENCE.json.independent_qa`、不改 `observations.json`、不提升门禁、不解锁 `owner_activated`、不宣称生产就绪；索引 `INDEX_ABSENT`。

## 2026-12-16 W20｜证据导航（提交 `b72b8bb2`，生效登记）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W20-PLAN.md`、`W20-effectivity-test.py` |
| 机读登记 / 核验 | `memory/waves/W20-EFFECTIVITY-REGISTRY.json`、`W20-effectivity-verify.py` |
| 登记载体 | `evidence/W20-EFFECTIVITY-REGISTRATION.md`；`../Leibniz-KERT/specs/ontology/l1-abox-authority/LANDING.md` W20 段（历史原文 PRESERVED） |
| 核验 / 命令证据 | `evidence/W20-effectivity-verify-20261216T152429Z.log`（`EFFECTIVITY_VERIFY=PASS`）、`W20-check-20261216T152429Z.log`（exit 0） |
| 载体表 | `memory/waves/W20-EFFECTIVITY-TABLE.md` |
| 红测 / 复跑绿 | `evidence/W20-ITER-red-effectivity-20261216T152320Z.log`（exit 2, 20/31）、`W20-ITER-green-effectivity-20261216T152505Z.log`（exit 0, 40/40） |
| 失败记录 | `FAILURES.md` 20261216T152320Z 段 |

如实声明：登记态 `EFFECTIVE_WITHIN_AUTHORIZED_SCOPE` 是**登记载体**的决议值，合同实例 `status` 仍 `CANDIDATE`、未发明 `effective` 字段；不连真实端点、不改 `specs/` 合同源 / `generated/` / 45 份 KERT 只读副本 / `MANIFEST.json` / `PROVENANCE.md` 原文 / `observations.json`；`NO_S5_ACCEPTANCE`、`owner_activated` BLOCKED、生产就绪 `NO`、索引 `INDEX_ABSENT` 一律不得计为通过。

## 2026-12-16 W21｜证据导航（提交 `b72b8bb2`，全量收口）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W21-PLAN.md`、`W21-final-closure-test.py` |
| 收口登记 / 最终复核 | `evidence/W21-CLOSURE-REGISTRATION.md`、`W21-FINAL-INDEPENDENT-REVIEW.md`（`AGENT_ISSUED`，`FINAL_REVIEW_VERDICT=EFFECTIVITY_REGISTERED_WITHIN_AUTHORIZED_SCOPE_ACTIVATION_DEFERRED`） |
| 最终全量复跑 | `evidence/W21-final-retest-summary-20261216T152647Z.log` + 20 个波次日志（全部 `RC=0`、`EXIT_CODE=0`）；首轮 `…152616Z` 汇总的 W16 相位口径失败保留不覆盖 |
| 命令证据 | `evidence/W21-check-20261216T152655Z.log`（`make check` exit 0） |
| 载体表 / 状态同步 | `memory/waves/W21-CLOSURE-TABLE.md`；`STATE.json.current_phase=w21_closure_complete`、`ROLE_BOARD.yaml.baton.wave=W21`（holder 未交接） |
| 红测 / 复跑绿 | `evidence/W21-ITER-red-final-closure-20261216T152558Z.log`（exit 2, 21/31）、`W21-ITER-green-final-closure-20261216T152805Z.log`（exit 0, 39/39） |
| 失败记录 | `FAILURES.md` 20261216T152558Z 段及 W21 首轮复跑条目（W21 revision 已追加） |

如实声明：授权范围内生效侧内容已全部落盘，但 F-06 `DEFERRED`（四 Owner 分域激活签署与 `owner_activated` 解锁）**未解锁**，不构成生产激活或完整治理生效声明；`make check` 仍 22/23 通过 + 1 项 INCONCLUSIVE、`READINESS NOT MET: ['semantic-consumption']`，不得计为通过；索引 `INDEX_ABSENT`，其余未闭合项一律不得计为通过。

## 2026-12-16 W22｜证据导航（提交 `b72b8bb2`，F-06 作用解释 + 候选方案建议，待 Owner 点名授权）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W22-PLAN.md`、`W22-f06-proposal-test.py` |
| 候选方案建议页 | `docs/dispatch/ONTO1-F-06分域激活解锁方案建议-V1.0-CANDIDATE.md`（F-06 作用=控制面/治理激活；路线 ① 人类签署页 14 / ② §9 点名覆盖为 `AGENT_ISSUED` 判定记录，**不等于人类签署页** / ③ 继续 `DEFERRED`；最小采纳组合、`wave_unlock` 逐项点名模板、授权模板、不接受的授权形式） |
| 预填机读回执候选 | `memory/authorization-receipt.F-06.CANDIDATE.json`（`CANDIDATE_NOT_EFFECTIVE` / `PENDING_HUMAN_SIGNATURE`、`authorizationScope` 3 项与 `waveUnlockNaming` 7 项全 `PENDING`、`signaturePageEquivalent=false`、建议页哈希 `b37861be…cc81` 可复算） |
| 命令证据 | `evidence/W22-check-20261216T153636Z.log`（`make check` exit 0；仍 22/23 + 1 INCONCLUSIVE、`READINESS NOT MET`） |
| 红测 / 复跑绿 | `evidence/W22-ITER-red-f06-20261216T153506Z.log`（exit 2, 25/31）、`W22-ITER-green-f06-20261216T153702Z.log`（exit 0, 57/57） |
| 失败记录 | `FAILURES.md` 20261216T153506Z 段 |

如实声明：本波按 W15 先例为**候选建议波**，不改 `STATE.json` / `ROLE_BOARD.yaml` / `LOOP.yaml` / `specs/` / `generated/` 与既有回执；F-06 仍 `DEFERRED`、`owner_activated` 与 6 项 `wave_unlock` 仍 `BLOCKED`、`gateCeiling=DESIGN_APPROVED`、`signedBy` / `attendees[].name` / `namedIndependentQA` 仍 `null`、`qa_attest.py` 通道未放宽、hard veto 三行与 `agent_must_not` 五条原文 PRESERVED。KERT D4 四项前置与 V1~V9 **状态不清**（复审决议 `:133` vs 受理判定表 `:10,26,46`）如实披露，不推断闭环；`semantic-consumption` `NOT_MET`、`gate-injection-tests` `INCONCLUSIVE`、CQ/R 15 项 `NOT_EVALUATED` + `NO_S5_ACCEPTANCE`、运行时 A-Box 个体 0、人类 `e2e-owner` 复核 `NOT_EVALUATED`、生产就绪 `NO`、索引 `INDEX_ABSENT` 一律不得计为通过。不代签、不冒充、不解锁、不宣称生产激活或生产就绪。

## 2026-12-16 W23｜证据导航（提交 `b72b8bb2`，路线 ① 点名授权落盘登记 + 缺口复核；不解锁）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W23-PLAN.md`、`W23-f06-authorization-gap-test.py` |
| 点名授权落盘登记 | `docs/dispatch/ONTO1-F-06-Owner点名授权落盘登记-V1.0.md`（`OWNER_OVERRIDE_20261216_F06`；Owner 授权原文逐字 PRESERVED，含未填写的 `＿＿＿＿＿`；不是回执正式化、不是签署页、不是 Gate ACCEPT） |
| `AGENT_ISSUED` 缺口复核 | `evidence/W23-F06-UNLOCK-GAP-REVIEW.md`（GAP-1~4 + KERT D4 对照，`UNLOCK_NOT_EXECUTED`） |
| 候选回执字段追加 | `memory/authorization-receipt.F-06.CANDIDATE.json.ownerNamedAuthorization`（verbatim、route、`waveUnlockNamingBlank=true`、`unlockExecuted=false`）；`status` / `verdict` / 全 `PENDING` / 签名字段不变 |
| 命令证据 | `evidence/W23-check-20261216T154259Z.log`（`make check` exit 0；仍 22/23 + 1 INCONCLUSIVE、`READINESS NOT MET`） |
| 红测 / 复跑绿 | `evidence/W23-ITER-red-f06-auth-gap-20261216T154156Z.log`（exit 2, 32/39）、`W23-ITER-green-f06-auth-gap-20261216T154320Z.log`（exit 0, 49/49） |
| 失败记录 | `FAILURES.md` 20261216T154156Z 段 |

如实声明（W24 后续变化见下段）：按建议页 §7 仅执行步骤 1 与步骤 2 的**落盘覆盖登记**部分；步骤 2 回执正式化、步骤 3 `wave_unlock` 状态位修改、步骤 4/5 解锁相关收口**未执行**。缺口 GAP-1 空白逐项点名范围、GAP-2 `OWNER_REVIEW` 四席同一自然人且 `PASS_WITH_REQUIRED_CHANGES` 条件未关、GAP-3 V1~V9 状态不清且「另行列明」、GAP-4 `NOT_MET` / `INCONCLUSIVE` 处置未列明，故 KERT D4 四项前置未闭环。权威制品未漂移：授权文档 `c091ed3b…4e`（与正式回执 `artifacts[1]` 一致，故未追加新段）、`LOOP.yaml` `677477330c…`、冻结包 14 `df2933d1e…`、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`observations.json`；`STATE.json` / `ROLE_BOARD.yaml` / `specs/` / `generated/` 未改。F-06 仍 `DEFERRED`，`owner_activated` 与 6 项 `wave_unlock` 仍 `BLOCKED`，`gateCeiling=DESIGN_APPROVED`，`signedBy` / `attendees[].name` / `namedIndependentQA` 仍 `null`。未闭合项与 `INDEX_ABSENT` 一律不得计为通过；不代签、不冒充、不解锁、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不宣称生产激活或生产就绪。

## 2026-12-16 W24｜证据导航（提交 `b72b8bb2`，二次点名授权：签名字段誊写 + 逐项核对；解锁仍不执行）

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `memory/waves/W24-PLAN.md`、`W24-f06-second-authorization-test.py` |
| 二次点名授权登记 | `docs/dispatch/ONTO1-F-06-Owner二次点名授权落盘登记-V1.0.md`（`OWNER_OVERRIDE_20261216_F06_FILL`；授权原文逐字 PRESERVED；覆盖对象/限界、四项可执行性判定、`UNLOCK_NOT_EXECUTED`） |
| F-06 **正式授权回执** | `memory/authorization-receipt.F-06.json`（`OWNER_AUTHORIZED` / `APPROVED`；`signedBy=邵钟飞`、`signedAt=2026-12-16` 为 Owner 点名授权下**机械誊写**的 Owner 指定值，记录类型 `OWNER_REVIEW`、`signaturePageEquivalent=false`；7 项 `waveUnlockNaming` 仍 `PENDING`、`unlockExecuted=false`、`effectivity=NOT_EFFECTIVE`；候选回执 PRESERVED） |
| `AGENT_ISSUED` 逐项核对 | `evidence/W24-F06-V1-V9-ITEMIZED-REVIEW.md`（V1~V9 逐项核对 + F-08 `NOT_MET`/`INCONCLUSIVE` 处置核对；不宣称 `ACCEPTED`） |
| 命令证据 | `evidence/W24-check-20261216T155041Z.log`（`make check` exit 0；仍 22/23 + 1 INCONCLUSIVE、`READINESS NOT MET`） |
| 红测 / 复跑绿 | `evidence/W24-ITER-red-f06-second-auth-20261216T154917Z.log`（exit 2, 25/32）、`W24-ITER-green-f06-second-auth-20261216T155106Z.log`（exit 0, 47/47） |
| 失败记录 | `FAILURES.md` 20261216T154917Z 段 |

如实声明：本次点名使**授权事实与 `signedBy`/`signedAt` 誊写**生效（覆盖建议页 §6.1「AI 代填 `signedBy`」与 §10 红线，仅限 F-06 授权回执两字段；沿用 `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:9,131` 秘书处誊写先例），**不使解锁生效**：GAP-1 7 项逐项点名取值、GAP-2 四席独立书面意见与有效签署页 14、GAP-3 V1~V9 `ACCEPTED` 人类判定、GAP-4 具体处置责任方/窗口仍无人类内容落盘（空白授权，AI 不代生成），KERT D4 四项前置未闭环 ⇒ 建议页 §7 步骤 3 状态位修改与 `owner_activated` 解锁**未执行**。`FINAL-TARGET` 正式回执 F-06 仍 `DEFERRED` / `signedBy=null`、F-06 候选回执仍全 `PENDING` / 签名字段空；`attendees[].name` / `namedIndependentQA` 仍 `null`；授权文档 `c091ed3b…4e`、`LOOP.yaml` `677477330c…`、冻结包 14 `df2933d1e…`、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`observations.json` 未漂移；`STATE.json` / `ROLE_BOARD.yaml` / `specs/` / `generated/` 未改；`hard veto` 三行与 `agent_must_not` 五条原文 PRESERVED、`gateCeiling=DESIGN_APPROVED`。未闭合项与 `INDEX_ABSENT` 一律不得计为通过；不代签、不冒充、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不宣称生产激活或生产就绪。
