# W12｜合同先行链证据载体表（开发侧 Proposal，不代替独立 QA 判定）

> 依据：`W12-PLAN.md`；`W11-SHACL-NATIVE-TABLE.md` §2（遮蔽发现）；`AI_GUIDE.md:16`、`.codebuddy/rules/workspace/RULE.mdc` §2（合同变化先改合同源 → `make generate` → `make check` → 最后写实现）。
> 本表由实现侧（`adapter-engineer`）记录**合同先行链的顺序证据与修复前后对照**，**不代替独立 QA 判定**、不充当 S5 语义验收、不改 `W5-ACCEPTANCE-TABLE.md` 判定列、不提升 `gate_state.current`、不宣称选项 B 已生效。
> 口径：`NOT_EVALUATED` / `INCONCLUSIVE` / `NOT_EFFECTIVE` / `NOT_MET` / `BLOCKED` **一律不得当通过**；INCONCLUSIVE 表示当前环境不具备验证条件，不计为通过、不得在汇报中计为通过。

## 1. 合同先行顺序（回源与命令证据）

| 顺序 | 动作 | 证据 |
|---|---|---|
| 0 | ITER 红测 + 失败先登记 | `evidence/W12-ITER-red-contract-20261216T142506Z.log`（exit 2, 26/40）；`FAILURES.md` W12 段 |
| 1 | 改权威形状源 `specs/ontology/shapes/l1-abox-authority.shacl.ttl`：`gits:EvidenceRefShape` 补 `sh:targetClass gits:EvidenceRefTarget` | 源 sha256 `071c066b215e990e328a01a3cbb74c24e9daedc34db3730c2a0a65bb9046dbab`（W11 时为 `7c551289…`） |
| 2 | 改唯一合同注册表 `specs/CONTRACT_INDEX.yaml` 的 `CTR-ONTO1-SHACL-001.note`：同步 W11 已原生执行、W12 修复与「不得外推为验收通过」口径 | `specs/CONTRACT_INDEX.yaml:1133`；`id`/`kind`/`authority_source`/`generated`/`status` 均未改 |
| 3 | `make generate` | `evidence/W12-generate-20261216T142531Z.log`（`contract-generate: PASS`，exit 0）；`generated/manifest.json.source_hashes["CTR-ONTO1-SHACL-001"]` 实测与源一致 |
| 4 | `make check` | `evidence/W12-check-20261216T142532Z.log`（exit 0，22/23 通过 + 1 项 INCONCLUSIVE） |
| 5 | 才写实现侧：`Onto1L1AboxShapeValidationTest.java` 常量/断言、`l1-abox-{positive,negative}.ttl` 目标类型 | `evidence/W12-ITER-green-junit-20261216T142642Z.log`（`BUILD SUCCESS`、`Tests run: 5, Failures: 0`） |

`generated/` 全程只经 `make generate`，无手工编辑；五个 `CTR-ONTO1-*` 合同仍在册，四条 `migration_status` 仍 `pending_kert_landing`。

## 2. 修复前后对照（可判定）

| 判据 | W11（修复前） | W12（修复后） |
|---|---|---|
| `shapes().numRootShapes()` | 1 | 2（新增 EvidenceRef 目标根形状） |
| 目标节点数 `targetNodeCount` | 1（仅权威定义实例） | 2（1 个权威定义实例 + 1 个 EvidenceRef 目标节点） |
| 正例 `conforms()` / `getEntries()` | true / 空 | true / 空 |
| 负例报告中的 `ONTOLOGY_AUTHORITY_LEVEL_INVALID` | **不出现**（被父级 `ONTOLOGY_EVIDENCE_REF_INCOMPLETE` 遮蔽） | **出现**（`sh:targetClass` 使嵌套形状独立可验证） |
| `authorityLevel` 变异复验期望码 | `ONTOLOGY_EVIDENCE_REF_INCOMPLETE`（父级退化码） | `ONTOLOGY_AUTHORITY_LEVEL_INVALID`（原义具名码） |
| 变异复验 | 6/6 具名检出 | 6/6 具名检出（其中该变异的具名码恢复原义） |
| 生产 adapter 路径 | 一致 | 一致 |

**目标数口径 revision（追加登记，不覆盖历史）**：`W11-SHACL-NATIVE-TABLE.md` §2 登记的 `targetNodeCount=1` 是 W11 时刻的实测值，保持原记录不动；W12 因合同新增 `sh:targetClass gits:EvidenceRefTarget`，同一 `targetNodeCount()` 统计口径下实测变为 2，本表作为 revision 说明。R4「实际目标数=0 不得给绿」在两波均满足。

## 3. 修复的设计不合理点（回源）

- W11 发现：Jena 6.2.0 对 `sh:node` 只生成父级节点违规、不生成 `sh:detail` 结果；`gits:evidenceRef` 属性形状的 `sh:message "ONTOLOGY_EVIDENCE_REF_INCOMPLETE"` 遮蔽了 `EvidenceRefShape` 内 `authorityLevel` 的 `sh:in` 具名码 `ONTOLOGY_AUTHORITY_LEVEL_INVALID`，使 R6 期望的 fail-closed 具名拒绝退化为笼统码。
- W12 处置：只给 `gits:EvidenceRefShape` 补 `sh:targetClass gits:EvidenceRefTarget`，不改其余四条形状、不新增状态词汇、不改 `status=CANDIDATE`、不改 `sh:closed`/`sh:disjoint`/`sh:in`/`sh:message` 语义；数据图节点加 `a gits:EvidenceRefTarget`（形状已有 `sh:ignoredProperties ( rdf:type )`），逐字段与权威夹具的一致性仍由 `W11-shacl-native-test.py` 用 `rdflib` 校验。
- 结论边界：仅证明"嵌套具名拒绝码在本机 Jena 引擎上可见"，属开发侧证据载体；不外推为 CQ/R 验收通过。

## 4. 就绪度与无法判定披露（不得计为通过）

| 事项 | 现状 | 归属 |
|---|---|---|
| `semantic-consumption` | `NOT_MET`（独立执行者真实 LLM 观测判定 S3/S5 = FAIL；G-1 不得代判、不得改写 `evidence/gk-ke-semantic-consumption/`） | 独立执行者判定 |
| `gate-injection-tests` | `INCONCLUSIVE`（`scripts/gate_injection_tests.py:799-813`；`make check` 口径 22/23 + 1 无法判定） | 独立验证条件 |
| CQ1~CQ6 / R1~R9 共 15 项 | 仍 `NOT_EVALUATED`（`W5-ACCEPTANCE-TABLE.md` 判定列未改） | S5 独立 QA 判定 |
| 运行时 A-Box 个体 | 仍为 0 | 未闭合 |
| 投影 / KERT 侧权威实例生效 | `NOT_EFFECTIVE` | `HUMAN_GATE`（S4） |
| `e2e-owner` 回滚预案复核 | `NOT_EVALUATED` | 独立复核角色 |
| `forbidden_now` / `wave_unlock` / `owner_activated` | 仍 `BLOCKED` | 人类门 |
| `W5-ACCEPTANCE-TABLE.md` §3「Jena 正反例未执行」 | W5 时刻历史结论，原文本保留；W11/W12 已改变可执行性，但不得反写历史判定列 | 历史记录 |

## 5. 非声明

本表不新增状态词汇、不改合同 SSOT 之外的权威、不改治理判据、不代签、不作独立 QA 签署、不把 SHACL 原生结果外推为 CQ/R 验收通过、不提升 `gate_state.current`、不宣称选项 B 已生效或生产就绪；不手改 `generated/`、不启用隔离资产、不填任何人类签名字段、不记 `QA_PASS`。
