# ONTO1-unattended-longhaul｜Handoff

| 项 | 状态 |
|---|---|
| 交付对象 | 以dispatch和LOOP为准 |
| 开发自检 | `DEV_SELF_CHECK` 口径的波次红测/复跑绿证据齐（10 波全绿）；未登记治理签署 |
| 独立QA | `PASS`（`independent-qa-agent`，经 `scripts/qa_attest.py`，`EVIDENCE.json.independent_qa.status=pass`） |
| 生产就绪 | `NO` |

## 交付物（2026-12-16 R2 启动会话收工）

- `memory/waves/W0-PLAN.md`：本波 PLAN / 合同影响面 / 预期红测 / max_attempts / ACCEPT 判据
- `memory/waves/W0-ITER.md` + `EVIDENCE.json`：三门禁实际 attempt、命令、退出码、证据哈希
- `evidence/`：两项 ITER 红测原始输出 + 三门禁原始输出
- `FAILURES.md`：两条"失败先记录"，含 Loop ID / Gate / 提交哈希 / 证据文件 / 分类 / 下一动作
- `memory/MODEL_ROUTING.md`：triage 分档（`hy4std` / `hy4flash`）与回源摘要
- `memory/INDEX_BASIS.md`：候选影响面（不可用）+ 12 条 `文件:行` 回源结论
- `memory/BLOCKED.md`：S1.5 `HUMAN_GATE` 停止登记与建议人类动作

## 开放项与禁止声明

- 开放项：T-8 数据平台方书面同意回执、已批准 ADR、数据所有者授权、点名授权启动 S1 及以后开发、`QA_PASS` 独立自然人具名、四 Owner 分域签署、形态 A 的 24h 四载体更新/门禁提升。
- 交付状态：`开发自检 PENDING` / `独立QA PENDING` / `生产就绪 NO`；本波**未 ACCEPT**，未记任何治理 PASS 签署。
- 不得将开发自检写成QA、真实E2E、客户验收或生产冻结；不得据门禁执行结果宣称选项 B 权威迁移或投影合同已生效。

## W3~W5 追加交付物（候选 Proposal，未作治理 Gate ACCEPT）

- 合同源：`specs/ontology/l1-abox-authority.schema.json`、`specs/ontology/layer-publication.schema.json`、`specs/semantic/task-type-scheme.ttl`、`specs/ontology/shapes/l1-abox-authority.shacl.ttl`、`specs/ontology/instances/layer-L{1,2,3,4}.json`、`specs/ontology/examples/l1-abox-{positive,negative}.json`；注册条目 `CTR-ONTO1-ABOX-001`、`CTR-ONTO1-LAYERS-001`、`CTR-ONTO1-SKOS-001`、`CTR-ONTO1-SHACL-001`（均 `CANDIDATE`）。
- 跨仓与 ADR：`../Leibniz-KERT/specs/ontology/l1-abox-authority/{L1-ABOX-AUTHORITY.json,LANDING.md}`（`NOT_EFFECTIVE`）、`docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md`（不代签）。
- 波次证据：`memory/waves/W3~W5-PLAN.md` 与三个 `*-test.py`、`W5-fixture-validator.py`、`W5-ACCEPTANCE-TABLE.md`；`evidence/W3-*`、`W4-*`、`W5-*` 红测/复跑/命令日志；`FAILURES.md` 与 `EVIDENCE.md` 已追加导航。
- 交付状态不变：`开发自检 PENDING` / `独立QA PENDING` / `生产就绪 NO`。`semantic-consumption` 就绪缺口、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED` 一律不计为通过；W6 继续按最终目标推进。

## W6 追加交付物（候选 Proposal / 投影 NOT_EFFECTIVE）

- `specs/ontology/l1-abox-projection.schema.json`、`CTR-ONTO1-PROJECTION-001`、`generated/ontology/l1-abox-projection.schema.json`、正负例夹具、`specs/ontology/instances/projection-L1-GITS.json`。
- `memory/waves/W6-PLAN.md`、`W6-S4-CONSUMPTION-TABLE.md`、`W6-projection-validator.py`、`W6-consumption-test.py`；`evidence/W6-*` 红测/复跑/命令日志。
- 交付状态仍为 `开发自检 PENDING` / `独立QA PENDING` / `生产就绪 NO`；S4 处置表所有钉值/绑定/回滚步骤 `NOT_EVALUATED`，投影生效登记属 `HUMAN_GATE`；W7 继续 scope 内推进。

## W7 追加交付物（候选 Proposal / SIMULATION_ONLY）

- `memory/waves/W7-PLAN.md`、`W7-rollback-rehearsal.py`、`W7-S4-REHEARSAL-TABLE.md`、`W7-s4-test.py`；`evidence/W7-*` 红测/复跑/演练/门禁日志。
- 交付状态仍为 `开发自检 PENDING` / `独立QA PENDING` / `生产就绪 NO`；`e2e-owner` 复核未发生，投影仍 `NOT_EFFECTIVE`，剩余最终目标项见 `memory/BLOCKED.md` 末段。

## W8~W10 追加交付物（Owner 点名授权后）

- W8：授权文档 §9 `OWNER_OVERRIDE_20261216_SCOPE_QA`、回执 `scope_qa_override_record`、`LOOP.yaml.scope.include` 四项扩展、`ROLE_BOARD.independent_qa_agent`、`W8-scope-override-test.py` 与 `W8-*` 证据。
- W9：`apps/api` 的 `SemanticQueryConfig.java` / `SemanticQueryConfigTest.java`（JUnit 2/2 绿）、`W9-runtime-chain-test.py`、`W9-*` 红绿/门禁证据。
- W10：`evidence/INDEPENDENT-QA-AGENT-REPORT.md`、`memory/waves/W10-INDEPENDENT-AGENT-DECISION.md`（`AGENT_ISSUED`）、`W10-qa-attest-*`、`W10-check-*`、`W10-ITER-*`、`W10-FINAL2-retest-*`（10 波全绿）、`W2-artifacts.json.artifact_revisions`（旧冻结哈希保留）。
- 终态：`state=qa_pass`、`qa_actor=independent-qa-agent`、`gate_state.current=DESIGN_APPROVED`（A-09 上限）、Baton `independent_qa`；`owner_activated` / `wave_unlock` 仍 BLOCKED，`生产就绪 NO`。未闭合项见 `memory/BLOCKED.md` 末段，一律不计为通过；独立智能体以自身身份出具，不冒充人类或委员会。

## W21 收工交接（20261216T152805Z，Owner 点名授权后）

- Owner「我同意授权，完成生效侧的全部内容」→ `OWNER_OVERRIDE_20261216_FINAL` 采纳最小组合；W16~W21 连续无人值守完成并收口，每波 PLAN → ITER 红测 → 修复 → 复跑绿 → 证据 → 收工，无 ITER 红测未 ACCEPT。
- 交付：授权覆盖登记与正式回执、ADR 点名批准与 KERT 方向裁决、合同先行链（KERT 权威源 + 既有落地态）、双侧钉值可执行门禁、`AGENT_ISSUED` 独立判定、投影/KERT 权威实例生效登记与消费方钉值重钉、F-06/F-07 收口登记、最终独立复核、20 波最终全量复跑全绿。
- 终态：`STATE.json.status=qa_pass` / `current_phase=w21_closure_complete` / `blocked=false`、`ROLE_BOARD.baton.wave=W21`、Baton `holder=independent_qa` 未交接、`gate_state.current=DESIGN_APPROVED`。`FINAL_REVIEW_VERDICT=EFFECTIVITY_REGISTERED_WITHIN_AUTHORIZED_SCOPE_ACTIVATION_DEFERRED`。
- **唯一未解锁人类门**：F-06 `DEFERRED`（四 Owner 分域激活签署与 `owner_activated` 解锁），需 Owner 本人签署页 14 或明确 §9 点名覆盖；AI 不代签、不解锁。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律不计为通过；索引 `INDEX_ABSENT`；不宣称 S5 验收通过或生产就绪。
