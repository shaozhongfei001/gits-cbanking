# W11｜Plan（Jena SHACL 原生验证：目标数非空转 + 具名拒绝码证据载体）

## Goal

在 W8 扩大的 `LOOP.yaml.scope.include`（`adapters/**`）内，把 `W5-ACCEPTANCE-TABLE.md` §3 登记的「发布前摄取（publication-intake）」SHACL 场景从 `目标数未采集 / 无 Jena 生产实例` 推进到**可执行、可复现的开发侧证据载体**：用模块内既有的真实引擎 Jena 6.2.0 `ShaclValidator` 执行 `CTR-ONTO1-SHACL-001` 权威形状与正负例数据图，采集目标节点数、conforms 与具名拒绝码。本波按 TDD 先写红测（波次验收测试 + JUnit 测试资源缺失），再实现，复跑绿。

## 角色切换声明（senior-workflow）

- 显式切换 `independent-qa-agent`（W10 判定角色，Baton holder=`independent_qa`）→ `adapter-engineer`（`parallel_allowed` 内实现侧角色）；切换时重新确认 `LOOP.yaml` / `STATE.json` / `EVIDENCE.md` / Baton / `CONTRACT_INDEX.yaml` / `BASELINE_INDEX.yaml` / dispatch。
- 同一会话不混用判定角色与实现角色：本波只做实现侧证据载体，不作独立 QA 判定、不改 `EVIDENCE.json.independent_qa`、不改 `evidence/gk-ke-semantic-consumption/`。

## 依据与回源

- `specs/CONTRACT_INDEX.yaml:1122-1134`（`CTR-ONTO1-SHACL-001`，`kind=turtle`、`generated=[]`、`status=CANDIDATE`）；`specs/ontology/shapes/l1-abox-authority.shacl.ttl`（4 个 `sh:NodeShape`，`sh:closed` / `sh:disjoint` / `sh:in` / `sh:message`）。
- `specs/ontology/examples/l1-abox-{positive,negative}.json`（W5 正负例夹具）；负例同时违反 `authorityEntity` 与 `hostingRepo` 混同、`sourceIdentifier` 缺 `authorizationBasis`、`evidenceRef.authorityLevel` 越界、自造 `migration_status` 字段。
- `adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1SimShapeValidationTest.java:20-30,135-165`（既有同模块 `ShaclValidator` / `targetNodeCount` / `assertNamedRejection` 范式）；`adapters/semantic-jena/pom.xml:8-9`（`jena-arq` / `jena-shacl`）。
- `W5-ACCEPTANCE-TABLE.md` §3/§4/§6（R4 目标数=0 不得给绿；本表不代替独立 QA 判定；CQ1~CQ6 / R1~R9 共 15 项仍 `NOT_EVALUATED`）；`AI_GUIDE.md:16` 合同先行（本波**不新增/修改合同源**，故无需 `make generate`）。

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W11-PLAN.md` / `W11-shacl-native-test.py` | 波次 ITER 计划与验收红测 |
| `adapters/semantic-jena/src/test/java/.../Onto1L1AboxShapeValidationTest.java` | JUnit：形状解析守卫、正例 conforms 且目标数 >0、负例具名拒绝码、生产 adapter 路径一致 |
| `adapters/semantic-jena/src/test/resources/onto1-l1-abox/l1-abox-{positive,negative}.ttl` | 与 `specs/ontology/examples/*.json` 逐字段对应的数据图；头注释记录来源路径与源 sha256 |
| `memory/waves/W11-SHACL-NATIVE-TABLE.md` | 目标数 / conforms / 具名拒绝码的可复现证据载体表（开发侧，不代替独立 QA 判定） |
| `evidence/W11-*` | JUnit 红/绿、波次红/绿、`make check` 命令证据 |

## 预期红测与判据

`W11-shacl-native-test.py` 首跑 RED（exit 2）：JUnit 测试与数据图资源、JUnit 红/绿日志、波次红测登记、`W11-SHACL-NATIVE-TABLE.md`、命令证据缺失；不变式（形状合同、五合同、hard veto 三行、`agent_must_not`、人类签名字段、门禁状态、基线 T-Box 哈希、独立判定载体哈希）已 PASS。JUnit 首跑 RED（测试资源缺失导致非零退出）。先写 `FAILURES.md` → 落 JUnit 测试与数据图资源 → 复跑 JUnit 绿 → `make check` → 落证据载体表 → 波次测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

不新增/修改 `specs/` 合同源、不手改 `generated/`、不改 `CTR-ONTO1-SHACL-001.note` 的历史表述（如后续要同步，另走合同先行链）、不改 `evidence/gk-ke-semantic-consumption/` 独立判定、不改 `W5-ACCEPTANCE-TABLE.md` 的 15 项 `NOT_EVALUATED` 判定列、不把本波结果记为 S5 语义验收通过或 R4/CQ/R 判定通过、不提升 `gate_state.current`、不记 `QA_PASS`、不解锁 `owner_activated`、不宣称选项 B 生效或生产就绪。`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE`、`e2e-owner` 复核 `NOT_EVALUATED` 一律如实披露、不得计为通过。
