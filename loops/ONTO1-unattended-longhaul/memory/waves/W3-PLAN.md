# W3｜Plan（合同先行链：L1 A-Box 权威合同落地）

## Goal

按 `OWNER_CONTINUE_20261216` 连续开发：把选项 B 的 L1 A-Box 权威定义作为**真实受控合同**落地到 `specs/`，注册唯一入口 `CONTRACT_INDEX.yaml`，跑 `make generate` → `make check`，用红测→复跑绿验证。

## 依据

- `docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md` §8（P1 scope 裁定 + P2 出口① AI 主导设计裁定）、§6、§7。
- `AI_GUIDE.md:16` 合同先行；`scripts/contract_pipeline.py:190-288`（`validate_index` / `compile_all` / `validate_json_schema`）。
- R2 §5 `:175-190`、§8 `:238-243`。

## 合同影响面（本波）

| 对象 | 动作 | 兼容级别 |
|---|---|---|
| `specs/CONTRACT_INDEX.yaml` | 新增 `CTR-ONTO1-ABOX-001` 条目（`status: CANDIDATE`，复用既有词汇） | `explicit_migration` |
| `specs/ontology/l1-abox-authority.schema.json` | 新建权威源（JSON Schema 2020-12，`type: object`） | 新增 |
| `generated/ontology/l1-abox-authority.schema.json` | 由 `make generate` 生成，**不手工编辑** | 归一化制品 |
| `generated/manifest.json` | 由 `make generate` 写入 source/generated 哈希 | 自动生成 |
| 四条既有 `migration_status` | **保持不变**（P2 出口①） | `versioned_mapping` |

## 预期红测

`W3-contract-chain-test.py` 首次运行应为 **RED（exit 2）**：决议 §8 已落但新合同条目、权威源、生成制品、generate/check 证据均缺失。先写 `FAILURES.md` → 落合同源 → `make generate` → `make check` → 复跑绿。

## max_attempts 与判据

- R2 §3 S1.5 上限 4；`LOOP.yaml:43` `max_attempts_per_gate=5`。
- ACCEPT 需「ITER 红测 + 复跑绿 + 证据齐 + Gate 判定通过」；无红测不得 ACCEPT。
- 不变式：不代签、不记 `QA_PASS`、不提升 `gate_state.current`、不删 hard veto 原文、不自造状态词汇、`generated/` 只读且哈希一致、不启用隔离资产。
