# W4｜Plan（四层发布 + SKOS 词表 + KERT 侧权威落地 + 钉值消费）

## Goal

把理想态（`Leibniz-KERT/specs/ontology/PROVENANCE.md:66`）中"四层分层发布 + SKOS 词表 + 双侧单向钉值消费"落成**可机读、可生成、可校验**的合同与制品；在 KERT 侧落 L1 A-Box 权威定义候选实例；红测→复跑绿。

## 依据

- `OWNER_CONTINUE_20261216`（授权文档 §8）、A-02 AI 主导设计、A-11 合同源变更、`AI_GUIDE.md:16` 合同先行。
- `docs/dispatch/ONTO1-S1.5-合同影响面与合同源差分-V1.0-CANDIDATE.md` §1/§3；`PROVENANCE.md:66` 差距清单。
- `ONTO1-三方评审召集规则-DRAFT.md:26` 不引入新状态词汇；`:151` 材料冻结哈希。

## 合同影响面（本波）

| 新增/变更 | 动作 | 兼容级别 |
|---|---|---|
| `specs/ontology/layer-publication.schema.json` + `CTR-ONTO1-LAYERS-001` | 四层发布合同（L1~L4，`releaseId`/`versionIRI`/`contentHash`/`status`） | `explicit_migration` |
| `specs/semantic/task-type-scheme.ttl` + `CTR-ONTO1-SKOS-001` | `TaskTypeScheme` SKOS 词表（turtle，`generated: []`） | `explicit_migration` |
| `specs/ontology/instances/layer-L{1,2,3,4}.json` | 四层发布候选实例（符合上述 schema） | 数据 |
| `../Leibniz-KERT/specs/ontology/l1-abox-authority/L1-ABOX-AUTHORITY.json` + `LANDING.md` | KERT 侧 L1 A-Box 权威定义候选落地（符合 `CTR-ONTO1-ABOX-001`） | 候选、非生效 |
| `docs/adr/ADR-ONTO1-L1-ABOX-AUTHORITY-KERT.md` | ADR 候选落正式路径（签名栏留空，AI 不代签） | 候选 |
| `generated/**` | 只经 `make generate`；哈希由 `make check` 校验 | 只读 |

## 预期红测

`W4-layered-development-test.py` 首次运行应为 **RED（exit 2）**：新合同条目、SKOS 源文件、四层实例、KERT 落地、ADR、generate/check 证据缺失。先写 `FAILURES.md` → 落实现 → `make generate` → `make check` → 复跑绿。

## max_attempts 与判据

- R2 §3 S3 上限 4；`LOOP.yaml:43` 5。
- 每波 PLAN → ITER 红测 → 定位 → 修复 → 复跑；无红测不得 ACCEPT。
- 不变式：不代签、不记 `QA_PASS`、不提升 `gate_state.current`、不删 hard veto 原文、不自造状态词汇、`generated/` 只读且哈希一致、不改 `specs/semantic/gits-core.owl.ttl` 基线哈希 `705578d6324abd0c`、不启用隔离资产。
