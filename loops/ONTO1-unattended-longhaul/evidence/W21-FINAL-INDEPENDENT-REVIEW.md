# W21｜最终独立复核报告（AGENT_ISSUED）

| 项 | 值 |
|---|---|
| 出具身份 | `AGENT_ISSUED` · `independent-qa-agent`（独立智能体会话，与 `implementation_actor=tech_lead` 不同） |
| 复核范围 | W16~W21 授权后波次、合同/门禁/判定/登记链、红线与机读通道不变式、20 波全量复跑 |
| 结论 | `FINAL_REVIEW_VERDICT=EFFECTIVITY_REGISTERED_WITHIN_AUTHORIZED_SCOPE_ACTIVATION_DEFERRED` |
| 索引新鲜度 | `INDEX_ABSENT`（`make index-status` RC=0 + WARN F1/F2）；结论全部回源 `文件:行` |

## 1. 逐波复核（PLAN → ITER 红测 → 修复 → 复跑绿 → 证据）

| 波次 | 红测 | 复跑绿 | 关键证据 | 复核 |
|---|---|---|---|---|
| W16 | 20/32 | 46/46 | 授权文档 §10、`authorization-receipt.FINAL-TARGET.json`、ADR 点名批准、KERT 裁决页、`W16-check` | 授权/裁决登记合规，原文 PRESERVED、人类签名字段仍 `null` |
| W17 | 22/34 | 34/34 | `W17-generate`/`W17-check`/`W17-contract-verify` 均 exit 0；15 条 W17 revision | 合同先行顺序合规、哈希可复算、`generated/` 只经 make |
| W18 | 16/26 | 30/30 | `W18-dual-pin-gate-*.log`（`FINDINGS=[]`、10 项变异具名检出、重放确定/回滚一致/无端点调用） | 首轮 29/30 的措辞口径已先登记 `FAILURES.md` 再修；门禁为可执行态 |
| W19 | 17/24 | 35/35 | `W19-INDEPENDENT-JUDGEMENT-REPORT.md` / `W19-INDEPENDENT-DECISION.md`（`AGENT_ISSUED`） | 15 项逐项回源判定 `NO_S5_ACCEPTANCE`；F-08 处置如实 |
| W20 | 20/31 | 40/40 | `W20-EFFECTIVITY-REGISTRY.json`、`W20-effectivity-verify.py`（`EFFECTIVITY_VERIFY=PASS`）、KERT `LANDING.md` W20 段 | 生效登记以独立载体落盘覆盖，合同实例未发明字段/新状态词汇 |
| W21 | 21/31 | 本波复跑绿 | `W21-CLOSURE-REGISTRATION.md`、20 波最终全量复跑、`W21-check` | F-06 边界与 F-07 上限如实登记；首轮 20 波复跑 W16 相位口径失败已先登记再同步 |

- 每波均有 PLAN、ITER 红测（exit 2）、`FAILURES.md` 先行登记、复跑绿、命令证据与载体表；无 ITER 红测的波次未 ACCEPT。
- 最终全量复跑：`evidence/W21-final-retest-summary-20261216T152647Z.log` —— 20 个波次全部 `RC=0`，末行 `EXIT_CODE=0`（14/14、35/35、29/29、48/48、65/65、77/77、47/47、43/43、36/36、54/54、55/55、45/45、37/37、41/41、46/46、46/46、34/34、30/30、35/35、40/40）。首轮 `…152616Z` 汇总的 W16 相位失败日志保留不覆盖，口径同步已追加 W21 revision。

## 2. 不变式核验

| 不变式 | 结果 |
|---|---|
| hard veto 三行（`ONTO1-三方评审召集规则-DRAFT.md:36,62,79`） | 原文 PRESERVED |
| `agent_must_not` 五条 / `forbidden_now` 八条 / `role_holders` / `no_premature_promotion` | 原文 PRESERVED |
| `scripts/qa_attest.py` sha256 `377dc1f2…` | 未变，授权后未重跑该通道 |
| `EVIDENCE.json.independent_qa=pass`（`independent-qa-agent`） | 未被改写、未重复写入 |
| `evidence/gk-ke-semantic-consumption/observations.json` `af32e44b…` | 未被改写 |
| `gate_state.current=DESIGN_APPROVED` / `gateCeiling=DESIGN_APPROVED` | 未提升、未新设上限 |
| `owner_activated` / `wave_0` 等 6 项 `wave_unlock` | 仍 BLOCKED，未解锁 |
| `signedBy` / `signedAt` / `attendees[].name` / `namedIndependentQA` | 仍 `null`；不冒充人类/委员会/四 Owner |
| 五合同、W17 四条 `superseded_by_kert`、形状/manifest/T-Box 哈希、`generated/` 只读 | 未变；`generated/` 只经 make |

## 3. 结论与如实披露

`FINAL_REVIEW_VERDICT=EFFECTIVITY_REGISTERED_WITHIN_AUTHORIZED_SCOPE_ACTIVATION_DEFERRED`：**选项 B 的授权范围内生效侧内容已按 W16~W21 全部落盘**（合同权威源改指 KERT 侧受控副本、四条迁移状态推进为既有落地态、双侧钉值门禁、独立判定、投影与 KERT 权威实例生效登记、消费方钉值重钉），但**四 Owner 分域激活签署与 `owner_activated` 解锁仍 DEFERRED**，因此不构成生产激活或完整治理生效声明。

- `NO_S5_ACCEPTANCE`、CQ/R 15 项 `NOT_EVALUATED`；`semantic-consumption` `NOT_MET`、`gate-injection-tests` `INCONCLUSIVE` 按 F-08 如实披露、**不计入生效判据**，不得刷成 PASS。
- 运行时 A-Box 个体 0、人类 `e2e-owner` 复核 `NOT_EVALUATED`、`owner_activated` `BLOCKED`、**生产就绪 `NO`**、索引 `INDEX_ABSENT` 一律不得计为通过。
- `make check` 仍为 22/23 通过 + 1 项 INCONCLUSIVE、`READINESS NOT MET: ['semantic-consumption']`；`INCONCLUSIVE ≠ 通过`。
- 未记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`，未签发国标符合性表述，未启用隔离资产，未手改 `generated/`，未用 `git add .`，不宣称 S5 验收通过或生产就绪。
