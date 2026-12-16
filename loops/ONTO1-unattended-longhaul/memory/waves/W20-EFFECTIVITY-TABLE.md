# W20｜生效登记与消费方钉值重钉载体表（提交 `b72b8bb2`）

## 1. 登记前后与落盘覆盖

| 对象 | 登记前 | 登记后（登记载体） | 合同实例 | 覆盖方式 |
|---|---|---|---|---|
| `specs/ontology/instances/projection-L1-GITS.json` | `NOT_EFFECTIVE` | `EFFECTIVE_WITHIN_AUTHORIZED_SCOPE` | `status=CANDIDATE` 未改、无 `effective` 字段 | 独立登记载体；`additionalProperties=false` 约束保持 |
| KERT `L1-ABOX-AUTHORITY.json` + `LANDING.md` | `NOT_EFFECTIVE` | `EFFECTIVE_WITHIN_AUTHORIZED_SCOPE` | `status=CANDIDATE` 未改 | `LANDING.md` 追加「W20 生效登记」段，历史原文 PRESERVED |

- `W20-EFFECTIVITY-REGISTRY.json` 是机读登记；`W20-effectivity-verify.py` 是机读核验；`evidence/W20-EFFECTIVITY-REGISTRATION.md` 是登记说明。登记态是**登记载体的决议值**，不是合同实例新状态词汇。
- 依据：`W6-S4-CONSUMPTION-TABLE.md` §4（schema 拦截自造 `effective`）、授权文档 §6/§9/§10 落盘覆盖先例、`W19-INDEPENDENT-JUDGEMENT-REPORT.md`（`NO_S5_ACCEPTANCE` 不禁止 F-04 授权范围内登记）。

## 2. 消费方钉值重钉（可复算）

| 钉值 | 值 |
|---|---|
| `versionIRI` | `https://gientech.com/gits/kno/ontology/l1/0.1-candidate` |
| `contentHash` | `38de1594530d667a4cc0dbe43215d321e5c4337c9f7a8775b3e055bbff12502e` |
| `endpointBinding` | `KERT-L1-ABOX-PROJECTION-CANDIDATE` |
| `consumerBinding` | `GITS-ONTO1-L3-CONSUMER-CANDIDATE` |
| `pinSha256` | `a591683c9c2df68e5fa0f4639ba6a686456369f4b6d8e49533d9337a9c615749` |

核验输出（`evidence/W20-effectivity-verify-20261216T152429Z.log`，`EXIT_CODE=0`）：`PINS_CONSISTENT=True`（GITS 层/投影/KERT 权威实例三侧逐字段一致且哈希可复算）、`SCHEMA_UNINVENTED_FIELDS=True`（实例键集合 == schema properties，`status=CANDIDATE`，无 `effective`）、`DUAL_PIN_GATE_CLEAN=True`（`W18-dual-pin-gate.py` 返回 0 且 `FINDINGS=[]`）、`REGISTRATION_CONSISTENT=True`、`DISCLOSURE_UNCHANGED=True`、`EFFECTIVITY_VERIFY=PASS`。

## 3. 证据链

| 类别 | 位置 |
|---|---|
| PLAN / 波次验收测试 | `W20-PLAN.md`、`W20-effectivity-test.py` |
| 机读登记 / 核验脚本 | `W20-EFFECTIVITY-REGISTRY.json`、`W20-effectivity-verify.py` |
| 登记载体 | `evidence/W20-EFFECTIVITY-REGISTRATION.md`；KERT `l1-abox-authority/LANDING.md` W20 段 |
| 核验 / 命令证据 | `evidence/W20-effectivity-verify-20261216T152429Z.log`、`W20-check-20261216T152429Z.log`（`make check` exit 0；仍 22/23 + 1 INCONCLUSIVE、`READINESS NOT MET`） |
| 红测 / 复跑绿 | `evidence/W20-ITER-red-effectivity-20261216T152320Z.log`（exit 2, 20/31）、`W20-ITER-green-*.log` |
| 失败登记 | `FAILURES.md` 20261216T152320Z 段 |

## 4. 未闭口披露

`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE（F-08：如实披露、**不计入生效判据**，不得刷成 PASS）、CQ/R 15 项 `NOT_EVALUATED` + `NO_S5_ACCEPTANCE`、运行时 A-Box 个体 0、人类 `e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` BLOCKED（F-06 `DEFERRED`）、生产就绪 `NO`、索引 `INDEX_ABSENT` 一律不得计为通过。本波不改 `specs/` 合同源 / `generated/` / 45 份 KERT 只读副本 / `MANIFEST.json` / `PROVENANCE.md` 原文 / `observations.json`；不连真实端点、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不放宽 `qa_attest.py`、不提升 `gate_state.current`、不代签、不冒充人类/委员会/四 Owner、不启用隔离资产、不宣称 S5 验收通过或生产就绪。
