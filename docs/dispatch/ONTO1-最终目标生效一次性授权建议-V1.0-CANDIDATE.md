# ONTO1｜最终目标生效一次性授权建议 + AI 主导设计建议 V1.0（CANDIDATE）

| 项 | 值 |
|---|---|
| 文档编号 | `ONTO1-FINAL-TARGET-EFFECTIVITY-AUTH-01` / V1.0-CANDIDATE |
| 日期 | 2026-12-16 |
| 编制角色 | `independent-qa-agent`（独立复核/建议角色；Baton `holder=independent_qa`，未交接） |
| 性质 | **AI 候选 Proposal**，`CANDIDATE / NOT_EFFECTIVE`；**待 Owner 点名授权**的建议页，不是决议、不是签署页、不是已生效授权；不写入 `evidence/`、不进 Gate 判定、不作 ADR 依据 |
| 目标态 | **选项 B：L1 A-Box 权威正式迁入 Leibniz-KERT**；W14 独立复核结论 `INDEPENDENT_REVIEW_VERDICT=NOT_EFFECTIVE`，目标态未生效 |
| Owner 诉求 | 「还是你提供建议，我来授权」—— 由 AI 备齐建议与授权项，**授权动作由 Owner 本人点名完成** |
| 用户既有口径 | 长程无人值守不中途打断、AI 主导本体设计、人类不参与细节设计、最终裁决权归邵钟飞、若未找出设计不合理的点则无条件执行 |
| 模型 | `HIGH_MODEL=hy4std` / `LOW_MODEL=hy4flash` |
| 索引新鲜度 | `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；索引未覆盖，全部回源 `文件:行` |
| 现状 | `STATE.json.status=qa_pass`、`qa_actor=independent-qa-agent`、`blocked=false`；`gate_state.current=DESIGN_APPROVED`（A-09 上限，未再提升）；Baton 未交接 |

> 本文件是**落盘的静态授权请求**，不是交互式提问，也不构成向人类提问；按 R2 §5 `:189` 与 `loop-shared-memory` 红线，阻塞时只登记 `memory/BLOCKED.md`。授权后清单内事项不再中途打断。

---

## 1. 现状：还差多少（回源 W14 报告 §3/§4）

| 维度 | 现状 |
|---|---|
| 生效前置 | 6 项核对中 5 项「否」：已批准 ADR、`authority_source`/`migration_status` 变更、独立 QA 与消费方钉值重钉、四 Owner 分域激活签署、架构方向冲突裁决 |
| 门禁链 | `make check` 22/23 通过，1 项 `gate-injection-tests` `INCONCLUSIVE`；就绪 1 项 `semantic-consumption` `NOT_MET` |
| 验收判据 | CQ1~CQ6 + R1~R9 共 15 项全部 `NOT_EVALUATED`；S4 处置/演练表另有 11 + 7 处 `NOT_EVALUATED` |
| 门禁解锁 | `wave_unlock` 7 项中 6 项 `BLOCKED`（`wave_0`~`wave_3`、`cq3_product_relations`、`owner_activated`） |
| 合同/权威 | 5 个 `CTR-ONTO1-*` 全 `CANDIDATE`；4 条 `migration_status` 仍 `pending_kert_landing`；投影 `NOT_EFFECTIVE` |
| 签署 | `signedBy`、`namedIndependentQA` 为 `null`；`attendees` 5/5 名字为空 |
| 运行时/复核 | 生产口径 A-Box 个体仍 0；`e2e-owner` 回滚复核 `NOT_EVALUATED`；生产就绪 `NO` |

已具备（**不差**且需保持）：14 波全绿（`W14-FINAL2-retest-*`）、5 个合同与生成链哈希一致、`make check` / `evidence-check` / `memory-check` 全绿、hard veto 3 行 + `forbidden_now` 8 条 + `agent_must_not` 5 条原文保留、`qa_attest.py` 机读通道未放宽。

---

## 2. 架构复核：设计不合理的点（P7~P12，候选 Findings 供 Owner 裁决）

> 沿用授权文档 §7 的 P1~P6 口径：均为技术事实/候选 Findings，**不是向 Owner 提要求**、不作为停工理由。

| # | 回源 | 不合理点 | 建议处置（候选） |
|---|---|---|---|
| **P7** | `scripts/gate_injection_tests.py:135-150`（`UNCOVERED_REASONS` 正当排除、`KNOWN_NON_UNLOCKABLE_GATES`）、`:799-813`（`pending ⇒ INCONCLUSIVE`）；W5/W6 表 | `gate-injection-tests` 的 INCONCLUSIVE 是 **N-4 Owner 裁决维持的登记不对称**，属结构性已知不可解锁项；若把「门禁链全绿」当生效判据，目标态永远不可达 | 点名把该项**如实披露、不计入生效判据**，或指定消除条件的责任方与窗口；不得刷成 PASS |
| **P8** | `scripts/gk_ke_semantic_consumption.py:105-112`（`llm_configured` 需 `KERT_LLM_BASE_URL`/`KEY`/`MODEL`）、`:264-287`（只汇总不代判，G-1）；`evidence/gk-ke-semantic-consumption/observations.json`（`collectedAt=2026-09-12`、S3/S5=FAIL） | `semantic-consumption` 的 `NOT_MET` 来自历史真实 LLM 观测的独立判定，本机无 `KERT_LLM_*` 配置，AI 又不得改写独立判定载体 ⇒ 无人值守下**无法重判** | 点名独立执行者身份与 LLM 观测条件归属，或把「消费链就绪」改绑到可在无外部 LLM 下判定的钉值/形状/查询链；不得由 TL/AI 代判 |
| **P9** | `../Leibniz-KERT/specs/ontology/PROVENANCE.md` §4；`knowledge_sources.json:35`「KERT 不建立第二份本体/语义权威」；`OWNER-DECISIONS-2026-09-21-LANDING.md:344-348` | **目标态与 KERT 既有声明直接冲突**：选项 B 要求 KERT 成为 L1 A-Box 权威持有方，而 §4 要求先解决「独立契约库」方向与「KERT 不建立第二份本体权威」的冲突；不点名裁决则两条无法同时满足 | 点名裁决：选项 B 优先（以落盘覆盖方式登记，**原文保留**）或改走选项 A（独立契约库） |
| **P10** | `LOOP.yaml.scope.include` 含 `../Leibniz-KERT/specs/ontology/`；`make generate`/`make check` 仅在 GITS 仓；`W7-rollback-rehearsal.py` 为 `SIMULATION_ONLY`；`W6-S4-CONSUMPTION-TABLE.md` | 双侧钉值（`versionIRI` + `contentHash`）**无跨仓机读一致性门禁**；现有演练只重放候选钉值，不校验 KERT 侧实物 | 把「双侧钉值一致性复现」做成可执行门禁后才谈生效；不连真实端点 |
| **P11** | `loops/ONTO1-ontology-split/LOOP.yaml:18-19,55-76`；`gate_state.current=DESIGN_APPROVED`；`wave_unlock` 6 项 BLOCKED；`forbidden_now` 8 条首项 | 门禁已到 A-09 上限，继续用「提升 `gate_state.current`」当推进手段会与 `no_premature_promotion`、hard veto、`forbidden_now` 冲突 | 逐项点名 `wave_unlock` 解锁范围与是否新设上限，而非笼统提升；未点名项保持 `BLOCKED` |
| **P12** | `scripts/qa_attest.py:20-56`；`EVIDENCE.json.independent_qa=pass`（`independent-qa-agent`）；`STATE.json.status=qa_pass` | 回执通道要求 `state=ready_for_independent_qa`，而当前已越该前置；若授权后再要独立 QA 回执，会出现「重复写 `independent_qa`」或「放宽通道」两种越界 | 明确**沿用 W10 `AGENT_ISSUED` 回执**，或新建专用 Loop 重走通道；`qa_attest.py` 不放宽 |

执行注意项（非 Findings）：W10 先例表明改合同源后历史波次测试的冻结哈希/scope 断言需按 `W2-artifacts.json.artifact_revisions` 追加 revision，不能改旧冻结哈希。

---

## 3. 点名授权项清单（F-01~F-08；**请求**，非结论）

| # | 待授权事项 | 依据（回源） | 授权后 AI 可自行推进的范围 | AI 可否代签 |
|---|---|---|---|---|
| **F-01** | **批准目标形态变更 ADR（选项 B）**：点名批准 `docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md` 并给出批准方式 | `PROVENANCE.md` §4；授权文档 A-04；`W14-INDEPENDENT-REVIEW-REPORT.md` §3 | 登记批准回执、更新 `blockingMissing`、按 §5 顺序开工 | **否**（批准须 Owner） |
| **F-02** | **架构方向冲突裁决（P9）**：点名选项 B 优先、以落盘覆盖方式处理 KERT「不建立第二份本体权威」声明（原文保留），或明确改走选项 A | `PROVENANCE.md` §4；`knowledge_sources.json:35` | 新增覆盖登记段 + 回执字段，原条款文本不删不改 | **否**（方向裁决属 Owner） |
| **F-03** | **合同源变更批量授权**：`specs/CONTRACT_INDEX.yaml` 的 `authority_source` 与四条 `migration_status`（沿用既有词表，不新造状态字符串）+ `make generate` / `make check` / `make contract-verify` 批量执行 + 历史波次 revision 同步 | `AI_GUIDE.md:16`；授权文档 A-11；`CONTRACT_INDEX.yaml` 四条 `:132-134,176-178,194-196,212-214` | 合同先行：改源 → generate → check → 实现；`generated/` 只经 make | 是（工程动作），**但不得据以宣称权威迁入已生效** |
| **F-04** | **消费方钉值重钉 + 投影生效登记（S4）**：点名允许把 `projection-L1-GITS.json` 与 KERT 侧 `L1-ABOX-AUTHORITY.json`/`LANDING.md` 由 `NOT_EFFECTIVE` 改为授权态，并把 `EndpointBinding`/`ConsumerBinding`/`versionIRI`+`contentHash` 双侧一致性复现做成门禁 | `W6-S4-CONSUMPTION-TABLE.md`；`W7-S4-REHEARSAL-TABLE.md`；R2 §3 `:144`、§9 `:247` | 复现双侧钉值、执行回滚预案可复现复核、登记生效 | **否**（生效登记属 `HUMAN_GATE`），AI 可做复现与登记载体 |
| **F-05** | **独立判定条件式授权**：点名独立执行者（**独立智能体角色**沿用 §9 口径，或具名自然人）判 CQ1~CQ6 / R1~R9 共 15 项、G-1 重判 `semantic-consumption`、`e2e-owner` 复核回滚预案 | `AI_GUIDE.md:21`；`specs/BASELINE_INDEX.yaml:64-67`；`W2-S15-GATE-TABLE.md:12-14`；§9 `:164` | 备齐材料并由点名者判定；独立智能体以自身身份出具 `AGENT_ISSUED` 记录 | 独立智能体可判，**不得冒充人类/委员会/四 Owner** |
| **F-06** | **四 Owner 分域激活签署 + `owner_activated` 解锁 + `wave_unlock` 逐项点名范围**（哪些解锁、哪些保持 BLOCKED） | `loops/ONTO1-ontology-split/LOOP.yaml:53-60,719`；`agent_must_not` 五条；hard veto 三行 | 按点名清单改状态位；不填姓名、不伪造签名 | **否**（人类签署；若点名覆盖为独立智能体判定记录，仍不等于人类签署页） |
| **F-07** | **`gate_state.current` 上限**：是否超过 `DESIGN_APPROVED`（A-09）；若超过，点名新上限与形式化触发条件（ITER 红测 + 复跑绿 + 证据齐 + 独立角色 Gate 判定） | 授权文档 A-09 / §9 `:166`；R2 §5 `:182` | 仅在点名上限内改状态位 | **否**（治理判据属 Owner） |
| **F-08** | **INCONCLUSIVE / NOT_MET 判据处置（P7/P8）**：点名「作为已知不可解锁项如实披露、不计入生效判据」（推荐）或指定消除条件的责任方/窗口 | `scripts/gate_injection_tests.py:799-813`；`scripts/gk_ke_semantic_consumption.py:264-287` | 按点名口径登记披露，不改判定载体 | **否**（判据裁定） |

**建议不请求授权（DEFERRED）**：真实 LLM 凭据/观测条件归属、隔离资产启用、索引刷新窗口、生产激活与任何国标符合性声明。这些超出本次目标态最小闭环，避免授权范围膨胀。

---

## 4. 最小采纳组合与点名授权句式

### 4.1 最小采纳组合（建议）

| 授权项 | 建议值 | 理由 |
|---|---|---|
| F-01 / F-02 / F-03 / F-04 / F-05 / F-07 / F-08 | `GRANTED`（F-04 限点名范围；F-05 沿用 §9 独立智能体口径；F-07 **不新设上限**，保持 `DESIGN_APPROVED`；F-08 取「如实披露、不计入生效判据」） | 覆盖 5 项生效前置中 AI 可执行的部分，且不动 hard veto 原文 |
| F-06 | 由 Owner 本人签署；或按 §6/§9 方式点名覆盖为「独立智能体以自身身份出具判定记录」，但**明确不等于人类签署页** | 唯一不可委派给 AI 的控制面动作，需 Owner 明确表态 |
| DEFERRED 项 | 保持 `DEFERRED` | 不扩大授权面 |

### 4.2 点名授权句式（授权模板，Owner 可照此点名）

> 「我『邵钟飞』点名授权：采纳 `ONTO1-FINAL-TARGET-EFFECTIVITY-AUTH-01` 的**最小采纳组合**，F-01/F-02/F-03/F-04/F-05/F-07/F-08 授予，F-06 由我本人另行签署（或按 §9 方式点名覆盖为独立智能体判定记录且不等于人类签署页）；采用落盘覆盖登记，hard veto 三行与 `agent_must_not` 五条原文保留；不填任何人类姓名、不冒充委员会、不放宽 `qa_attest.py` 通道；授权后按本页 §5 顺序连续无人值守执行，清单内不再请示。」

建议授权 marker（**未生效，仅供授权时命名**）：`OWNER_OVERRIDE_20261216_FINAL`。授权回执由 `memory/authorization-receipt.FINAL-TARGET.CANDIDATE.json` 预填字段转正式：`authorizationScope` 逐项 `GRANTED`/`DEFERRED`/`DENIED`、`signedBy` + `signedAt` 由 Owner 填、`artifacts[].sha256` 已含本页实测哈希。

---

## 5. 授权后执行顺序（**草案，本波不执行**）

| 波次 | 动作 | 前置 / 验收 |
|---|---|---|
| W16 | 落盘覆盖登记（授权文档新增决议段 + 回执正式化，原条款文本 PRESERVED） | 授权回执已具名落盘 |
| W17 | 合同先行链：改 `CONTRACT_INDEX.yaml` 源 → `make generate` → `make check` → `make contract-verify`；同步 `W2-artifacts.json.artifact_revisions` | 生成链哈希一致、历史波次全绿 |
| W18 | 双侧钉值一致性复现门禁 + 回滚预案可复现复核（把 W7 `SIMULATION_ONLY` 升级为可执行，仍不连真实端点） | 正/负例与变异复验具名检出 |
| W19 | CQ/R 15 项与 `semantic-consumption` 独立判定、`e2e-owner` 复核（按 F-05/F-08 口径） | 由点名独立执行者出具 `AGENT_ISSUED` 判定记录 |
| W20 | 投影 / KERT 权威实例生效登记 + 消费方钉值重钉 | F-04 点名范围、双侧钉值一致 |
| W21 | 四 Owner 分域激活与 `owner_activated` 解锁（F-06 人类动作）、`gate_state` 按点名上限处理 | 签署与逐项点名清单 |
| 收口 | 全波次全量复跑 + 独立复核 + 证据/交接同步 | `make check` / `evidence-check` / `memory-check` / `index-status` |

每波仍 `PLAN → ITER 红测 → 定位 → 修复 → 复跑绿 → 证据 → 收工`，`max_attempts` 取 3；失败先写 `FAILURES.md`；**无 ITER 红测不得 ACCEPT**；`NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_EFFECTIVE` / `BLOCKED` 不得计为通过。

---

## 6. 机读回执字段与不接受的授权形式

回执字段（AI 预填，Owner 只签名与日期，沿用授权文档 §1.2）：`decisionId`（`DCN-ONTO1-<YYYYMMDD>-<nn>`）、`subjectRef`、`trigger`、`verdict`、`conditions[]`、`attendees[]`（角色 + 姓名由人类填）、`artifacts[]`（文件 + 内容哈希）、`vetoes[]`、`evidenceRef`、`authorizationScope`（F-01~F-08 逐项 `GRANTED`/`DEFERRED`/`DENIED`）、`gateCeiling`、`namedIndependentQA`、`signedBy`/`signedAt`、`effectivity`。

**不接受的授权形式**：空白授权、「按建议办」的口头默许、以沉默/未回复视为同意（`ONTO1-三方评审召集规则-DRAFT.md:86`）、把 `APPROVE_WITH_CONDITIONS` 当条件已关闭（`:134`）、把 `WAIVED_FOR_DEVELOPMENT`/`NOT_EVALUATED`/`INCONCLUSIVE` 当通过（R2 §8 `:242`）、由 AI 代填 `signedBy` 或代四 Owner 签署。

---

## 7. 非声明与红线

本页是**候选 Proposal**：不新增状态词汇、不改合同 SSOT、不改治理判据、**不代签**、不冒充人类/委员会/四 Owner、不填 `signedBy`/`attendees[].name`/`namedIndependentQA`、不放宽 `scripts/qa_attest.py:20-56` 通道、不记新的 `QA_PASS`、不记 `ARCHITECTURE_COMMITTEE_APPROVED`、不签发国标符合性表述、不启用隔离资产、不手改 `generated/`、不用 `git add .`、不提升 `gate_state.current` 超 A-09 上限、不解锁 `owner_activated`、不宣称选项 B 已生效或生产就绪。

hard veto 三行（`ONTO1-三方评审召集规则-DRAFT.md:36,62,79`）、`forbidden_now` 八条、`agent_must_not` 五条、`role_holders`、`no_premature_promotion` 原文 PRESERVED；授权后若采用落盘覆盖方式，原文本仍不删除、不静默改写（沿用 §6/§9 先例）。

**Owner 未点名授权前**，本页 §5 的执行顺序一律不启动；当前合法状态为 `qa_pass` / `blocked=false` / Baton `independent_qa`，按 R2 §5 `:189` 停在合法状态，不提问、不代签、不放宽判据。
