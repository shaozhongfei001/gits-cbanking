# W5｜Plan（消费/验收层：SHACL 形状、正负例夹具、门禁验收）

## Goal

为 W3/W4 落地的合同补上**有牙齿的验证**：SHACL 形状合同、正负例夹具（正例通过 / 负例必然失败）、验收判定表、合同合规与索引门禁复验；红测→复跑绿。

## 依据

- `OWNER_CONTINUE_20261216`（授权文档 §8）；R2 §3 `:144-147`、§5、§8；`scripts/record_gate.py:97-100`（INCONCLUSIVE ≠ 通过）。
- `ONTO1-三方评审召集规则-DRAFT.md:26` 不引入新状态词汇；`AI_GUIDE.md:16` 合同先行。
- `.codebuddy/rules/backend-local/RULE.mdc` 合同测试 / TDD 先红测。

## 合同影响面（本波）

| 对象 | 动作 |
|---|---|
| `specs/ontology/shapes/l1-abox-authority.shacl.ttl` + `CTR-ONTO1-SHACL-001` | SHACL 形状合同（turtle，`generated: []`） |
| `specs/ontology/examples/l1-abox-positive.json` / `l1-abox-negative.json` | 正负例夹具（数据，不注册为合同） |
| `loops/ONTO1-unattended-longhaul/memory/waves/W5-fixture-validator.py` | 用 `jsonschema` 对生成制品做正反例校验（负例必须 FAIL） |
| `loops/ONTO1-unattended-longhaul/memory/waves/W5-ACCEPTANCE-TABLE.md` | CQ/R1~R9 验收判定表（无证据一律 `NOT_EVALUATED`） |
| `generated/**` | 只经 `make generate`；哈希由 `make check` 校验 |

## 预期红测

`W5-acceptance-test.py` 首次运行应为 **RED（exit 2）**。先写 `FAILURES.md` → 落夹具/形状/判定表 → `make generate` → `make check` → `make contract-verify` / `make index-gate-tests` → 复跑绿。

## max_attempts 与判据

- R2 §3 S5 上限 4；`LOOP.yaml:43` 5。
- 每波 PLAN → ITER 红测 → 定位 → 修复 → 复跑；无红测不得 ACCEPT。
- 不变式：不代签、不记 `QA_PASS`、不提升 `gate_state.current`、不删 hard veto 原文、不自造状态词汇、`generated/` 只读且哈希一致、不启用隔离资产；`NOT_EVALUATED` / `WAIVED_FOR_DEVELOPMENT` 不得当通过。
