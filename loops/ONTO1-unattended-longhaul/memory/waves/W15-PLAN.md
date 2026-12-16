# W15｜Plan（最终目标生效：一次性授权建议 + 预填机读回执候选）

## Goal

响应 Owner「还是你提供建议，我来授权」：产出一张**候选建议页 + 一次性授权请求**（`docs/dispatch/`）与一份**预填机读回执候选**（`memory/`），把剩余 5 项生效前置、架构 Findings、点名授权项（F-01~F-08）、最小采纳组合、授权后执行顺序与不接受的授权形式一次备齐，供 Owner 点名授权。**本波不执行任何需要授权的动作、不改权威状态、不代签**。

## 角色与依据

- 角色：延续 W14 的 `independent-qa-agent`（独立复核/建议角色，Baton `holder=independent_qa`，`parallel_allowed` 内且 active）；出的是**候选 Proposal**，不是 Tech Lead 的实现动作、不是决议。
- 用户诉求：Owner 提供建议、由 Owner 授权；既有口径「AI 主导本体设计、人类不参与细节设计」「如果没有找出设计不合理的点，就无条件执行任务」不变。
- 格式回源：`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §1.1 授权项清单、§1.2 回执字段、§6/§9 落盘覆盖方式、§7 架构 Findings；`memory/authorization-receipt.CANDIDATE.json` 字段结构。
- 现状回源：`evidence/W14-INDEPENDENT-REVIEW-REPORT.md` §3（6 项生效前置，5 项「否」）与 §4（未闭口披露）；`../Leibniz-KERT/specs/ontology/PROVENANCE.md` §4 生效路径；`memory/BLOCKED.md` W14 最终收口。
- 红线回源：`AI_GUIDE.md:13-22`、`AGENTS.md`、`.codebuddy/rules/workspace/RULE.mdc` §2-4、`loop-shared-memory` 的「每波 PLAN → ITER → max_attempts；无 ITER 红测不得 ACCEPT」。

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W15-PLAN.md` / `W15-auth-proposal-test.py` | 波次 ITER 计划与验收红测 |
| `docs/dispatch/ONTO1-最终目标生效一次性授权建议-V1.0-CANDIDATE.md` | 现状量化、架构 Findings（P7~P12）、F-01~F-08 点名授权项、最小采纳组合、授权后执行顺序、不接受的授权形式、非声明 |
| `memory/authorization-receipt.FINAL-TARGET.CANDIDATE.json` | 预填回执候选（`PENDING_HUMAN_SIGNATURE`、`authorizationScope` 全 `PENDING`、`signedBy=null`、建议页哈希入 `artifacts`） |
| `evidence/W15-*` | 波次红/绿、`make check` 命令证据 |

## 预期红测与判据

`W15-auth-proposal-test.py` 首跑 RED（exit 2）：建议页、回执候选、命令证据、波次红测登记/复跑绿留证缺失；不变式（现有回执人类签名字段为空、五合同、四条 `migration_status`、`gate_state.current=DESIGN_APPROVED`、`owner_activated`/`wave_0` BLOCKED、hard veto 三行、`agent_must_not` 五条、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、独立判定载体哈希、形状/manifest 哈希、scope 白名单、基线 T-Box 哈希）已 PASS。先写 `FAILURES.md` → 落建议页与回执候选 → `make check` → 原测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

建议页与回执候选一律 `CANDIDATE` / `NOT_EFFECTIVE`，**不得**写成已生效决议或已批准 ADR；不改 `specs/CONTRACT_INDEX.yaml`（含 `authority_source` / 四条 `migration_status`）、不改 `specs/ontology/**` 合同源、不手改 `generated/`、不改 `loops/ONTO1-ontology-split/LOOP.yaml`、不改 `STATE.json` 的 `status`/`qa_actor`/`blocked`、不改 `EVIDENCE.json.independent_qa`、不改 `scripts/qa_attest.py`、不改 `evidence/gk-ke-semantic-consumption/`、不改既有 `authorization-receipt.CANDIDATE.json` 的任何签名字段；不填 `signedBy` / `attendees[].name` / `namedIndependentQA`、不冒充人类/委员会/四 Owner、不记 `QA_PASS`、不提升 `gate_state.current`、不解锁 `owner_activated`、不宣称选项 B 生效或生产就绪。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律如实披露、不得计为通过；`INDEX_ABSENT` 如实声明。
