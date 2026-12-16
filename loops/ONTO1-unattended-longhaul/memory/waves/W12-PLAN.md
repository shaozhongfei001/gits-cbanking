# W12｜Plan（合同先行链：修复 sh:node 嵌套具名码遮蔽 + 同步合同注册表过时事实）

## Goal

闭合 W11 发现并显式钉住的设计不合理点：Jena 6.2.0 对 `sh:node` 只生成父级违规，`gits:EvidenceRefShape` 内 `authorityLevel` 的 `sh:in` 具名码 `ONTOLOGY_AUTHORITY_LEVEL_INVALID` 不进报告，导致 R6 期望的 fail-closed 具名拒绝在该场景退化为笼统码。按 **合同先行**（`AI_GUIDE.md:16`、`.codebuddy/rules/workspace/RULE.mdc` §2）先改 `specs/` 权威源 → `make generate` → `make check`，再改实现侧 JUnit 测试与数据图资源；同时把 `CTR-ONTO1-SHACL-001.note` 中「Jena ShaclValidator / pyshacl 在本机不可用」的过时事实同步为 W11 已原生执行、W12 已修复嵌套码可见性，仍不宣称 CQ/R 验收通过。

## 依据与回源

- `W11-SHACL-NATIVE-TABLE.md` §2（遮蔽发现）、`FAILURES.md` W11 段（Jena `sh:node` 行为与 `sh:resultMessage` 口径）、`memory/NEXT_SESSION.md`（W12 合同先行候选）。
- `specs/ontology/shapes/l1-abox-authority.shacl.ttl`（`CTR-ONTO1-SHACL-001` 的 `authority_source`）；`specs/CONTRACT_INDEX.yaml:1122-1134`（`kind=turtle`、`generated=[]`、`status=CANDIDATE`）。
- `adapters/semantic-jena/src/test/java/.../Onto1L1AboxShapeValidationTest.java`（`SHAPE_SHA256` 守卫、`targetNodeCount`、`reportMessages`、6 项变异复验）；`adapters/semantic-jena/src/test/resources/onto1-l1-abox/l1-abox-{positive,negative}.ttl`。
- `W5-ACCEPTANCE-TABLE.md` §3/§6（R4 目标数=0 不得给绿、15 项判据不代替独立 QA 判定）：历史时刻结论保留，判定列不改。
- 授权边界：`OWNER_OVERRIDE_20261216_SCOPE_QA`（授权文档 §9）扩 `LOOP.yaml.scope.include` 含 `specs/` / `adapters/**`；A-09 上限 `gateCeiling=DESIGN_APPROVED` 不再提升。

## 合同源变更（先于实现）

| 文件 | 变更 |
|---|---|
| `specs/ontology/shapes/l1-abox-authority.shacl.ttl` | 为 `gits:EvidenceRefShape` 增加 `sh:targetClass gits:EvidenceRefTarget`，使其成为可独立验证的 root 形状；其余四条形状、`sh:closed` / `sh:disjoint` / `sh:in` / `sh:message` 与 `status=CANDIDATE` 词汇不变 |
| `specs/CONTRACT_INDEX.yaml` | 仅同步 `CTR-ONTO1-SHACL-001.note` 的过时事实与 W12 修复说明；`id` / `kind` / `authority_source` / `generated` / `status` 不变 |

生成链：`make generate` → `make check`（`generated/manifest.json.source_hashes["CTR-ONTO1-SHACL-001"]` 随源哈希更新，**只经 make**，不手改 `generated/`）。

## 实现侧变更（合同链通过后）

| 文件 | 变更 |
|---|---|
| `Onto1L1AboxShapeValidationTest.java` | `SHAPE_SHA256` 更新为实测新源哈希；root shape 数 1→2；目标节点数按新 targetClass 计数并显式区分权威定义目标节点=1；负例与 `authorityLevel` 变异断言 `ONTOLOGY_AUTHORITY_LEVEL_INVALID` 出现在报告（顶层可见） |
| `l1-abox-{positive,negative}.ttl` | EvidenceRef 节点加 `a gits:EvidenceRefTarget`（`sh:ignoredProperties ( rdf:type )` 已允许；波次测试的 `expand()` 排除 `rdf:type`，逐字段一致性断言不变） |
| `memory/waves/W12-CONTRACT-FIRST-TABLE.md` | 合同先行链证据、目标数口径 revision（W11 `=1` → W12 `=2`，原记录保留）、未闭口披露 |

## 预期红测与判据

`W12-contract-first-test.py` 首跑 RED（exit 2）：合同源新 `sh:targetClass`、note 同步、`make generate` / `make check` 命令证据、JUnit 新常量与变异断言、数据图目标类型、JUnit 复跑绿、波次红测登记、证据载体表缺失；不变式（五合同、四条 `migration_status`、hard veto 三行、`agent_must_not`、人类签名字段、`gate_state.current`、`owner_activated`/`wave_0` BLOCKED、独立判定载体哈希、scope 白名单、`EVIDENCE.json.independent_qa`）已 PASS。先写 `FAILURES.md` → 改 `specs/` 两处权威源 → `make generate` → `make check` → 改实现 → JUnit 复跑绿 → 波次测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

不新增合同类型、不改 `generated/`（只经 make）、不改 `status=CANDIDATE`、不改四条 `migration_status`、不改 `W5-ACCEPTANCE-TABLE.md` 的 15 项 `NOT_EVALUATED` 判定列、不改 `evidence/gk-ke-semantic-consumption/` 独立判定、不提升 `gate_state.current`、不记 `QA_PASS`、不解锁 `owner_activated`、不宣称选项 B 生效或生产就绪。`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE`、`e2e-owner` 复核 `NOT_EVALUATED` 一律如实披露、不得计为通过；本波 SHACL 原生结果不外推为 CQ/R 验收通过。
