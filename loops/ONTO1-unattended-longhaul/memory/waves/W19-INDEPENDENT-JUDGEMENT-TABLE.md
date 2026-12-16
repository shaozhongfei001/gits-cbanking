# W19｜独立判定载体表（提交 `b72b8bb2`）

## 1. 判定矩阵汇总（15 项，全部 `NOT_EVALUATED`）

| 组 | 编号 | 判定 | 可用开发侧证据（不外推为通过） |
|---|---|---|---|
| CQ | CQ1 | `NOT_EVALUATED` | W12/W13 形状与候选数据图验证 |
| CQ | CQ2 | `NOT_EVALUATED` | 无 |
| CQ | CQ3 | `NOT_EVALUATED` | 无（D2 未决期间保持未判定） |
| CQ | CQ4 | `NOT_EVALUATED` | 无 |
| CQ | CQ5 | `NOT_EVALUATED` | 无 |
| CQ | CQ6 | `NOT_EVALUATED` | 无 |
| R | R1 | `NOT_EVALUATED` | 无 |
| R | R2 | `NOT_EVALUATED` | 无 |
| R | R3 | `NOT_EVALUATED` | 无 |
| R | R4 | `NOT_EVALUATED` | W11 Jena SHACL 原生执行、W12 合同先行链、W13 加载/计数/形状验证链；缺 `REFERENCE-ALIGNMENT.md` 附录 |
| R | R5 | `NOT_EVALUATED` | W12/W13 形状覆盖部分枚举 |
| R | R6 | `NOT_EVALUATED` | W12 嵌套具名码、W13 fail-closed 两类态 |
| R | R7 | `NOT_EVALUATED` | 无 |
| R | R8 | `NOT_EVALUATED` | 无 |
| R | R9 | `NOT_EVALUATED` | W18 门禁 10 类具名码变异、W11 6 项变异；缺逐判据矩阵 |

结论 `INDEPENDENT_JUDGEMENT_VERDICT=NO_S5_ACCEPTANCE`。

## 2. F-08 / G-1 处置

| 判据 | 判定 | 处置 |
|---|---|---|
| `semantic-consumption` | `NOT_MET` 保持 | 无真实 LLM 观测条件，无法重判；如实披露、**不计入生效判据**；`observations.json` 哈希 `af32e44b…` 未变 |
| `gate-injection-tests` | `INCONCLUSIVE` 保持 | 结构性已知不可解锁项；如实披露、**不计入生效判据**；不刷成 PASS |

## 3. 不变式与披露

| 类别 | 位置 / 值 |
|---|---|
| PLAN / 波次验收测试 | `W19-PLAN.md`、`W19-independent-judgement-test.py` |
| 独立报告 / 判定记录 | `evidence/W19-INDEPENDENT-JUDGEMENT-REPORT.md`（`AGENT_ISSUED`）、`W19-INDEPENDENT-DECISION.md` |
| 红测 / 复跑绿 | `evidence/W19-ITER-red-independent-judgement-20261216T152017Z.log`（exit 2, 17/24）、`W19-ITER-green-*.log` |
| 命令证据 | `evidence/W19-check-*.log`（`make check` exit 0；仍 22/23 + 1 INCONCLUSIVE、`READINESS NOT MET`） |
| 失败登记 | `FAILURES.md` 20261216T152017Z 段 |
| 不变式 | `qa_attest.py` `377dc1f2…`、`EVIDENCE.json.independent_qa=pass` 未重复写、`observations.json` `af32e44b…`、hard veto 三行、`agent_must_not` 五条、`gate_state.current=DESIGN_APPROVED`、`owner_activated` BLOCKED、五合同、W17 四条落地态、形状/manifest/T-Box 哈希、人类签名字段 `null` |

如实披露：15 项 `NOT_EVALUATED`、`semantic-consumption` NOT_MET、`gate-injection-tests` INCONCLUSIVE、运行时 A-Box 个体 0、投影 `NOT_EFFECTIVE`、`owner_activated` BLOCKED（F-06 `DEFERRED`）、生产就绪 `NO`、索引 `INDEX_ABSENT` 一律不得计为通过。不冒充人类/委员会/四 Owner、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不提升门禁、不启用隔离资产、不宣称 S5 验收通过或生产就绪。
