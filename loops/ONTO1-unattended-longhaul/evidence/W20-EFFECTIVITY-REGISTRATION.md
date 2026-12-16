# W20｜授权范围内生效登记（落盘覆盖登记载体）

| 项 | 值 |
|---|---|
| 登记态 | `EFFECTIVE_WITHIN_AUTHORIZED_SCOPE`（**本登记载体**的决议值，非合同实例新状态词汇） |
| 授权 | `OWNER_OVERRIDE_20261216_FINAL` / F-04 `GRANTED`（限点名范围）+ F-02 选项 B 优先 + F-07 不新设上限 + F-08 判据处置 |
| 机读登记 | `loops/ONTO1-unattended-longhaul/memory/waves/W20-EFFECTIVITY-REGISTRY.json` |
| 机读核验 | `loops/ONTO1-unattended-longhaul/memory/waves/W20-effectivity-verify.py` |
| 登记角色 | `independent-qa-agent`（Baton `holder=independent_qa` 未交接）；只做登记与机读核验 |
| 索引新鲜度 | `INDEX_ABSENT`（结论回源 `文件:行`） |

## 1. 登记对象与落盘覆盖方式

| 对象 | 登记前 | 登记后（本载体） | 合同实例状态 |
|---|---|---|---|
| `specs/ontology/instances/projection-L1-GITS.json`（`CTR-ONTO1-PROJECTION-001`） | `NOT_EFFECTIVE` | `EFFECTIVE_WITHIN_AUTHORIZED_SCOPE` | 仍 `CANDIDATE`（不改） |
| `../Leibniz-KERT/specs/ontology/l1-abox-authority/L1-ABOX-AUTHORITY.json` + `LANDING.md`（`CTR-ONTO1-ABOX-001`） | `NOT_EFFECTIVE` | `EFFECTIVE_WITHIN_AUTHORIZED_SCOPE` | 仍 `CANDIDATE`；`LANDING.md` 追加登记段、历史原文 PRESERVED |

- 依据 `specs/ontology/l1-abox-projection.schema.json` 的 `additionalProperties=false` 与 `status` 仅 `CANDIDATE`（`W6-S4-CONSUMPTION-TABLE.md` §4）：**不得**在合同实例内发明 `effective` 字段或新状态词汇；生效态以**独立登记载体 + 落盘覆盖**方式登记，沿用授权文档 §6/§9/§10 先例。
- 不改 `specs/CONTRACT_INDEX.yaml` 合同源（本波无合同变更）、不手改 `generated/`、不改 45 份 KERT `0444` 只读副本 / `MANIFEST.json` / `PROVENANCE.md` 原文；hard veto 三行、`agent_must_not` 五条、`forbidden_now` 八条、`role_holders`、`no_premature_promotion` 全部 **PRESERVED**。

## 2. 消费方钉值重钉（受控夹具内，不连真实端点）

| 钉值 | 值 | 回源 |
|---|---|---|
| `versionIRI` | `https://gientech.com/gits/kno/ontology/l1/0.1-candidate` | `layer-L1.json` / `projection-L1-GITS.json` |
| `contentHash` | `38de1594530d667a4cc0dbe43215d321e5c4337c9f7a8775b3e055bbff12502e` | 同上 |
| `endpointBinding` | `KERT-L1-ABOX-PROJECTION-CANDIDATE` | 投影实例 / KERT 权威实例 `projection` |
| `consumerBinding` | `GITS-ONTO1-L3-CONSUMER-CANDIDATE` | 同上 |
| `pinSha256` | `a591683c9c2df68e5fa0f4639ba6a686456369f4b6d8e49533d9337a9c615749` | `sha256(canonical_json(pins))`，由 `W20-effectivity-verify.py` 复算 |

- 双侧一致性由 `W18-dual-pin-gate.py` 的 10 类具名拒绝码门禁复现（`FINDINGS=[]`、10 项变异 `DETECTED=True`、`REPLAY_DETERMINISTIC=True`、`ROLLBACK_CONSISTENT=True`）；`W19` 的 `AGENT_ISSUED` 回滚复核为受控夹具内可复现结论。
- 重钉边界：不连真实端点、不产生业务副作用；**不等于** S4 消费切换投产、`e2e-owner` 人类签署页或 `owner_activated` 解锁。

## 3. 非声明与如实披露

- 本登记**不代签**、**不冒充**人类/委员会/四 Owner；`signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA` 仍 `null`；不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不放宽 `scripts/qa_attest.py:20-56` 通道、不提升 `gate_state.current` 超 `DESIGN_APPROVED`、不解锁 `owner_activated`（F-06 `DEFERRED`）、不启用隔离资产、不签发国标符合性表述、不宣称生产就绪。
- `semantic-consumption` `NOT_MET`、`gate-injection-tests` `INCONCLUSIVE` 按 F-08 **如实披露、不计入生效判据**，不得刷成 PASS；CQ/R 15 项 `NOT_EVALUATED`、`NO_S5_ACCEPTANCE`、运行时 A-Box 个体 0、人类 `e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` `BLOCKED`、生产就绪 `NO`、索引 `INDEX_ABSENT` 一律不得计为通过。
- 本登记是**授权范围内的生效登记**，不等于 S5 验收通过、四 Owner 分域激活签署、生产激活或生产就绪；W19 的 `NO_S5_ACCEPTANCE` 判定仍有效。
