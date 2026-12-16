# W6｜Plan（消费切换候选材料：授权投影合同、双侧钉值、回滚处置表）

## Goal

在 `LOOP.yaml.scope.include` 内把选项 B 的**消费侧**补齐为可机读候选 Proposal：L1 A-Box 授权投影合同、正负例夹具、GITS 侧投影实例、S4 消费切换（双侧钉值 / 回滚预案）候选处置表，并跑通合同先行链与门禁复验；红测→复跑绿。

## 依据与回源

- `docs/dispatch/ONTO1-长程无人值守开发流程提示词-V1.0-CANDIDATE.md` §3 `:144`（S4 产物 `EndpointBinding`/`ConsumerBinding`、双侧钉值、KERT 侧 L1 A-Box 权威实例、投影合同生效登记；`owner_activated` 仍 BLOCKED）、§9 `:247`（未取得 T-8 与已批准 ADR 前不得宣称权威已迁入或投影生效）。
- `specs/ontology/l1-abox-authority.schema.json:85-95`（`projection`：`consumerBinding`/`endpointBinding`/`asOf`；GITS 侧只持授权投影）。
- `specs/ontology/layer-publication.schema.json:17-32`（`versionIRI` + `contentHash` 双侧钉值，`latest` 不作生产钉值）。
- `modules/semantic-runtime/src/main/java/com/gien/gits/semantic/SemanticQueryPort.java:3-8` 与 `FailClosedSemanticQueryGuard.java:8-25`（P20/SEC-005 只允许注册查询 ID，任意 SPARQL fail-closed）：本波**不改** `modules/`，只登记消费边界。
- `scripts/gk_ke_semantic_consumption.py:264-287` / `scripts/gate_injection_tests.py:141`：`semantic-consumption` 由独立执行者判定（G-1），AI 不代判；`gate-injection-tests` INCONCLUSIVE 不得计为通过。
- `AI_GUIDE.md:16` 合同先行；`.codebuddy/rules/backend-local/RULE.mdc` TDD 先红测；`W2-S15-GATE-TABLE.md:11`（S4 判定角色 `e2e-owner`，记录类型为证据登记）。

## 合同影响面（本波）

| 对象 | 动作 |
|---|---|
| `specs/ontology/l1-abox-projection.schema.json` + `CTR-ONTO1-PROJECTION-001` | 授权投影合同（`json_schema`，一条归一化目标，`status=CANDIDATE`） |
| `specs/ontology/examples/l1-abox-projection-{positive,negative}.json` | 正负例夹具（数据，不注册为合同） |
| `specs/ontology/instances/projection-L1-GITS.json` | GITS 侧候选投影实例（`NOT_EFFECTIVE` 口径，仅登记不生效） |
| `memory/waves/W6-S4-CONSUMPTION-TABLE.md` | S4 消费切换候选处置表：双侧钉值、回滚预案、`HUMAN_GATE` 披露、无证据一律 `NOT_EVALUATED` |
| `memory/waves/W6-projection-validator.py` / `W6-consumption-test.py` | 夹具/实例机读校验与波次验收红测 |
| `generated/**` | 只经 `make generate`；哈希由 `make check` 校验 |

## 边界（不得越界）

- 不写 `modules/` / `adapters/` / `apps/`（不在 `LOOP.yaml.scope.include`）；不改 `evidence/gk-ke-semantic-consumption/` 的独立判定；不改 `scripts/`。
- 不宣称选项 B 已生效、不登记投影合同生效、不提升 `gate_state.current`、不代签、不记 `QA_PASS`、不自造状态词汇（合同内 `status` 仅 `CANDIDATE`）、不启用隔离资产、不手改 `generated/`。
- `NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_EFFECTIVE` 一律不得当通过。

## 预期红测与判据

`W6-consumption-test.py` 首次运行应为 **RED（exit 2）**：合同条目、源/夹具/实例/处置表、命令证据与红测登记均缺失；不变式应 PASS。先写 `FAILURES.md` → 落合同源并注册 → `make generate` → `make check` → `make contract-verify` → 夹具校验器 → 复跑绿。max_attempts：R2 §3 S4 为 3、`LOOP.yaml:46` 为 5，按更严的 3 执行；每波 `PLAN → ITER 红测 → 定位 → 修复 → 复跑`，无红测不得 ACCEPT。
