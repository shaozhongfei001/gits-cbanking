# W10｜Plan（角色切换：独立智能体角色完成判定与回执）

## Goal

按 `OWNER_OVERRIDE_20261216_SCOPE_QA`（授权文档 §9）完成最终目标剩余的控制面动作：由**独立智能体会话**（`independent-qa-agent`，与 `implementation_actor=tech_lead` 不同）独立复核证据链、以自身角色身份出具判定与回执、经 `scripts/qa_attest.py` 写入 `independent_qa=pass`，并按 A-09 形式化触发条件完成门禁提升；红测→复跑绿。

## 角色切换声明（senior-workflow）

- 声明切换 `tech_lead`（Feature/实现侧）→ `independent_qa`（Baton holder）/ `independent-qa-agent`（独立智能体判定角色）；切换时重新确认 Loop 状态、Baton 与三门禁证据。
- `tech_lead` 只做交接（STATE / ROLE_BOARD / NEXT_SESSION），**不代判、不代签、不跑 `qa_attest.py`**；独立智能体自行复核、写报告、执行回执与判定记录。

## 依据与回源

- 授权文档 §9、回执 `scope_qa_override_record`；`scripts/qa_attest.py:20-56`（`state=ready_for_independent_qa`、`--actor != implementation_actor`、仓内证据、`loop_guard --evidence-only` PASS）；`scripts/loop_guard.py:144-148,255-263`。
- R2 §5 `:182,189`（ACCEPT 需 ITER 红测 + 复跑绿 + 证据齐 + Gate 判定；`HUMAN_GATE` 写 `BLOCKED.md` 停合法状态）；`W2-S15-GATE-TABLE.md:12-14`（S5/S6/S7 判定角色与记录类型）；A-09 `gateCeiling=DESIGN_APPROVED`（授权文档 `:35`、§9 门禁提升口径）。
- 既有 hard veto 原文（`ONTO1-三方评审召集规则-DRAFT.md:36,62,79`）与 `owner_final_resolution_20260921.agent_must_not` 五条原文不得改写；`role_holders`、`wave_unlock`、`no_premature_promotion` 不得伪造解锁或删除。

## 产物

| 对象 | 动作 |
|---|---|
| `evidence/INDEPENDENT-QA-AGENT-REPORT.md` | 独立智能体自行复核后出具的判定报告（含 `INDEPENDENT_QA_AGENT_VERDICT=PASS`、回源、未闭口披露） |
| `memory/waves/W10-INDEPENDENT-AGENT-DECISION.md` | 独立智能体以自身身份出具的判定/回执记录（不冒充人类、不填人类姓名），覆盖 §9 授权的签署与判定事项 |
| `EVIDENCE.json.independent_qa` / `STATE.json.qa_actor` | 仅经 `qa_attest.py` 写入 |
| `ROLE_BOARD.yaml` / `NEXT_SESSION.md` / `STATE.json` | Baton 交接至 `independent_qa`，状态 `ready_for_independent_qa` → `qa_pass` |
| `loops/ONTO1-ontology-split/LOOP.yaml` | 独立角色判定后按 A-09 上限提升 `gate_state.current`（不改 `forbidden_now` 之外的历史文本、`owner_activated` 仍 BLOCKED） |
| `memory/waves/W10-independent-test.py` / `evidence/W10-*` | 波次验收红测、回执日志、门禁日志 |

## 预期红测与判据

`W10-independent-test.py` 首跑 RED（exit 2）：独立报告/判定记录/回执/Baton 交接/门禁提升/`qa_attest` 证据均缺失；不变式（hard veto 三行、`agent_must_not` 原文、人类签名字段为空、五合同、四条 `migration_status`、基线 T-Box 哈希）PASS。先写 `FAILURES.md` → 角色切换交接 → 独立智能体复核与回执 → 门禁提升 → 既有波次测试口径同步 → 全量复跑绿。max_attempts 3。

## 边界

独立智能体以自身角色身份出具判定与回执，**不冒充人类、委员会或四 Owner**，不填 `signedBy` / `attendees[].name`、不伪造签署页；`qa_attest.py` 机读通道不放宽；不启用隔离资产、不手改 `generated/`、不发明状态词汇、不签发国标符合性表述、不把 `OWNER_REVIEW` 写成 `ARCHITECTURE_COMMITTEE_APPROVED`、不宣称 `owner_activated` 已解锁或生产就绪；`NOT_EVALUATED` / `INCONCLUSIVE` 不计为通过。
