# W18｜双侧钉值可执行门禁与回滚复核对照表（提交 `b72b8bb2`）

## 1. W7 → W18 升级对照（P10 处置）

| 维度 | W7 `W7-rollback-rehearsal.py` | W18 `W18-dual-pin-gate.py` |
|---|---|---|
| 性质 | `SIMULATION_ONLY`，只重放候选钉值 | `GATE_MODE=EXECUTABLE`，读取双侧真实文件 |
| 输入 | `layer-L1.json` + `projection-L1-GITS.json` 的 6 个字段 | 上述两者 + KERT `L1-ABOX-AUTHORITY.json` / `MANIFEST.json` + `generated/contract-catalog.json` / `manifest.json` |
| 跨仓校验 | 无（不校验 KERT 侧实物） | 4 条 KERT `authority_source` 磁盘可达、4 组 `source_hashes` 与副本实测一致、4 组 KERT `MANIFEST.json.items[].sha256` 与实测一致 |
| 失败判定 | 布尔 `DRIFT_DETECTED` | 10 类**具名拒绝码**，每项变异复验逐一检出 |
| 回滚复核 | 候选钉值轨迹 | 双侧真实钉值轨迹 + 两次重放 `TRACE_SHA256` 一致 |

## 2. 具名拒绝码与变异复验（`W18-dual-pin-gate-20261216T151744Z.log` 全部 `DETECTED=True`）

| 具名码 | 触发条件 | 变异方式 |
|---|---|---|
| `GITS_VERSION_IRI_MISMATCH` | 投影 `versionIRI` ≠ 层 `versionIRI` | 投影改指 `…/l1/mutated` |
| `GITS_CONTENT_HASH_MISMATCH` | 投影 `contentHash` ≠ 层 `contentHash` | 投影哈希置 64 个 `0` |
| `AUTHORITY_ENTITY_MISMATCH` | 投影/层/KERT 三方 `authorityEntity` 不一致 | KERT 权威实体置 `MUTATED_AUTHORITY_ENTITY` |
| `HOSTING_REPO_MISMATCH` | KERT `hostingRepo` 非 `Leibniz-KERT` 或投影自居权威 | KERT `hostingRepo` 置 `gits-cbanking` |
| `CONSUMER_BINDING_MISMATCH` | 投影 `consumerBinding` ≠ KERT `projection.consumerBinding` | 置 `MUTATED_CONSUMER_BINDING` |
| `ENDPOINT_BINDING_MISMATCH` | 投影 `endpointBinding` ≠ KERT `projection.endpointBinding` | 置 `MUTATED_ENDPOINT_BINDING` |
| `PROJECTION_TARGET_MISMATCH` | 投影 `projectionOf` ≠ KERT `contractId` | 置 `CTR-MUTATED` |
| `KERT_AUTHORITY_SOURCE_MISSING` | `contract-catalog.json` 的 KERT 源磁盘不可达 | 首个源改指 `MISSING.json` |
| `SOURCE_HASH_DRIFT` | `manifest.source_hashes` ≠ KERT 副本实测 sha256 | 首条哈希置 64 个 `0` |
| `KERT_MANIFEST_HASH_DRIFT` | KERT `MANIFEST.json.items[].sha256` ≠ 实测 | 首条哈希置 64 个 `0` |

正例 `FINDINGS=[]`；`KERT_AUTHORITY_SOURCE_COUNT=4`、`KERT_MANIFEST_PIN_COUNT=4`；`REPLAY_DETERMINISTIC=True`、`ROLLBACK_CONSISTENT=True`、`NO_ENDPOINT_CALLS=True`、`TRACE_SHA256=a2715a384c0b5dcd521fd6a78169546f0882b4524141d0175401ac49ad5885ee`。

## 3. 证据链

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `W18-PLAN.md`、`W18-dual-pin-test.py` |
| 门禁脚本 | `W18-dual-pin-gate.py` |
| 门禁证据 | `evidence/W18-dual-pin-gate-20261216T151744Z.log`（`EXIT_CODE=0`） |
| 命令证据 | `evidence/W18-check-20261216T151749Z.log`（`make check` exit 0；仍 22/23 + 1 INCONCLUSIVE、`READINESS NOT MET: ['semantic-consumption']`） |
| 红测 / 复跑绿 | `evidence/W18-ITER-red-dual-pin-20261216T151701Z.log`（exit 2, 16/26）、`W18-ITER-green-*.log` |
| 失败登记 | `FAILURES.md` 20261216T151701Z 段 |

## 4. 未闭口披露

本波只建立**可执行门禁载体**：不连真实端点、不改 `specs/` 合同源 / `generated/` / 45 份 KERT 只读副本 / `MANIFEST.json` 原文 / `evidence/gk-ke-semantic-consumption/observations.json`；`e2e-owner` 回滚复核属 W19 独立判定（`W7-S4-REHEARSAL-TABLE.md` 口径）。门禁通过**不等于** S4 消费切换生效、投影生效或选项 B 生效。`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE（F-08：如实披露、不计入生效判据）、CQ/R 15 项 `NOT_EVALUATED`、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE`、`owner_activated` BLOCKED（F-06 `DEFERRED`）、生产就绪 `NO`、索引 `INDEX_ABSENT` 一律不得计为通过。不代签、不冒充人类/委员会/四 Owner、不放宽 `qa_attest.py`、不提升 `gate_state.current`、不启用隔离资产。
