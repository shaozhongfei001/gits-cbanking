# W16｜Plan（Owner 点名授权落盘覆盖登记 + 回执正式化）

## Goal

Owner 于本会话点名授权「我同意授权，完成生效侧的全部内容」，采纳 `ONTO1-FINAL-TARGET-EFFECTIVITY-AUTH-01` §4.1 的**最小采纳组合**与 §4.2 点名授权句式。本波以 `OWNER_OVERRIDE_20261216_FINAL` 做**落盘覆盖登记**（原条款文本 PRESERVED）、把预填回执**候选**转为**正式授权回执**、登记目标形态 ADR 的批准方式、在 KERT 侧登记「选项 B 优先」的方向冲突裁决，并同步 Loop 状态。授权后按建议页 §5 的 W16~W21 顺序连续无人值守执行，清单内不再请示。

## 角色与依据

- 角色：延续 `independent-qa-agent`（独立复核/登记角色；Baton `holder=independent_qa` 未交接，`parallel_allowed` 内 active）。AI 只做**登记与工程动作**，不冒充人类、委员会或四 Owner，**不代填** `signedBy` / `attendees[].name` / `namedIndependentQA`。
- 授权依据：Owner 会话原话「我同意授权，完成生效侧的全部内容」（2026-12-16），落在授权文档 §10 决议段；marker `OWNER_OVERRIDE_20261216_FINAL`（建议页 §4.2 提供的命名）。
- 权威级 1：`AI_GUIDE.md:3-11`、`specs/BASELINE_INDEX.yaml:6-13`；R2 §9 `:247`「不代改治理判据（**除已点名授权**）」。
- 覆盖方式回源：授权文档 §6（`OWNER_OVERRIDE_20261216`）与 §9（`OWNER_OVERRIDE_20261216_SCOPE_QA`）的**落盘覆盖，不是静默忽略**先例；`ONTO1-三方评审召集规则-DRAFT.md:36,62,79` hard veto 三行、`forbidden_now` 八条、`agent_must_not` 五条、`role_holders` 原文不删不改。
- 生效路径回源：`../Leibniz-KERT/specs/ontology/PROVENANCE.md` §4；`docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md` §3/§4/§5/§6；`loops/ONTO1-unattended-longhaul/memory/authorization-receipt.FINAL-TARGET.CANDIDATE.json`。
- 红线：`AI_GUIDE.md:13-22`、`AGENTS.md`、`.codebuddy/rules/workspace/RULE.mdc` §2-4、`loop-shared-memory`（每波 PLAN → ITER → max_attempts；无 ITER 红测不得 ACCEPT）。

## 授权范围口径（回执正式值）

| 授权项 | 值 | 说明 |
|---|---|---|
| F-01/F-02/F-03/F-04/F-05/F-07/F-08 | `GRANTED` | F-04 限建议页点名范围、F-05 沿用 §9 独立智能体口径、F-07 不新设上限（`DESIGN_APPROVED`）、F-08 取「如实披露、不计入生效判据」 |
| F-06 | `DEFERRED` | 四 Owner 分域激活签署 + `owner_activated` 解锁属人类签署；Owner 本次未点名 §9 覆盖为独立智能体判定记录，故保持 `DEFERRED`，不解锁、不伪造姓名与签名 |
| 建议页 §3 DEFERRED 项 | `DEFERRED` | 真实 LLM 凭据/观测、隔离资产、索引刷新、生产激活、国标符合性声明不扩大授权面 |

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W16-PLAN.md` / `W16-authorization-landing-test.py` | 波次 ITER 计划与验收红测 |
| `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §10 | Owner 点名决议登记段（marker、原话、覆盖对象/方式/位置、非声明） |
| `memory/authorization-receipt.FINAL-TARGET.json` | 正式授权回执（候选文件 `*.CANDIDATE.json` 保留不覆盖） |
| `docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md` | 状态登记为 Owner 点名批准（批准方式：会话点名，签署栏仍空、AI 不代签） |
| `../Leibniz-KERT/specs/ontology/OWNER-AUTHORIZATION-LANDING.md` | KERT 侧方向冲突裁决与生效路径覆盖登记（既有只读副本与 PROVENANCE.md 原文不动） |
| `STATE.json` / `memory/BLOCKED.md` / `SHARED_MEMORY.md` / `EVIDENCE.md` / `memory/NEXT_SESSION.md` / `memory/ORCHESTRATOR.md` | 状态、阻塞、共享记忆与证据同步 |
| `memory/waves/W16-AUTH-LANDING-TABLE.md` / `evidence/W16-*` | 载体表、红/绿、`make check` 命令证据 |

## 预期红测与判据

`W16-authorization-landing-test.py` 首跑 RED（exit 2）：§10 决议段、正式回执、ADR 批准登记、KERT 侧裁决页、STATE 相位、命令证据、红测登记与复跑绿留证缺失；不变式（候选回执仍 `CANDIDATE`、hard veto 三行、`agent_must_not` 五条、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`gate_state.current` A-09 上限、`owner_activated`/`wave_0` BLOCKED、五合同、四条 `migration_status` 历史态或 W17 授权终态、`qa_attest.py` 通道、独立判定载体哈希、基线 T-Box 哈希、scope 白名单、人类签名字段为空）已 PASS。先写 `FAILURES.md` → 落登记段/正式回执/ADR/KERT 页 → `make check` → 原测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

不填 `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA`、不伪造签署页 14、不冒充委员会、不记 `ARCHITECTURE_COMMITTEE_APPROVED`、不放宽 `scripts/qa_attest.py:20-56` 通道、不提升 `gate_state.current` 超 A-09 上限、不解锁 `owner_activated`、不启用隔离资产、不手改 `generated/`、不用 `git add .`、不宣称生产就绪。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律如实披露、不得计为通过；`INDEX_ABSENT` 如实声明。本波不改 `specs/CONTRACT_INDEX.yaml` 的 `authority_source` 与 `migration_status`（留 W17 合同先行链）。
