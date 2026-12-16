# W14｜Plan（独立智能体复核 W11~W13 证据链 + 目标态合法收口）

## Goal

以**独立智能体角色**（`independent-qa-agent`，与 `implementation_actor=tech_lead` 及本会话此前的 `adapter-engineer` 实现角色不同）复核 W11~W13 新增证据链，出具 `AGENT_ISSUED` 独立复核报告与判定记录，明确回答「最终目标（选项 B：L1 A-Box 权威正式迁入 Leibniz-KERT）是否生效」，并把剩余人类门 / 独立判定条件逐项落盘，按 R2 §5 `:182,189` 停在合法状态。本波只做独立复核与判定记录，**不改实现代码、不改合同源、不改门禁状态**。

## 角色切换声明（senior-workflow）

- 显式切换 `adapter-engineer`（W11~W13 实现侧，`parallel_allowed` 内）→ `independent-qa-agent`（判定角色，Baton holder=`independent_qa`，在 `parallel_allowed` 内且 `ROLE_BOARD.roles.independent_qa_agent.status=active`）。
- 切换时重新确认：`STATE.json`（`status=qa_pass`、`qa_actor=independent-qa-agent`、`blocked=false`、`current_phase=w13_runtime_abox_evidence`）、`EVIDENCE.json.independent_qa`、`ROLE_BOARD.baton`、`NEXT_SESSION.holder`、`loops/ONTO1-ontology-split/LOOP.yaml` 的 `gate_state.current=DESIGN_APPROVED`。
- 同一会话不混用判定与实现角色：本波不作实现、不代判 S5 语义验收、不冒充人类/委员会/四 Owner。

## 依据与回源

- 授权：`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:155-167`（§9 `OWNER_OVERRIDE_20261216_SCOPE_QA`）与回执 `scope_qa_override_record`；§9 `:164` 独立智能体口径、`:167` 非声明。
- 既有独立复核：`evidence/INDEPENDENT-QA-AGENT-REPORT.md`、`memory/waves/W10-INDEPENDENT-AGENT-DECISION.md`（`AGENT_ISSUED`，判定范围限定为「证据链完整性 + 独立角色 Gate 判定」）。
- 生效路径：`../Leibniz-KERT/specs/ontology/PROVENANCE.md` §4（已批准 ADR → `CONTRACT_INDEX.yaml` 的 `authority_source`/`migration_status` → `make generate`/`make check` → 独立 QA 与消费方钉值重钉；且需先解决「独立契约库」方向与 KERT「不建立第二份本体权威」冲突）。
- 机读通道：`scripts/qa_attest.py:20-56`（`state=ready_for_independent_qa`、`--actor != implementation_actor`、仓内证据、`loop_guard --evidence-only` PASS）；本波**不重跑** `qa_attest.py`（`STATE.json.status=qa_pass` 已越该通道前置），不放宽任何条件。
- 波次证据：`W11-SHACL-NATIVE-TABLE.md`、`W12-CONTRACT-FIRST-TABLE.md`、`W13-RUNTIME-ABOX-TABLE.md` 与 `evidence/W1x-*` 红/绿日志。

## 产物

| 对象 | 动作 |
|---|---|
| `evidence/W14-INDEPENDENT-REVIEW-REPORT.md` | 独立复核报告：W11~W13 红测/复跑绿/证据齐/红线保留逐项复核、目标态生效条件核对、未闭口披露 |
| `memory/waves/W14-INDEPENDENT-DECISION.md` | `AGENT_ISSUED` 独立判定记录（判定目标态未生效 + 剩余条件清单；不冒充人类签署页） |
| `memory/waves/W14-PLAN.md` / `W14-independent-review-test.py` | 波次 ITER 计划与验收红测 |
| `evidence/W14-*` | 复核命令证据、波次红/绿日志 |

## 预期红测与判据

`W14-independent-review-test.py` 首跑 RED（exit 2）：独立复核报告、判定记录、复核命令证据、波次红测登记/复跑绿、收口披露缺失；不变式（`qa_attest.py` 哈希未变、`EVIDENCE.json.independent_qa` 未被改写、`gate_state.current` 未再提升、`owner_activated`/`wave_0` BLOCKED、hard veto 三行、`agent_must_not`、人类签名字段为空、五合同、四条 `migration_status`、独立判定载体哈希、scope 白名单、基线 T-Box 哈希）已 PASS。先写 `FAILURES.md` → 独立复核（重跑最小受影响检查 + 14 波全量复跑）→ 出具报告与判定记录 → 复跑原测试绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

独立智能体以**自身角色身份**出具报告与判定记录，**不冒充**人类、委员会或四 Owner；不填 `signedBy` / `attendees[].name` / `namedIndependentQA`、不伪造签署页；不跑/不改 `qa_attest.py`、不记新的 `QA_PASS`、不提升 `gate_state.current`（A-09 上限 `DESIGN_APPROVED`）、不解锁 `owner_activated`、不记 `ARCHITECTURE_COMMITTEE_APPROVED`、不签发国标符合性声明、不启用隔离资产、不手改 `generated/`、不宣称生产就绪或选项 B 生效。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律不得计为通过；`INDEX_ABSENT` 如实声明。
