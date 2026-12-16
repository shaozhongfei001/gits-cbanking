# W20｜Plan（投影 / KERT 权威实例生效登记 + 消费方钉值重钉）

## Goal

按 `OWNER_OVERRIDE_20261216_FINAL` 的 F-04 与建议页 §5：在点名范围内把 `projection-L1-GITS.json` 与 KERT 侧 `L1-ABOX-AUTHORITY.json` / `LANDING.md` 由 `NOT_EFFECTIVE` 登记为**授权态**，并做消费方钉值重钉（`EndpointBinding` / `ConsumerBinding` / `versionIRI` + `contentHash` 双侧一致，W18 门禁复现）。

## 关键设计约束（不发明字段/状态）

- `specs/ontology/l1-abox-projection.schema.json`：`additionalProperties=false`、`status` 仅 `CANDIDATE`；`W6-S4-CONSUMPTION-TABLE.md` §4 明确拦截自造字段（如 `effective`）。
- 因此**不修改**合同实例的 `status`、不加 `effective` 字段、不改 `specs/` 合同源；生效登记写入**独立登记载体**（`evidence/W20-EFFECTIVITY-REGISTRATION.md` + `memory/waves/W20-EFFECTIVITY-REGISTRY.json`），KERT 侧 `LANDING.md` 以**追加登记段**方式落盘覆盖，历史文本 PRESERVED。
- 登记态 `EFFECTIVE_WITHIN_AUTHORIZED_SCOPE` 是**登记载体的决议值**，不是合同实例的新状态词汇；`gateCeiling=DESIGN_APPROVED` 不变，F-06 / `owner_activated` 不解锁。

## 角色与依据

- 角色：延续 `independent-qa-agent`（授权登记/机读核验，Baton `holder=independent_qa` 未交接）。
- 授权：F-04 `GRANTED`（限建议页点名范围）；F-02 选项 B 优先（授权文档 §10）；F-08 `INCONCLUSIVE` / `NOT_MET` 如实披露、不计入生效判据；F-07 不新设门禁上限。
- 回源：`W6-S4-CONSUMPTION-TABLE.md` §1 双侧钉值与绑定登记、§3 人类门；`W7-S4-REHEARSAL-TABLE.md`；`W18-DUAL-PIN-TABLE.md`（10 类具名码门禁）；`W19-INDEPENDENT-JUDGEMENT-REPORT.md`（`e2e-owner` 复核、`NO_S5_ACCEPTANCE`）；`../Leibniz-KERT/specs/ontology/l1-abox-authority/LANDING.md` 生效前置；`specs/ontology/instances/projection-L1-GITS.json`；`specs/ontology/instances/layer-L1.json`。
- 红线：`AI_GUIDE.md:13-22`；每波 PLAN → ITER → max_attempts；无 ITER 红测不得 ACCEPT；失败先写 `FAILURES.md`；`INDEX_ABSENT`。

## 产物

| 对象 | 动作 |
|---|---|
| `memory/waves/W20-PLAN.md` / `W20-effectivity-test.py` | 波次 ITER 计划与验收红测 |
| `memory/waves/W20-EFFECTIVITY-REGISTRY.json` | 机读生效登记（投影/权威实例/消费方钉值重钉、授权范围、披露） |
| `memory/waves/W20-effectivity-verify.py` | 机读核验（钉值与双侧一致、schema 未发明字段、登记态、披露不变式） |
| `evidence/W20-EFFECTIVITY-REGISTRATION.md` | 生效登记载体（登记决议、边界、非声明） |
| `../Leibniz-KERT/specs/ontology/l1-abox-authority/LANDING.md` | 追加「W20 生效登记」段，历史原文 PRESERVED |
| `evidence/W20-effectivity-verify-*.log` / `W20-check-*.log` / `memory/waves/W20-EFFECTIVITY-TABLE.md` | 命令证据与载体表 |

## 预期红测与判据

`W20-effectivity-test.py` 首跑 RED（exit 2）：机读登记、核验脚本、登记载体、KERT LANDING 追加段、核验命令证据、`W20-check`、载体表、红测登记与复跑绿留证缺失；不变式（回执 F-04 `GRANTED` / F-06 `DEFERRED` / F-07/F-08、W17 四条落地态、W18 门禁证据、W19 `AGENT_ISSUED` 判定、`qa_attest.py` 哈希、`EVIDENCE.json.independent_qa`、`observations.json` 哈希、`gate_state.current` A-09 上限、`owner_activated` BLOCKED、hard veto 三行、`agent_must_not`、形状/manifest/T-Box 哈希、合同实例 `status=CANDIDATE`、人类签名字段为空）已 PASS。先写 `FAILURES.md` → 落登记载体/机读登记/核验脚本/KERT 追加段 → 跑核验 + `make check` → 载体表 → 原测试复跑绿。max_attempts 3；无 ITER 红测不得 ACCEPT。

## 边界

不改 `specs/` 合同源、不手改 `generated/`、不在合同实例发明 `effective` 字段或新状态词汇、不改 45 份 KERT 只读副本 / `MANIFEST.json` / `PROVENANCE.md` 原文、不改 `observations.json`、不连真实端点、不记 `QA_PASS` / `ARCHITECTURE_COMMITTEE_APPROVED`、不放宽 `qa_attest.py`、不提升 `gate_state.current`、不解锁 `owner_activated`、不代签、不冒充人类/委员会/四 Owner、不启用隔离资产、不宣称 S5 验收通过或生产就绪。`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `BLOCKED` 如实披露、不得计为通过；`INDEX_ABSENT` 如实声明。
