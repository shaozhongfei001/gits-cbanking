# W24｜Plan（Owner 二次点名授权：签名字段誊写登记 + V1~V9/处置逐项核对；解锁仍不执行）

## Goal

Owner 邵钟飞二次点名：「让解锁继续执行，落盘你提到的四项，signedBy / signedAt 我授权填写」。本波按权威级 1 的点名覆盖（R2 §9 `:247`「不代改治理判据（除已点名授权）」）执行**可由 AI 合法落盘的部分**：

1. 把 `signedBy` / `signedAt` 按 Owner 点名授权**机械誊写**到 F-06 **正式授权回执**（候选回执 PRESERVED、全 `PENDING` 不变），并显式登记覆盖关系与记录类型 `OWNER_REVIEW`（不声称四席独立性成立、不等于有效签署页 14）。依据既有先例 `docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:9,131`。
2. 出具 `AGENT_ISSUED` 的 V1~V9 **逐项核对**与 `NOT_MET`/`INCONCLUSIVE` 处置核对（证据回源，不宣称 `ACCEPTED` / Gate 结论 / `QA_PASS`）。
3. 落二次点名授权原文登记载体与正式化授权回执（候选文件与全部原文 PRESERVED）。

**不能由 AI 生成并落盘的部分**（否则构成冒充人类/伪造书面意见/自造治理判据）：7 项 `wave_unlock` 逐项点名取值、四席独立具名的书面意见与有效签署页 14、V1~V9 `ACCEPTED` 的人类判定。Owner 未给出这些取值，授权原文属空白授权（建议页 §6.1 不接受）⇒ KERT D4 四项前置仍未闭环 ⇒ **§7 步骤 3 `wave_unlock` 状态位修改与 `owner_activated` 解锁不执行**，按 `loop-shared-memory`「清单外新 `HUMAN_GATE` 只写 `BLOCKED.md` 并停在合法状态，不向人类提问」处理。

## 角色与依据

- 角色：延续 `independent-qa-agent`（独立复核/登记角色，Baton `holder=independent_qa` 未交接，`parallel_allowed` 内且 active）。
- 授权原文（Owner 会话，2026-12-16）：「让解锁继续执行，落盘你提到的四项，signedBy / signedAt 我授权填写」。
- 上一波四项清单：`NEXT_SESSION.md` W23 段 ① 建议页 §5 的 7 项 `wave_unlock` 逐项点名值；② 四席独立具名书面意见 + 有效签署页 14；③ V1~V9 逐项核对与 `NOT_MET`/`INCONCLUSIVE` 处置「另行列明」；④ `signedBy`/`signedAt` 由 Owner 本人填写。
- 签名字段誊写口径：`docs/review/ARCH-ONTO-2026-001_委员会书面复审决议_V1.0-20261216.md:9,131`（「签署表五行已按 Owner 2026-12-16 点名授权由秘书处代填（姓名/签字『邵钟飞』、日期 2026-12-16，均为 Owner 指定值）」、记录类型 `OWNER_REVIEW`、四席同一自然人、不声称独立性成立）；`docs/dispatch/ONTO1-一次性授权请求与AI主导本体设计建议-V1.0-CANDIDATE.md:155-172`（§9 独立智能体口径）。
- 覆盖对象（**落盘覆盖，不是静默忽略**，原条款文本 PRESERVED）：建议页 §6.1「由 AI 代填 `signedBy` 或代四 Owner 签署」这一**不接受形式**，以及正式回执 §10 红线「不填 `signedBy`/`signedAt`」，**仅限** F-06 授权回执的这两个字段由 Owner 点名授权机械誊写 Owner 指定值；不改变 `attendees[].name` / `namedIndependentQA` 为空，不覆盖 `agent_must_not` 五条中的「代替 Owner 或委员会签署」「批准契约激活」，不覆盖 hard veto 三行、不覆盖 `qa_attest.py` 通道、不覆盖 `gateCeiling=DESIGN_APPROVED`。
- 正式化回执先例：W15 `authorization-receipt.FINAL-TARGET.CANDIDATE.json` → W16 `authorization-receipt.FINAL-TARGET.json`（候选 PRESERVED）。
- 落盘载体选择：授权文档 sha256 `c091ed3b…4e` 已登记正式回执 `artifacts[1]`，不追加新段；使用独立登记载体。

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W24-PLAN.md` / `W24-f06-second-authorization-test.py` | 波次 ITER 计划与验收红测（含哈希与状态不变式） |
| `docs/dispatch/ONTO1-F-06-Owner二次点名授权落盘登记-V1.0.md` | 二次授权原文逐字登记、覆盖对象/限界、四项可执行性判定、不解锁结论 |
| `memory/authorization-receipt.F-06.json` | F-06 **正式授权回执**（`OWNER_AUTHORIZED` / `APPROVED`；`signedBy=邵钟飞`、`signedAt=2026-12-16` 机械誊写标注；`waveUnlockNaming` 7 项仍 `PENDING`；`unlockExecuted=false`；候选回执 PRESERVED） |
| `evidence/W24-F06-V1-V9-ITEMIZED-REVIEW.md` | `AGENT_ISSUED` V1~V9 逐项核对 + `NOT_MET`/`INCONCLUSIVE` 处置核对（不宣称 ACCEPTED） |
| `evidence/W24-*` | 红测、`make check` 命令证据、复跑绿、24 波全量复跑 |

## 预期红测与判据

`W24-f06-second-authorization-test.py` 首跑 RED（exit 2）：二次登记载体、正式授权回执、逐项核对、`W24-check`、红测登记/复跑绿留证缺失；不变式（`FINAL-TARGET` 正式回执 F-06 `DEFERRED` 与 `signedBy=null`、F-06 候选回执全 `PENDING` 且 `signedBy=null`、授权文档与 `LOOP.yaml` / 冻结包 14 哈希未漂移、`wave_unlock` 6 项 BLOCKED、`agent_must_not` 五条、hard veto 三行、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`observations.json` 哈希、W17 四条落地态、形状/manifest/T-Box 哈希、`STATE`/`ROLE_BOARD` 终态）已 PASS。先写 `FAILURES.md` → 落登记载体/正式回执/逐项核对 → `make check` → 原测试复跑绿 → 证据/交接/阻塞/索引依据同步与四项校验。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

正式授权回执只登记**授权事实与签名誊写**，不是解锁回执、不是签署页 14、不是 `ControlledAction`、不是 Gate ACCEPT；`signaturePageEquivalent=false`、`attendees[].name` / `namedIndependentQA` 仍 `null`、`owner_activated` 与 6 项 `wave_unlock` 仍 `BLOCKED`。不改 `STATE.json`、`ROLE_BOARD.yaml`、`loops/ONTO1-ontology-split/LOOP.yaml`、`specs/`、`generated/`、`FINAL-TARGET` 正式回执、F-06 候选回执、`EVIDENCE.json.independent_qa`、`scripts/qa_attest.py`、`evidence/gk-ke-semantic-consumption/`、冻结包 14 与归档件；不代四 Owner 签署、不代勾签署页 14 六项决议、不伪造书面意见、不自造 7 项点名取值、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不提升 `gate_state.current`、不解锁 `owner_activated` / `wave_unlock`、不启用隔离资产、不宣称生产激活或生产就绪。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律如实披露、不计为通过；`INDEX_ABSENT` 如实声明；`hard veto` 三行与 `agent_must_not` 五条原文 PRESERVED；`qa_attest.py` 通道不放宽。
