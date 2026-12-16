# W17｜Plan（合同先行链：authority_source / migration_status 权威迁入）

## Goal

按 `OWNER_OVERRIDE_20261216_FINAL` 的 F-03 与建议页 §5：把 `specs/CONTRACT_INDEX.yaml` 四条 KERT 迁移合同的 `authority_source` 改指 KERT 侧同内容受控副本、`migration_status` 推进为**既有已定义落地态** `superseded_by_kert`（`docs/architecture/ADR-0018-oracle-data-understanding-migration-to-kert.md:127`，不新造状态字符串），再走 `make generate` → `make check` → `make contract-verify`，并同步历史波次口径与 `W2-artifacts.json.artifact_revisions`。`generated/` 只经 `make generate`。

## 角色与依据

- 角色：延续 `independent-qa-agent`（授权登记/合同链执行，Baton `holder=independent_qa` 未交接）。合同源变更属 F-03 `GRANTED` 的工程动作，**不得据以宣称权威迁入已生效**。
- 权威级与顺序：`AI_GUIDE.md:16`「合同变化先改合同源，再运行 `make generate && make check`，然后才写实现」；`.codebuddy/rules/workspace/RULE.mdc` §2-3；`specs/CONTRACT_INDEX.yaml` 是唯一合同注册入口。
- 落地态词表回源：`ADR-0018:127`「待 KERT 侧能力交付且 `P38` 完成后，再由独立提交将 `migration_status` 推进为 `superseded_by_kert`」；`loops/P38-oracle-deprecation/EVIDENCE.md:76`「推进为 `superseded_by_kert` 待 Gate 执行」。本次由 F-03 点名授权执行该独立提交。
- 权威源改指回源：`../Leibniz-KERT/specs/ontology/gits-cbanking/specs/data/` 下 4 份 `0444` 只读副本；实测 sha256 与 GITS 原源、`generated/manifest.json.source_hashes` 逐项一致（W17 前置核对，见 `W17-CONTRACT-MIGRATION-TABLE.md`）；`LOOP.yaml.scope.include` 含 `../Leibniz-KERT/specs/ontology/`。
- 修订账本回源：`memory/waves/W2-artifacts.json` 的 `artifact_revisions` 与 W10 两次「口径同步追加登记、原冻结哈希保留不动」先例；`W2-readiness-test.py:48-58` 接受「冻结哈希一致或已登记 revision」。
- 红线：`loop-shared-memory` 每波 PLAN → ITER → max_attempts；无 ITER 红测不得 ACCEPT；失败先写 `FAILURES.md`。

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W17-PLAN.md` / `W17-contract-migration-test.py` | 波次 ITER 计划与验收红测 |
| `specs/CONTRACT_INDEX.yaml` | 四条 `authority_source` 改指 KERT 侧同内容副本、四条 `migration_status` → `superseded_by_kert`；`CTR-ONTO1-ABOX-001.note` 事实同步 |
| `generated/contract-catalog.json` / `generated/manifest.json` | 只经 `make generate` 重算（源哈希因内容一致应不变） |
| 历史波次 `W1`~`W15` 测试口径 + `W2-artifacts.json.artifact_revisions` | 「四条 `pending_kert_landing`」断言改为历史态或 W17 授权终态；逐文件追加 revision 登记 |
| `evidence/W17-generate-*` / `W17-check-*` / `W17-contract-verify-*` | 合同先行链命令证据 |
| `memory/waves/W17-CONTRACT-MIGRATION-TABLE.md` | 载体表（前后对照、哈希、词表回源、未闭口披露） |

## 预期红测与判据

`W17-contract-migration-test.py` 首跑 RED（exit 2）：四条 `authority_source` 未改指、四条 `migration_status` 仍 `pending_kert_landing`、ABOX note 未同步、`generated/contract-catalog.json` 未含新源、三条命令证据、revision 登记、历史波次口径同步、红测登记与复跑绿留证缺失；不变式（hard veto 三行、`agent_must_not`、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`gate_state.current=DESIGN_APPROVED`、`owner_activated` BLOCKED、五合同、形状/manifest 哈希、独立判定载体哈希、基线 T-Box 哈希、scope 白名单、正式回执 F-03 `GRANTED` / F-06 `DEFERRED`、人类签名字段为空）已 PASS。先写 `FAILURES.md` → 改合同源 → generate → check → contract-verify → 口径同步与 revision → 原测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

不手改 `generated/`（只经 `make generate`）、不改 `migration_target` / `migration_adr` / `generated` 目标路径、不新造状态词汇、不改 45 份 KERT 只读副本原文、不放宽 `qa_attest.py` 通道、不提升 `gate_state.current`、不解锁 `owner_activated`、不代签、不冒充人类/委员会/四 Owner、不启用隔离资产、不宣称选项 B 已生效或生产就绪。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 如实披露、不得计为通过；`INDEX_ABSENT` 如实声明。
