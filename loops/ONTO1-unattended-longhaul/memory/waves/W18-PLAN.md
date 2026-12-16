# W18｜Plan（双侧钉值一致性可执行门禁 + 回滚预案可复现复核）

## Goal

按 `OWNER_OVERRIDE_20261216_FINAL` 的 F-04 / P10 与建议页 §5：把 W7 的 `SIMULATION_ONLY` 演练升级为**读取双侧真实文件的可执行门禁**，校验 `versionIRI` + `contentHash` 与 `EndpointBinding` / `ConsumerBinding` 在 GITS 投影侧与 KERT 权威侧一致，正负例与变异复验以具名拒绝码检出；并做回滚预案可复现复核。仍不连真实端点、不改 `evidence/gk-ke-semantic-consumption/` 独立判定载体。

## 角色与依据

- 角色：延续 `independent-qa-agent`（授权登记/门禁实现，Baton `holder=independent_qa` 未交接）。
- 授权：F-03 已把 4 条 `authority_source` 改指 KERT 侧同内容副本；F-04 授权「把 `EndpointBinding`/`ConsumerBinding`/`versionIRI`+`contentHash` 双侧一致性复现做成门禁」；F-08 `INCONCLUSIVE`/`NOT_MET` 如实披露、不计入生效判据。
- 回源：`memory/waves/W7-rollback-rehearsal.py`（`SIMULATION_ONLY`，只重放候选钉值）；`W6-S4-CONSUMPTION-TABLE.md`；`W7-S4-REHEARSAL-TABLE.md`（演练 ≠ S4 消费切换生效 ≠ `e2e-owner` 复核）；`specs/ontology/instances/layer-L1.json`、`projection-L1-GITS.json`；`../Leibniz-KERT/specs/ontology/l1-abox-authority/L1-ABOX-AUTHORITY.json`、`MANIFEST.json`；`generated/manifest.json` / `generated/contract-catalog.json`。
- 红线：`AI_GUIDE.md:13-22`；`loop-shared-memory` 每波 PLAN → ITER → max_attempts；无 ITER 红测不得 ACCEPT；失败先写 `FAILURES.md`；`INDEX_ABSENT`。

## 门禁设计（`W18-dual-pin-gate.py`）

| 具名拒绝码 | 触发条件 |
|---|---|
| `GITS_VERSION_IRI_MISMATCH` | 投影 `versionIRI` ≠ L1 层 `versionIRI` |
| `GITS_CONTENT_HASH_MISMATCH` | 投影 `contentHash` ≠ L1 层 `contentHash` |
| `AUTHORITY_ENTITY_MISMATCH` | 投影/层/KERT 权威实例 `authorityEntity` 不一致 |
| `HOSTING_REPO_MISMATCH` | KERT 权威实例 `hostingRepo` ≠ `Leibniz-KERT` 或投影 `hostingRepo` = `Leibniz-KERT` |
| `CONSUMER_BINDING_MISMATCH` | 投影 `consumerBinding` ≠ KERT `projection.consumerBinding` |
| `ENDPOINT_BINDING_MISMATCH` | 投影 `endpointBinding` ≠ KERT `projection.endpointBinding` |
| `PROJECTION_TARGET_MISMATCH` | 投影 `projectionOf` ≠ KERT 权威实例 `contractId` |
| `KERT_AUTHORITY_SOURCE_MISSING` | `contract-catalog.json` 的 4 条 KERT `authority_source` 磁盘不可达 |
| `SOURCE_HASH_DRIFT` | `generated/manifest.json.source_hashes` ≠ KERT 副本实测 sha256 |
| `KERT_MANIFEST_HASH_DRIFT` | KERT `MANIFEST.json.items[].sha256` ≠ 副本实测 sha256（4 条） |

门禁输出：`GATE_MODE=EXECUTABLE`、`FINDINGS=[]`（正例）、逐项变异复验 `MUTATION <code> DETECTED=True`、`REPLAY_DETERMINISTIC=True`、`ROLLBACK_CONSISTENT=True`、`NO_ENDPOINT_CALLS=True`、`TRACE_SHA256=<可复算>`；负例/变异以**具名码**检出，不以布尔失败代替。回滚复核用双侧真实钉值构造 before/switch/drift/rollback/consistent 轨迹，两次重放哈希一致。

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W18-PLAN.md` / `W18-dual-pin-test.py` | 波次 ITER 计划与验收红测 |
| `memory/waves/W18-dual-pin-gate.py` | 可执行双侧钉值门禁 + 变异复验 + 回滚可复现复核 |
| `evidence/W18-dual-pin-gate-*.log` / `W18-check-*.log` | 门禁与 `make check` 命令证据 |
| `memory/waves/W18-DUAL-PIN-TABLE.md` | 载体表（具名码、正/负例、回滚轨迹、未闭口披露） |

## 预期红测与判据

`W18-dual-pin-test.py` 首跑 RED（exit 2）：门禁脚本、命令证据（正例空发现/变异具名检出/重放确定/回滚一致/无端点调用）、`W18-check`、载体表、红测登记与复跑绿留证缺失；不变式（正式回执 F-04 `GRANTED` / F-06 `DEFERRED`、W17 四条 `superseded_by_kert`、hard veto 三行、`agent_must_not`、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`gate_state.current` A-09 上限、`owner_activated` BLOCKED、五合同、形状/manifest/T-Box/独立判定载体哈希、人类签名字段为空）已 PASS。先写 `FAILURES.md` → 落门禁脚本 → 跑门禁 + `make check` → 载体表 → 原测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

不连真实端点、不改 `specs/` 合同源、不手改 `generated/`、不改 45 份 KERT 只读副本与 `MANIFEST.json` 原文、不改 `evidence/gk-ke-semantic-consumption/observations.json`、不放宽 `qa_attest.py`、不提升 `gate_state.current`、不解锁 `owner_activated`、不代签、不冒充人类/委员会/四 Owner、不启用隔离资产、不宣称 S4 消费切换生效或生产就绪。`e2e-owner` 回滚复核属 W19 独立判定，本波只提供可复现门禁载体；`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 如实披露、不得计为通过；`INDEX_ABSENT` 如实声明。
