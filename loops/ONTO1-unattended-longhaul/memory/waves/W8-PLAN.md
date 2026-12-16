# W8｜Plan（Owner 点名授权落盘 + scope 扩到运行时模块）

## Goal

把 Owner 本轮两项点名授权（① 扩大 `LOOP.yaml.scope.include` 到运行时模块；② 由独立智能体角色完成签署与判定）**落盘覆盖**，注册独立智能体角色，为 W9 运行时实现与 W10 独立角色判定建立合法入口；红测→复跑绿。

## 依据与回源

- Owner 决议原话：「继续推进最终目标，需要你决定的是：授权扩大 LOOP.yaml.scope.include 到运行时模块，授权由独立智能体角色完成上述签署与判定」。权威级 1（`AI_GUIDE.md:3-11`；`specs/BASELINE_INDEX.yaml:6-13`）；R2 §9 `:247`「不代改治理判据（**除已点名授权**）」。
- 覆盖对象：`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §3.2(1)（`QA_PASS` 与独立 QA 具名不可委派）、§6/§8「仍有效的红线：不代签、不记 `QA_PASS`」、`loops/ONTO1-ontology-split/LOOP.yaml:70-76` `owner_final_resolution_20260921.agent_must_not` 的「充当独立 QA」「代替 Owner 或委员会签署」两条。
- 覆盖方式沿用 `OWNER_OVERRIDE_20261216` 的**落盘覆盖，不是静默忽略**：原条款文本不删除、不改写；新增决议段与回执字段显式记录覆盖关系。
- 不可覆盖（仍有效）：`ONTO1-三方评审召集规则-DRAFT.md:36,62,79` hard veto 原文；`generated/` 只读；不启用隔离资产；不发明状态词汇；不填人类姓名/不伪造人类签名（`authorization-receipt.CANDIDATE.json.signedBy`、`attendees[].name` 保持 null）；`role_holders` 中 PSO/ICO 正式 holder 仍为项目 Owner。
- 判定通道：`scripts/qa_attest.py:20-56`（仅 `state=ready_for_independent_qa`、`--actor != implementation_actor`、证据文件在仓内、`loop_guard --evidence-only` 通过才写 `independent_qa`）；`scripts/loop_guard.py:144-148,255-263`（review 状态要求独立 Baton holder 与 QA 证据哈希）。
- 运行时缺口回源：`../Leibniz-KERT/specs/ontology/PROVENANCE.md:66`（运行时 A-Box 个体 0、`SemanticQueryPort` 生产装配无 bean、5 条 `semanticQueries` 从未执行）；`modules/semantic-runtime/src/main/java/com/gien/gits/semantic/RegisteredSemanticQueryCatalog.java:14-27`。

## 产物

| 对象 | 动作 |
|---|---|
| 授权文档 §9 | 新增 `OWNER_OVERRIDE_20261216_SCOPE_QA` 覆盖登记（决议原话、覆盖对象、非代签声明、仍有效红线） |
| `memory/authorization-receipt.CANDIDATE.json` | 新增 `scope_qa_override_record`（不覆盖既有 `override_record`；`signedBy`/`attendees[].name` 不变） |
| `LOOP.yaml.scope.include` | 追加 `modules/semantic-runtime/**`、`apps/api/**`、`adapters/**`、`loops/ONTO1-ontology-split/LOOP.yaml`（门禁提升的可执行入口） |
| `memory/ROLE_BOARD.yaml` | `parallel_allowed` 增加 `independent-qa-agent`；`roles.independent_qa_agent` 登记 `gate_review` |
| `memory/waves/W8-scope-override-test.py` / `W8-PLAN.md` / `evidence/W8-*` | 波次红测、复跑绿、命令证据 |

## 预期红测与判据

`W8-scope-override-test.py` 首跑 **RED（exit 2）**：§9 决议段、回执字段、scope 扩展、角色注册、命令证据、红测登记缺失；不变式（hard veto 三行、`agent_must_not` 原文、人类签名字段、未记 `QA_PASS`、`gate_state.current`）PASS。先写 `FAILURES.md` → 落盘 → `make check` → 复跑绿。max_attempts 取 3（严于 `LOOP.yaml:46` 的 5）；无 ITER 红测不得 ACCEPT。

## 边界

本波只做授权落盘与 scope/角色注册，**不实现运行时代码、不记录 `QA_PASS`、不提升 `gate_state.current`、不宣称选项 B 生效**；独立智能体须以自身身份出具判定/回执，不冒充人类或委员会。
