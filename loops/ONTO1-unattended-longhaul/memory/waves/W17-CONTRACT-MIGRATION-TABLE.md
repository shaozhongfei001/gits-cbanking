# W17｜合同先行链对照表（提交 `b72b8bb2`）

## 1. 合同源变更前后（唯一注册入口 `specs/CONTRACT_INDEX.yaml`）

| 合同 ID | 变更前 `authority_source` | 变更后 `authority_source` | `migration_status` 前 → 后 |
|---|---|---|---|
| `CTR-DATA-002` | `specs/data/src-edwcrm-cust-base.v0.1.json` | `../Leibniz-KERT/specs/ontology/gits-cbanking/specs/data/src-edwcrm-cust-base.v0.1.json` | `pending_kert_landing` → `superseded_by_kert` |
| `CTR-MAP-001` | `specs/data/customer-source-mapping.r2rml.ttl` | `../Leibniz-KERT/specs/ontology/gits-cbanking/specs/data/customer-source-mapping.r2rml.ttl` | `pending_kert_landing` → `superseded_by_kert` |
| `CTR-DATA-003` | `specs/data/src-oracle-metric-ontology.v0.1.json` | `../Leibniz-KERT/specs/ontology/gits-cbanking/specs/data/src-oracle-metric-ontology.v0.1.json` | `pending_kert_landing` → `superseded_by_kert` |
| `CTR-DATA-004` | `specs/data/oracle-seed-claims.v0.1.json` | `../Leibniz-KERT/specs/ontology/gits-cbanking/specs/data/oracle-seed-claims.v0.1.json` | `pending_kert_landing` → `superseded_by_kert` |

- `migration_target=Leibniz-KERT` / `migration_adr=ADR-0018` / `generated` 目标路径 / `compatibility` 均未改。
- `CTR-ONTO1-ABOX-001.note` 事实同步：删除「四条既有 `migration_status` 保持 `pending_kert_landing`」旧表述，登记 W17 已按 F-03 推进为既有落地态。
- 落地态词表**回源**（非新造）：`docs/architecture/ADR-0018-oracle-data-understanding-migration-to-kert.md:127`「待 KERT 侧能力交付且 `P38` 完成后，再由独立提交将 `migration_status` 推进为 `superseded_by_kert`」；`loops/P38-oracle-deprecation/EVIDENCE.md:76`「推进为 `superseded_by_kert` 待 Gate 执行」。F-03 点名授权执行该独立提交。

## 2. 内容一致性与生成链（哈希可复算）

| 合同 | KERT 副本 sha256（前 16 位） | GITS 原源 / `manifest.source_hashes` |
|---|---|---|
| `CTR-DATA-002` | `66663cb6f38d9774` | 三者一致 |
| `CTR-MAP-001` | `f873a85266b45c9e` | 三者一致 |
| `CTR-DATA-003` | `8ece8c9ab2c80e27` | 三者一致 |
| `CTR-DATA-004` | `201a6e1b0a30a148` | 三者一致 |

- `generated/` 全程只经 `make generate` 重算；`generated/manifest.json.source_hashes` 因源内容一致保持原值，`generated/contract-catalog.json` 随 `authority_source` 同步；生成物 `0444` 只读。
- 命令证据：`evidence/W17-generate-20261216T151353Z.log`、`W17-check-20261216T151353Z.log`、`W17-contract-verify-20261216T151353Z.log`，均 `EXIT_CODE=0`；`make check` 仍 22/23 通过 + 1 项 `gate-injection-tests` INCONCLUSIVE、`READINESS NOT MET: ['semantic-consumption']`，不得计为通过。

## 3. 历史波次口径同步（W10 先例）

- 15 个历史波次测试（`W1`~`W15`）的「四条 `migration_status` 未改」不变式断言同步为**W17 授权终态** `superseded_by_kert`，判据与期望值（`== 4`）不变；仅测试口径变更，非实现回归、非放宽判据。
- `memory/waves/W2-artifacts.json.artifact_revisions` 逐文件追加 15 条 W17 revision（`previous_sha256` / `current_sha256` 可复算、`authority=OWNER_OVERRIDE_20261216_FINAL (授权文档 §10 / F-03)`）；原 `artifacts` 冻结哈希保留不动，`W2-readiness-test.py:48-58` 的「冻结哈希一致或已登记 revision」链成立。

## 4. 证据链与未闭口披露

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `W17-PLAN.md`、`W17-contract-migration-test.py` |
| 红测 / 复跑绿 | `evidence/W17-ITER-red-contract-migration-20261216T151327Z.log`（exit 2, 22/34）、`W17-ITER-green-*.log` |
| 失败登记 | `FAILURES.md` 20261216T151327Z 段 |

如实声明：合同源变更属 F-03 `GRANTED` 的**工程动作**，按建议页 §3「不得据以宣称权威迁入已生效」；投影仍 `NOT_EFFECTIVE`，双侧钉值门禁、独立判定、生效登记分别留 W18/W19/W20。`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、`e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` BLOCKED（F-06 `DEFERRED`）、生产就绪 `NO`、索引 `INDEX_ABSENT` 一律不得计为通过。不代签、不冒充人类/委员会/四 Owner、不放宽 `qa_attest.py`、不提升 `gate_state.current`、不启用隔离资产、不手改 `generated/`、不改 45 份 KERT 只读副本原文。
