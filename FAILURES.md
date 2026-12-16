# FAILURES.md

## FAIL-2026-09-25-01【已闭环】: `make backend-test` 在 gits-kno-api 因**存量**行覆盖率 0.7827 < 0.80 失败（非本次改动引入）

**发现日期**: 2026-09-25
**闭环日期**: 2026-09-25（同日）
**发现角色**: Feature Pilot（实施「经营旅程列表 + 工作区 URL 化」时跑后端门禁）
**严重程度**: ~~BLOCKER（门禁红）~~ → **已修复**（覆盖率 0.7827 → 0.8252，`mvn verify` BUILD SUCCESS）

> 结论与修复见本文档「处置结果」一节；以下"现象/证据"为修复前原始记录，保留以备追溯。

### 现象

```
[ERROR] Failed to execute goal org.jacoco:jacoco-maven-plugin:0.8.12:check (check) on project gits-kno-api:
        Coverage checks have not been met.
[WARNING] Rule violated for bundle gits-kno-api: lines covered ratio is 0.78, but expected minimum is 0.80
```

### 证据（区分存量 / 本次）

取自 `apps/api/target/site/jacoco/jacoco.csv`（全量聚合）：

| 项 | 值 |
|---|---|
| 当前 bundle | missed=1560, covered=5618, total=7178, **ratio=0.7827** |
| 本次新增代码规模（后端） | 约 30 行（`EngagementJourneyController` 列表/名称解析、`JourneyStartResponse` 兼容构造器、`EngagementOrchestrator` 2 参重载、`JdbcCustomerJourneyRepository.findAllJourneys`） |
| 假设本次新增为 **0 行** | ratio ≈ **0.7829**（仍远低于 0.80） |
| 达到 0.80 需**额外覆盖的存量行数** | **≈ 125 行** |

→ 本次改动对覆盖率的影响量级为 **0.0002**；门禁失败**不是**本次引入。

主要存量缺口（未被我改动的既有代码）：

| 类 | 行 未覆盖/已覆盖 |
|---|---|
| `EngagementJourneyController` | 76 / 41（previsit / postvisit / prepare-previsit / outreach-scripts / meeting-scripts 等既有端点无测试） |
| `JdbcCustomerJourneyRepository` | 69 / 22（jdbc 模式非默认，各 RowMapper 无测试） |

### 与既有记录的关系

`P23-scenario-knowledge-provider` Loop 曾因同一门槛（0.79 < 0.80）由 Owner 决策"**单独修复 apps/api 存量覆盖**"并使门禁转绿。本分支 `recover/PI-ARCH-product-catalog` 存在大量未提交 WIP（产品中心 / 经营分析等），存量覆盖再次跌破门槛。

### 处置

1. 本次经营旅程改动**自身新增代码**已另行补齐断言（`journeyName` 派生、列表全量/按客户、空数组、详情名称口径），确保新增部分不成为新的缺口来源。
2. **Owner 裁决（2026-09-25）：选 (i) 单独开一轮修复 apps/api 存量覆盖。**

### 处置结果：已修复（2026-09-25 同日闭环）

按「存量覆盖单独修复」执行，**只补测试、不改生产代码**，优先打两个**零覆盖**的存量适配器：

| 目标类 | 修复前 | 修复后 | 新增测试 |
|---|---|---|---|
| `KertRetrievalAdapter` | 0 / 248 行 | **225 / 248 行** | `KertRetrievalAdapterTest`（20 项） |
| `DshHttpSkillGateAdapter` | 0 / 78 行 | **78 / 78 行** | `DshHttpSkillGateAdapterTest`（14 项） |

**覆盖率结果**：

```
修复前： apps/api lines covered ratio = 0.7827   (missed=1560, covered=5618, total=7178)
修复后： apps/api lines covered ratio = 0.8252   (missed=1255, covered=5923, total=7178)
门槛：   0.80  ⇒  已通过（+0.0252 余量）
```

**门禁证据**：`mvn --batch-mode -Denforcer.skip=true -Ddependency-check.skip=true verify` → **BUILD SUCCESS**（无 `Rule violated`；全模块测试通过，JaCoCo `check` 通过）。

**修复方式与边界**：

- 全部断言落在**外部可观察行为**（返回对象字段、最终异常类型、HTTP 请求体/头）上，用 `MockRestServiceServer.bindTo(builder)` 拦截，不依赖私有方法、不发起真实网络请求；
- **未修改任何生产代码**，未改 `pom.xml` 依赖定义（`git diff` 空），未调低/豁免门槛；
- 覆盖内容为「KERT 优先 → LightRAG 回退」两级链路与闸门资产/镜像两个端点，含 fail-closed 出口（不可达、5xx、4xx、解析失败）。

### 遗留（本机环境限制，非本次改动引入）

`make backend-test` 的第二段 `scripts/dependency-check-guard.py` 仍报
`FAIL: no dependency-check report found under search root`：

- OWASP `dependency-check-maven:check` 需 NVD 数据（本机有 11.0 缓存，但仍有 8,083 条增量），**无 NVD API Key 时按 NVD 限流策略耗时不可接受**，故未在本机跑完；
- 该扫描结论**不受本次改动影响**：本次**零依赖变更**（`pom.xml` 未动，仅新增测试类）；
- 补齐方式（Owner/基础设施侧）：配置 `NVD_API_KEY` 后执行 `mvn verify`，或在 CI 中提供预置 `dependency-check-data` 目录。

---

## FAIL-2026-09-25-02【已闭环】: 后端运行期间重建 fat jar 导致「互动记录·会中工作区」整页 500

**发现日期**: 2026-09-25
**闭环日期**: 2026-09-25（同日）
**发现角色**: Owner（点击「互动记录·会中工作区」页面看到 `Request failed with status code 500`）
**严重程度**: **MAJOR（页面不可用 ≈8 分钟）**，**归因 = 实施方操作（非产品缺陷、非代码回归）**

### 现象

页面 `P15 互动记录·会中工作区`（`InMeetingAssistant.vue`）报 `Request failed with status code 500`。
其两个数据源端点表现不一致：

| 请求 | 结果 |
|---|---|
| `GET /api/v1/human-gates`（不带参数） | **200** |
| `GET /api/v1/human-gates?status=PENDING` | **500** |
| `GET /api/v1/crm/writeback-commands` | **500** |

前端 `loadWorkspace()` 传 `status: 'PENDING'`，故整页降级为错误态。

### 根因

```
ERROR - Servlet.service() ... threw exception [Handler dispatch failed:
  java.lang.NoClassDefFoundError: org/springframework/core/convert/support/
  StringToEnumConverterFactory$StringToEnum]
```

**类加载失败**，时间线可完全解释：

| 时刻 | 事件 |
|---|---|
| 16:21:39 | 后端以 `java -jar apps/api/target/gits-kno-api-0.1.0-SNAPSHOT.jar` 启动（PID 1604671） |
| 18:22:40 | 本轮执行 `mvn verify` **就地覆盖重写了同一个 jar 文件** |
| 18:29+ | 请求触发延迟类加载，JVM 从**已被替换**的文件读取 → `NoClassDefFoundError` |

`StringToEnumConverterFactory$StringToEnum` 是 Spring 处理**枚举型请求参数**时才加载的内部类。
`human-gates` 接口的 `status` 参数为枚举，故：带 `status` ⇒ 需要该类 ⇒ 500；不带 ⇒ 不加载 ⇒ 200。

属 JVM 对 `-jar` 的**延迟类加载**与「jar 就地替换」的固有冲突，
**不是** Spring/业务代码缺陷，也与本轮测试类新增无关（仅测试代码，未改生产代码）。

### 处置

用 `/proc/<pid>/cmdline` + `/proc/<pid>/cwd` 捕获原启动参数，**原样重启**（PID 1604671 → 2149397）：

- 4 个相关端点（`human-gates` / `human-gates?status=PENDING` / `crm/writeback-commands` / `crm/writeback-commands?status=PENDING`）**直连与代理均 200**，返回真实数据（`hg-0001-a01-outreach`、`crm-cmd-0001`）；
- 重启后新增 `ERROR` / `NoClassDefFoundError` 计数 = **0**；
- 重启后原 seed 数据（`jny-001` / `CUST-CORP-0001`）仍可查，未观察到数据丢失。

### 防范（后续实施方须遵守）

1. **后端联调期间不要重建 fat jar**；需要验证编译/测试时用 `-DskipTests test-compile`，或先停后端再 `mvn verify`；
2. 若必须重建且后端在跑：**先停后端 → 再 `mvn package/verify` → 再启动**，禁止在运行期覆盖 `target/*.jar`；
3. 本地联调优先用 `spring-boot:run` 或 IDE 热启动，避免"就地替换 jar"这一类操作；
4. 排查此类 500 的**判别特征**：`NoClassDefFoundError`（而非 `ClassNotFoundException`）+ 端点"带参 500 / 不带参 200" + jar mtime 晚于进程启动时间 ⇒ 直接判定为 jar 被热替换，重启即可，不必查业务代码。

---

## FAIL-2026-09-17-01: 两个 Playwright 用例断言陈旧的导航文案（IA 改名未同步到 E2E）

**发现日期**: 2026-09-17
**发现角色**: Tech Lead（三场景人工验证时跑页面冒烟用例 `full-experience.spec.ts`）
**严重程度**: **MINOR**（测试陈旧，非产品缺陷；但使 `npm run e2e` / `make e2e-test` 恒红）

### 现象

```
Running 9 tests using 1 worker
  1) e2e/full-experience.spec.ts:63:3 › 7. shell sidebar navigates implemented routes
    Error: locator.click: Test timeout of 60000ms exceeded.
    Call log:
      - waiting for getByTestId('shell-sidebar').getByRole('button', { name: '信号与互动' })
  1 failed / 8 passed
```

陈旧断言共 3 处（均在 E2E，非单测）：

| 文件:行 | 断言文案 | 现状 |
|---|---|---|
| `frontend/e2e/full-experience.spec.ts:67` | `信号与互动` | 已改名 `经营旅程` |
| `frontend/e2e/experience-shell.spec.ts:18` | `信号与互动` | 已改名 `经营旅程` |
| `frontend/e2e/experience-shell.spec.ts:23` | `证据与知识` | 已改名 `产品解读与知识` |

### 根因

IA 改名改了代码与单测，**漏了两个 Playwright spec**：

- 代码现状：`frontend/src/layouts/navConfig.ts:35`（`经营旅程` → `/engagement`）、`:53`（`产品解读与知识`）；
- 单测已同步：`frontend/src/components/shell/__tests__/AppSidebar.spec.ts:67,73`；
- 改名提交：`11bd3d9`（`证据与知识 → 产品解读与知识`，同提交内更新了 `AppSidebar.spec`）、`1bd4363`（`信号与互动 → 经营旅程`）；
- 两个 E2E spec **未在该批次内更新**。

**权威判定**：代码 + 单测一致，方向是改 E2E，**不是**改导航代码。`/engagement` 与 `/knowledge-map` 路由均未变。

### 影响

- `npm run e2e`（默认配置跑非 live spec）/ `make e2e-test` 恒红，掩盖真实回归；
- 功能无影响：路由与页面行为正常，仅断言文案过期；
- 副作用：两个 spec 会诱导后来者误判为"导航坏了"。

### 附带发现（未处置，待 Owner）

Owner 文书 `docs/governance/OWNER_UAT_W9A_FAIL_2026-08-26.md:24-30` 的权威表仍为旧口径
（`信号与互动`、`证据与知识`，且**无** `产品推荐`），与现行 IA（12 项、含 `产品推荐`）不一致。
**未改写 Owner 文书**（不静默覆盖已批准决策），登记待 Owner 刷新。

### 修复

同步两个 spec 的文案断言；不改导航代码、不改路由、不改合同源。

### 复验

`npx playwright test`（`full-experience.spec.ts` + `experience-shell.spec.ts`）→ 全绿。

---

## FAIL-2026-09-15-01: 索引门禁 `--require` 严格模式对"索引缺失"空转（声明与实现不符）

**发现日期**: 2026-09-15
**发现角色**: Tech Lead（自建门禁的变异复验中被 `test_m14_missing_index_blocks_in_require_mode` 捕获）
**严重程度**: **MAJOR**（门禁承诺"索引缺失/过期即失败"，实际对"缺失"恒返回 0 → 严格模式可被静默绕过）

### 现象

`make index-status STRICT=1`（= `ua_index_gate.py --require`）在文档与规则中被声明为
"索引缺失或过期即失败，用于 TL 收工前阻塞"。实测：

```text
删除 .ua/ 后：
  ua_index_gate.py            → exit 0（预期：本机未建索引属常态，不阻塞）
  ua_index_gate.py --require  → exit 0（缺陷：严格模式未阻塞）
```

根因：`check_redlines()` 对"索引产物缺失"只追加 WARN；`check_freshness()` 在产物缺失时
因无元数据可比对而提前 return，**任何路径都不会为"缺失"产生 FAIL**。

### 影响

- TL 可在"索引根本不存在"的机器上执行 `STRICT=1` 并通过，随后声称"已按 GOV-CFI-001 掌握全局设计"。
- 与 C5（新鲜度声明）叠加时形成**假绿**：约束看起来被门禁保护，实际对最关键的失败模式无判定力。
- 属本仓反复出现的同一类缺陷（"声明式断言 ∘ 无触发路径"，参见 FAIL-2026-09-12 系列）。

### 修复

`check_freshness()` 增加：`--require` 且 `.ua/knowledge-graph.json` 不存在 → FAIL。
默认模式行为不变（保持"本机未建索引不阻塞日常"）。

### 复验

`make index-gate-tests` → M14 由 FAIL 转 PASS；其余 17 个变异仍被捕获；恢复后 PASS（非空转）。

---

## FAIL-2026-09-14-02: 已交付工作包被 stash 后从未回合并，成果"消失"近一周（并导致 Agent 误判为不存在）

**发现日期**: 2026-09-14
**发现角色**: Owner（指出）→ Tech Lead（复核确认）
**严重程度**: **MAJOR**（成果流失风险 + 证据链断裂）

### 现象

Owner 指出"产品解读功能在 2026-09-07 真实存在，绝对被改过"。
复核确认：**Owner 正确**。

- 该功能 = **PI-ARCH-IMPLEMENTATION-01 阶段 B（L10–L13）**，GITS 侧 7 提交 `2ceb66d → 433a21d`，
  73 files / +17428；`docs/pr/PI-ARCH-L10-L13-PR.md` 记载 **`REAL_E2E_PASS=YES`（S1–S17 全 PASS，双实例真实 HTTP）**。
- 2026-09-08 截图（现存于 `evidence/p24-e2e/s1-product-knowledge/`，亦在被 stash 的未跟踪集内）。
- **2026-09-10 因 GK-KE L0 合同工作接管分支，整包被 `git stash`**
  （`stash@{0}: On GK-KE-L0-contract: PI-ARCH-L10-L13 WIP before GK-KE-L0`），
  工作树回退到 09-07 的演示页版本，**此后从未回合并**。

### 我的误判（**这是本条最该记住的部分**）

我据以断言"那一版从未在本仓存在过"的三步全部无效：

| 我的动作 | 为何无效 |
|---|---|
| `grep -rn "深度解读\|产品摘要\|制度解读" frontend/src docs/` → 零命中 | 这些字符串是**产品卡 markdown 的数据内容**，不在前端源码里。**拿数据串去搜代码，等于没搜** |
| `git log --all -S"深度解读"` → 零命中 | 同上；且该版当时**未提交**，只在工作树/stash |
| 结论"从未存在" | **未检查 `git stash`**；且更早一次 grep 已列出 `docs/pr/PI-ARCH-L10-L13-PR.md`，**我看到了线索却没跟** |

⇒ **零命中 ≠ 不存在。** 检索不到时，必须换检索面（stash / 悬挂提交 / 数据 vs 代码 / 文档索引），
而不是把"我没找到"写成"它不存在"。

### 处置（已完成）

从 `stash@{0}`（基线 `2934a9e`）**选择性还原最小完整集**，提交 `1bd4363`，分支
`recover/PI-ARCH-product-catalog`（`feature/GK-KE-L0-contract` 未动，`stash@{0}` 保留）：

- 前端 4：`ProductInterpretationView.vue`、`api/productKnowledge.ts`、`layouts/navConfig.ts`（菜单指向
  `/product-knowledge/interpretation`）、`router/index.ts`
- 后端：`productknowledge` 包（目录服务 + DTO + 控制器）、`ProductKnowledgeVersion` record
- 配置：`application.yaml` 增 `gits.product-knowledge.card-dir`
- 数据：`V021__corporate_product_knowledge_seed.sql`（h2 + mysql）
- 测试 3 个

**验证**：`vue-tsc --noEmit` **0 错误**；`mvnw compile/package` OK；
`GET /api/v1/product-knowledge/cards` → **200，13 张卡**，`interpretable=true` **仅 `PROD-CM-001`**
（与截图说明逐字吻合）；`GET …/PROD-CM-001/interpretation?view=ELIGIBILITY` → **200**，
`minAccountBalance="50 万元"/SUPPORTED`、证据 `SRC-CM-001` / `locatorHint 第十条`（= PR 文档期望值）、
`customerSegment=UNKNOWN` 且 `displayValue=null`（**忠实，不补值**）。

### 未做（给出归属与理由）

| 项 | 理由 | 归属 |
|---|---|---|
| `specs/product-knowledge/*` 5 个合同 | **DIRTY**：HEAD 相对 stash 基线已变动，**不得用旧版覆盖新版**，须**合同先行**逐一合并 | Tech Lead |
| `v11.ts`、`ProductKnowledgeCard.vue` | 一并还原会拖入**无关的商机字段重构**，引发 17 处无关类型错误；目录页**不依赖**二者 | 需单独立项 |
| `make check`、前后端测试 | 未跑（本轮只做编译与端到端实测） | 下一步 |
| **`PAGE_ID='P38'` 冲突** | `KnowledgeMapView.vue:17` 与 `ProductInterpretationView.vue:38` **都声明 P38** | 随 IA 变更一并解决 |

### 教训（写入长期纪律）

1. **检索不得以"零命中"下"不存在"的结论**；必须换检索面。
2. **分支被接管时必须处理未完成成果**：要么合并、要么转分支、要么落盘登记，
   **不得留在 `stash` 里静默丢弃**。本次即为反例。
3. **交付物索引要坚持**：`docs/pr/` 有 PR 文档、`evidence/` 有截图，却无人据此回头核对是否真的落地。

---

## FAIL-2026-09-14-01: 运行期与合同的四处漂移（编制人工测试清单时只读取证命中）

**发现日期**: 2026-09-14
**发现角色**: Tech Lead（编制 `docs/governance/GITS-Bank-人工测试清单-V1.0.md` 时的只读探测）
**严重程度**: MAJOR（①④）/ MINOR（②③）
**环境锚点**: gits-cbanking `3f16d97`、KERT `c65a861`、jar 构建于 09-11 12:45

### ① 6 个端点在 OpenAPI 中已登记，运行期**无映射**（MAJOR）

只读探测所得，报错原文为 Spring 的 `No static resource <path>`：

| 端点（合同已登记） | 实测 | 报错原文 |
|---|---|---|
| `GET /engagement/claims`（`listClaims`） | 404 | `No static resource api/v1/engagement/claims.` |
| `GET /customer-journeys` | 404 | `No static resource api/v1/customer-journeys.` |
| `GET /knowledge-rules` | 404 | `No static resource api/v1/knowledge-rules.` |
| `GET /operating-cases` | 404 | `No static resource api/v1/operating-cases.` |
| `GET /products/versions` | 404 | `No static resource api/v1/products/versions.` |
| `GET /engagement/kyc/{customerId}/insights` | 404 | `No static resource api/v1/engagement/kyc/….` |

- **影响**：**P37 Claim/Evidence 中心页会报错**（`frontend/src/views/ClaimsView.vue` 使用 `listClaims`）；
  其余 5 个前端当前未调用。
- **与既有失败同根**：`OWNER_UAT_W9A_FAIL_2026-08-26.md` 记载的 500（`/api/v1/interactions`）
  就是同一形态 ——「OpenAPI 已登记该 GET；运行中的 API 没有映射」。
  本次可诊断性提升（明确的 404 + 原因），但**同类问题仍有 6 处未清**。
- **处置**：先记。补实现 or 从合同移除 —— **属合同变更，须走合同先行**
  （改合同源 → `make generate` → `make check` → 再改实现）。**未在本次修复。**

### ② 错误响应结构与合同不符（MINOR）

- **实测**（运行期）：`{"errorCode":"NOT_FOUND","message":"No static resource …","timestamp":"…"}`
- **合同权威**（`specs/openapi/gits-kno-api.openapi.json` → `components.schemas.Problem`）：
  `{status, error, message, path, timestamp}`
- ⇒ 字段名集合不同（`errorCode` vs `status`+`error`，缺 `path`）。
  **与「合同 SSOT」规则冲突**；客户端按合同解析会取不到字段。
- **处置**：先记。与 ① 一并处理（同一处 `@ExceptionHandler` 与合同对齐）。

### ③ 导航「客户组合」未指向 P03（MINOR·待 Owner 判定是否为缺陷）

- `frontend/src/layouts/navConfig.ts`：`{key:'portfolio', label:'客户组合', to:'/accounts'}`，
  而**路由表中 P03「客户分层与组合看板」是 `/accounts/portfolio`**；
  且「客户全景」也指向 `/accounts` ⇒ **两个一级项落到同一路由**。
- **影响**：菜单语义与页面身份不符（Owner 在 08-26 已对导航与设计图一致性提出过不通过）。
- **处置**：先记，**待 Owner 判是否为缺陷**（涉及导航语义，编制者不代为定性）。

### ④ 依赖服务不可用时的降级口径**两份文档冲突**（MAJOR·待裁定）

- **实测**：停掉 KERT 8107 后调用 `POST …/prepare-previsit` → **`200` + 空态**
  （`openingLine=""`、`talkingPoints=[]`）；恢复 8107 后 → `openingLine="综合金融服务"`、
  `talkingPoints=2`、`skillSections=7`、`assemblyTrace=13`。
- ✅ **好消息**：**未发现本地补数**，"禁止本地补数"红线守住。
- ⚠️ **冲突**：
  - `evidence/L6/操作说明-L6.md` §4 要求「依赖服务不可用 ⇒ **503 明确报错**；**禁止静默成功**」；
  - `OWNER_UAT_W9A_FAIL_2026-08-26.md` 的处置写「**失败空态**，不本地补数」（Owner 当时要求）。
- **实测行为 = `200` + 空态**：同时满足后者、违反前者。
- **处置**：**先记，不代替 Owner 裁定**。裁定前，人工测试者**必须核对 8107 是否在线**，
  否则会把空态误判为"页面坏了"，或把静默降级误判为"正常"。

### 边界声明

- 本条全部证据来自**只读探测**；**未修改**任何被测实现、合同、`generated/`；
- 未签署任何通过结论；① ② 的修复涉及合同变更，**须 Tech Lead 走合同先行流程另开工作项**。

---

## FAIL-2026-09-11-02: 封版 V1.0.1 证据链两处硬错误 + SemanticPackage schema 分叉

**发现日期**: 2026-09-11
**发现角色**: Tech Lead（对架构委员会 PASS_WITH_REQUIRED_CHANGES 整改的独立机器核验）
**严重程度**: BLOCKER（阻断独立 QA 二次复核与 D 阶段门禁提升）

### 现象

TL 对整改答复（`GITS-KERT_架构委员会整改答复_AC01-04_V1.0.md`）声称的"唯一证据链"做独立机器核验，发现三处不实：

1. **受控目录 tree hash 笔误**（已修正）：整改答复 + 独立QA提示词 + STATE.json 三处写 `daa9b511...`，真实值 `git rev-parse HEAD:docs/dd/gk-ke-contract` = `8de275b722f7d65186f3f0691973f28f3c51b8b3`。已由 TL 勘误修正为真实值。

2. **SemanticPackage.schema.json 权威源与交付包分叉**（未修复，需 Feature Pilot）：
   权威源 `specs/gk-ke/v1/schemas/SemanticPackage.schema.json` 含 `writeOwner`/`writeEntry`/`authorityScope` 三字段（WP-R4-1 任务6 补的 F03 权威矩阵整改），
   但交付包 `docs/dd/gk-ke-contract/schemas/SemanticPackage.schema.json` 仍是旧版（缺这三字段）。
   其正例 `examples/positive/SemanticPackage.json` 同样分叉。
   其余 19 schema + 59 example 均 byte-identical，分叉仅 SemanticPackage 一处。

3. **整改答复 AC-03 声称"byte-identical 0 差异"不成立**：见上，SemanticPackage 分叉直接推翻该声明。

### 影响

- 封版 V1.0.1 交付包缺少 F03（权威矩阵）整改的核心成果（writeOwner/writeEntry/authorityScope）。
- 独立 QA 按提示词执行会发现 tree hash 不符（已修正）与 schema 分叉，无法给出 QA_PASS。
- AC-03「Git-QA 一一对应」实际未关闭，整改答复的"AC-01/02/03 全部完成"声明不成立。

### 处理

- [x] tree hash 笔误：TL 已勘误 3 处（整改答复、QA提示词、STATE.json）。
- [x] SemanticPackage schema 分叉：Feature Pilot 已重新同步权威源 → 交付包（byte-identical，diff -r 0 差异），重跑 validate_package.py（148/0）、gk_ke_contract_examples.py（20/40）、verify_simulation.py（PASS），重新封包 V1.0.2。新三值锚点：HEAD `886f7104f47bc3fa7ed1de1c95b91e3aa1cda13e`、tree `4c5f5373c83386d27ea996293a49ee7f3b9f10ce`、ZIP `GK-KE-CONTRACT-V1.0.2_REVIEW.zip` SHA-256 `b21638abef8eb0e271c2190303c8f5dfaa1609a5c82269db2c20f451d97a5ad0`（145/145 逐文件一致，0 差异）。整改答复/STATE/QA提示词证据链锚点已同步更新。
- [x] loop_guard 状态枚举缺口（TL 决策）：`sealed_pending_qa` 是非标准状态，破坏 loop_guard ALLOWED_STATES。TL 决策归一化为标准态 `ready_for_independent_qa`（封版二次复核语义由 EVIDENCE.json 的 `sealing_v1_0_2` 字段 + QA 提示词附录承载，不新造顶层 status）；Baton 从 `owner` 回退到 `independent_qa`（V1.0.2 尚未 QA 二次复核，不能越级进 Owner）。修复后 `make memory-check` / `make evidence-check` 均 PASS。

---

## FAIL-2026-09-10-01: S4 建议书草稿各章内容完全相同 — KERT 未接真实 LLM

**发现日期**: 2026-09-08（修复），2026-09-10 复测确认
**发现角色**: E2E Owner
**严重程度**: MAJOR（草稿无业务价值，不影响链路连通性）

### 现象

`POST /api/v14/proposals`（SP-20）返回 SUCCESS，但 CH01~CH10 每章正文逐字相同，
均为「CUST-CORP-0001为制造业客户，经营基本正常，存在金融需求（确定性样例…）」。

### 根因（非数据样本、非 LLM 质量，而是根本没调 LLM）

1. `Leibniz-KERT/src/kert/infrastructure/adapters/llm.py` `create_llm_adapter()`
   仅当 `KERT_LLM_BASE_URL` + `KERT_LLM_API_KEY` + `KERT_LLM_MODEL` 三者齐备才用真实适配器，
   否则静默退化为 `DeterministicLlmAdapter`。启动时只设了 `DEEPSEEK_API_KEY`，三个 `KERT_LLM_*` 缺失。
2. `DeterministicLlmAdapter` 的 proposal 分支对所有章节用同一段硬编码模板，
   只替换 chapterId/chapterName/industry，丢弃全部 chapterContext 真实企业数据。

### 修复

1. 主修复：启动 8107 注入 `KERT_LLM_BASE_URL=https://api.deepseek.com/v1`、
   `KERT_LLM_API_KEY`、`KERT_LLM_MODEL=deepseek-chat`、`KERT_LLM_TIMEOUT=180`。
2. 兜底加固：`DeterministicLlmAdapter` 新增 `_sample_proposal()`，按 chapterId 分化
   10 章叙述焦点并引用 chapterContext 真实字段，缺失字段进 unknowns 而非编造；
   `KERT_LLM_TIMEOUT` 改为可配（原硬编码 60s）。
3. 回归防护：`frontend/e2e/p24-s4-wizard.live.spec.ts` 断言各章正文互不相同
   （`new Set(bodies).size === bodies.length`），并禁止出现「确定性样例」。

### 复测结果（2026-09-10）

```
[s4] 200 in 31.6s status=SUCCESS draftLen=14145 citations=111 unknowns=53
[s4] headings=36 bodies=34 uniqueBodies=34 renderedLen=14145
1 passed (37.7s)
```

修复前：1085 字 / 10 章全同 / 16 引用 / model=deterministic_fallback。
修复后：14145 字 / 34 章正文全部唯一 / 111 引用 / model=deepseek-chat。

---

## Mapper XML Record 适配修复 — E2E 验证失败记录

**验证日期**: 2026-08-12
**验证角色**: E2E Owner
**分支**: feature/v11-frontend-depth-remediation

---

### F-1: FactReconciliationCaseMapper.xml 引用不存在的内部类 [BLOCKER]

**严重程度**: BLOCKER — 阻断所有集成测试

**文件**: `adapters/persistence-relational/src/main/resources/mapper/foundation/ontology/FactReconciliationCaseMapper.xml`

**行号**: 21

**现状**:
```xml
<arg column="status" javaType="com.gien.gits.ontology.FactReconciliationCase$ReconciliationStatus"/>
```

**期望**:
```xml
<arg column="status" javaType="com.gien.gits.ontology.ReconciliationStatus"/>
```

**原因**: `ReconciliationStatus` 是顶级枚举类 (`com.gien.gits.ontology.ReconciliationStatus`)，不是 `FactReconciliationCase` 的内部类。

**影响**: MyBatis 解析 Mapper XML 失败 → SqlSessionFactory 创建失败 → 所有 43 个集成测试 ERROR。

---

### F-2: 6 个 Mapper XML 的 INSERT 语句中 Instant 字段缺少 InstantTypeHandler [MINOR]

**严重程度**: MINOR — H2 兼容模式下可能不阻塞，但与项目规范不一致

**规范要求**: 所有 `java.time.Instant` 字段在 INSERT/UPDATE 中必须指定 `typeHandler=com.gien.gits.adapter.persistence.common.typehandler.InstantTypeHandler`

| 文件 | 缺失字段 |
|------|----------|
| `RelationshipReportMapper.xml` | `createdAt`, `updatedAt` |
| `ProductKnowledgeCardMapper.xml` | `createdAt` |
| `BankRelationshipSnapshotMapper.xml` | `createdAt` |
| `FactReconciliationCaseMapper.xml` | `createdAt`, `updatedAt` |
| `CreditFacilityMapper.xml` | `createdAt`, `updatedAt` |
| `TransactionRecordMapper.xml` | `createdAt` |
| `GroupRelationshipMapper.xml` | `createdAt` |

**注意**: `OpportunityMapper.xml` 的 `expectedCloseDate` 是 `String` 类型，不需要 InstantTypeHandler（已排除）。

---

## 验证通过项

| 检查项 | 结果 |
|--------|------|
| 编译 + 单元测试 (persistence-relational -am) | ✅ 19 tests, 0 failures |
| 所有 33 个 Mapper XML 使用 `<constructor>` 模式 | ✅ 无残留 `<result property=...>` |
| PrevisitReportContentMapper productSchemes typeHandler 一致性 | ✅ resultMap 和 INSERT 均使用 ProductSchemeListTypeHandler |
| 其他 `$` 内部类引用 (17 处) | ✅ 全部为真实内部类/枚举 |
| 已有 INSERT 中 InstantTypeHandler 覆盖 | ✅ 大部分 Mapper 已正确添加 |

---

## 退回建议

退回至 Feature Pilot 修复 F-1 (BLOCKER) 和 F-2 (MINOR) 后重新验证。

## FAIL-2026-12-10-01【已闭环】: `proposalDraft.spec.ts` 新增 parseDraftInline 断言把 Markdown 标记计入纯文本

**发现日期**: 2026-12-10
**闭环日期**: 2026-12-10（同日）
**发现角色**: 前端实现（P24 新建建议书报告式升级，新增展示层切分单测）
**严重程度**: 低（新增测试期望错误，非实现缺陷；其余 53 项单测通过）

### 现象

```
FAIL src/composables/__tests__/proposalDraft.spec.ts > parseDraftInline > 逐字保留文字，仅标注加粗/代码/来源/事实标签类型
Expected: "**交易规模。** 客户月均交易量为 2.8 亿元。（F，来源：...）【C】"
Received: "交易规模。 客户月均交易量为 2.8 亿元。（F，来源：...）【C】"
```

### 根因与处置

`parseDraftInline` 设计为由元素承载行内标记：`strong` token 的 `text` 去掉 `**`，渲染时由 `<strong>` 呈现，
以保证「不使用 v-html、逐片段渲染」且正文字符不重复。测试断言应把 `strong` 还原为 `**text**` 后再比对原文，
而非要求 token 文本包含标记本身。已修正断言并复跑。

## FAIL-2026-12-10-02【未闭环 · 既有门禁/环境】: `make check` 在 P24 前端升级验收时失败

**发现日期**: 2026-12-10
**发现角色**: E2E 验收（浏览器验收后补跑仓库门禁）
**严重程度**: 与本轮前端改动无关的既有/环境问题；不构成对本次改动的指控

### 现象

```
INTEGRITY FAILURES: ['contract-check', 'loop-instances']
READINESS NOT MET:  ['semantic-consumption']
TOOLS NOT RUNNABLE (BLOCKED): ['contract-examples', 'capability-probe', 'chain-trace']
gk-ke-gates: 17/23 通过（其中 1 项无法判定）；gk-ke-chain-trace: ModuleNotFoundError: No module named 'pyarrow'
make: *** [Makefile:25: check] Error 1
```

### 边界说明

本轮只改 `frontend/src/components/proposal/ProposalDraftView.vue`、`frontend/src/views/ProposalWizardView.vue`、
`frontend/src/composables/proposalDraft.ts` 及其单测，未改 `specs/`、`generated/`、`loops/`；
前端侧 `npm test` 462/462、`vue-tsc --noEmit`、相关 Playwright E2E 9/9 均通过。
`make check` 运行会写入 `evidence/gk-ke-capability-probe/report.json`，该工具产物已恢复为 HEAD 版本，未纳入本轮交付。
修复门禁依赖（pyarrow/jsonschema 等）与 integrity 项需 Owner 另行裁决，不在本轮范围。

## FAIL-2026-12-11-01【已闭环（除索引）· 门禁链环境/权限/实例棘轮】ONTO1 Wave -1 授权验证与修复

**授权**：Owner 2026-12-11「需要我决定的事项都授权」＝环境依赖修复、`generated/` 只读权限、两个 Loop 实例处置、失败留痕、探针副作用回退。
**角色与边界**：`tech_lead`，Baton 未交接。未改 `specs/`、`generated/` 内容、`EVIDENCE.json`、Gate 状态；未记 `QA_PASS`、未代签、未执行 `make generate`（`loops/ONTO1-ontology-split/LOOP.yaml:358` Wave -1 只读锚定）。与 `FAIL-2026-12-10-02` 为同一组门禁问题，本轮由 Owner 授权后闭环。

### 首轮复现（修复前）

- `make check` RC=2：`17/23`；`INTEGRITY FAILURES: ['contract-check', 'loop-instances']`；BLOCKED `contract-examples` / `capability-probe` / `chain-trace`；`semantic-consumption` NOT_MET；`gate-injection-tests` INCONCLUSIVE。
- `make contract-verify` RC=2：Maven 依赖解析失败，13 个 `com.gien.gits:*:0.1.0-SNAPSHOT` 本地制品缺失，`scripts/contract-verify.sh` 根本没执行。
- `python3 scripts/onto1_wave0_readiness.py --precheck` RC=2：`R2 NOT_READY(rdflib unavailable)`。
- `make index-status STRICT=1` RC=2：`.ua/knowledge-graph.json` 缺失。

### 根因（逐条回源）

| 项 | 根因 | 回源 |
|---|---|---|
| `contract-check` | **不是合同漂移**；生成物与合同源逐文件哈希比对已通过，失败在写权限位检查（61 个文件均为 644） | `scripts/contract_pipeline.py:330-339`；`generate()` 在 `:304` 置 444 |
| `loop-instances` | 2 个新增不合规实例 `DEMO-HARDENING` / `GK1-registry-map-core`；`REVERSE-GATE` 与 `MANUAL-GATE` 仅为可见性打印 | `scripts/loop_guard.py:237-253`、`:340-347` |
| 3 个 BLOCKED | `Makefile:7` 令门禁链走 `.venv/bin/python`，`scripts/run_gates.py:33` 以 `sys.executable` 传给全部子门禁；venv 缺 `jsonschema` 与 `pyarrow`，系统 `python3` 有 `jsonschema` 却缺 `rdflib` ⇒ 无单一解释器可判定 | 依赖矩阵实测：`python3` = jsonschema 有 / pyarrow 无 / rdflib 无；venv = rdflib 有 / jsonschema 无 / pyarrow 无 |
| `make contract-verify` | 本地仓库无 SNAPSHOT 模块制品；`./mvnw` 与系统 `mvn` 均卡在 `dependency-check:12.1.0` 下载 NVD 444,776 条记录（**不是带宽问题**） | `/tmp/onto1-mvn-system-install.log`；`-Ddependency-check.skip=true` 后 29.5s `BUILD SUCCESS` |
| `gate-injection-tests` | 21 项受控失败被检出；`probe-mutation-tests`（自指）与 `semantic-consumption`（独立性）正当排除并显式列为 UNCOVERED ⇒ 结论为 INCONCLUSIVE | `scripts/run_gates.py:100` |

### 修复动作

1. `generated/` 全部 61 个文件 `chmod 444`：内容聚合哈希前后均 `1efd245abd794e9d…`、git 零 diff；`contract-check: PASS`。未跑 `make generate`，未手改生成物内容。
2. `pip` 安装被代理 `Tunnel connection failed: 502 Bad Gateway` 阻断 ⇒ **未重试、未绕过网络**；改从本机同为 Python 3.12.3 的目录复用：`jsonschema 4.10.3` + `attrs` + `pyrsistent`（系统 dist-packages）、`pyarrow 26.0.0`（KERT venv）、`numpy 2.5.3` + `numpy.libs`（lightrag venv）到 `.venv`（gitignore，不入库）。`contract-examples` 转 PASS（20/20 正例、41 负例），`capability-probe` 转 PASS（PASSED=7 / NOT_PROBED=0），`chain-trace` 转 PASS。
3. `mvn --batch-mode --no-transfer-progress -DskipTests -Ddependency-check.skip=true install` ⇒ 14 模块 `BUILD SUCCESS`；`MAVEN_OPTS='-Ddependency-check.skip=true' make contract-verify MVNW=mvn` ⇒ RC=0，12 个契约测试全绿、127 个合同文件零缺失。
4. `loops/_instance_baseline.json` 追加 2 条冻结与 `$amendment`。**合规整改被判定不可行**：`GK1` 的 `contract_check-20260910T184804Z.log` 在磁盘与 git 历史中均不存在，而 `EVIDENCE.json` 登记 `pass`；`DEMO-HARDENING` 缺 4 个结构文件、`LOOP.yaml` 为 YAML 且 gates 为 dict、`STATE.json` 无 `baseline_commit` —— 补齐需改写已完成 Loop 的权威记录并发明门禁命令，属篡改/回退，故按 Owner 授权改走「如实冻结」。

### 复跑结果

| 命令 | RC | 结论 |
|---|---|---|
| `make check` | 0 | 22/23 PASS，1 INCONCLUSIVE；无完整性失败 |
| `make contract-verify` | 0 | PASS（12 tests / 127 files） |
| `.venv/bin/python scripts/onto1_wave0_readiness.py --precheck` | 0 | PASS（R6/R7 按语义排除） |
| `make index-status STRICT=1` | 2 | **仍 FAIL：INDEX_ABSENT** |

### 未闭合 / 不得宣称

- `make index-status STRICT=1` 仍 FAIL：`.ua/` 目录不存在；`/usr/bin/ua` 是 Ubuntu Pro CLI 而非索引生成器；刷新须走 `docs/governance/CODE-FACT-INDEX-PROCESS.md` 的 IDE `/understand` 流程。**未伪造 DERIVED 索引产物**，声明 `INDEX_ABSENT`。
- `semantic-consumption` = NOT_MET（真实业务语义消费缺口；readiness 不计入完整性失败，但必须如实声明）· `gate-injection-tests` = INCONCLUSIVE（≠ 通过）。
- `loop-instances` 转 PASS **不等于** 两个 Loop 合规：仅为计数/列名/冻结；与 `scripts/loop_guard.py:307`「基线条目数不得增长」冲突，须由 ADR 或专用 Loop 追认。
- ONTO1 的 `gate_state.current` 仍 `RETURN_TO_HLD`、Wave 0 仍 BLOCKED、`EVIDENCE.json.independent_qa.status` 仍 `pending`；**`make check` 命令通过 ≠ Gate 解锁 ≠ DESIGN_APPROVED**。
- 门禁运行会重写 `evidence/gk-ke-capability-probe/report.json` 与 `evidence/gk-ke-chain-trace/trace.json`，已按授权回退为 HEAD 版本，不纳入交付。


## FAIL-2026-12-11-02｜独立只读评审发现（ONTO1 SIM 批次；先登记后修）

**来源**：Owner 转达的一次独立只读评审（**候选评审意见，不登记为 QA_PASS**）。登记角色 `tech_lead`，Baton 未交接，`RETURN_TO_HLD` 未变。评审判定：作为「未越界的沙箱演练」可接受；作为「技术设计基线定型、判据有牙齿、只差签 14」**不通过**。

| # | 类别 | 发现（逐条） | 回源（文件:行） |
|---|---|---|---|
| A1 | 事实错误 | 「产品关系 40 处全隔离、零实例」错误。实测 30 条 SIM 已批准关系三元组（12 requiresProduct + 18 complementsProduct），30 实例 / 10 未解析；`LOOP.yaml` 的 12 是旧口径 28 投影 + 12 隔离 = 40 引用，且 `quarantinedAliases` 现为空集 ⇒ 10 与 12 为版本口径差，不是同一事实的两种说法 | `specs/knowledge-architecture/instances/product/sim/product-relations.SIM.ttl:1-7,25`；`specs/knowledge-architecture/instances/product/UNRESOLVED.json`（`relationInstances=30`,`unresolvedReferenceCount=10`）；`specs/knowledge-architecture/instances/product/projection-config.json`（v1.1.0, `aliasMap=6`,`pendingProductCards=4`,`voidReferences=2`,`quarantinedAliases=0`）；`loops/ONTO1-ontology-split/LOOP.yaml:136-141` |
| A2 | 传播面 | 同一错误已写进 Owner 确认过的决议草案及多处证据 | `docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1/PROVENANCE.json:92-96`；同目录 `README.md:48`、`build_sim_artifacts.py:323,390`、`wave_rehearsal.py:237`；`loops/ONTO1-ontology-split/EVIDENCE.md:338,345`；`docs/dispatch/ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:87-88` |
| B1 | 伪通过 | 演练器 CQ4/5/6 不是冻结 08 号矩阵的 CQ4 版本可重放 / CQ5 能力可见可执行 / CQ6 动作与回执，三者一个都没执行；verdict 为写死字符串 | `wave_rehearsal.py:235-242`；`docs/review/ARCH-ONTO-2026-001-rereview-package/08-CQ语义验收矩阵.md:41,53,65` |
| B2 | 伪通过 | 「R1~R9 8/9（R7 钉值）」编号不符 DRAFT：R7=元数据完备性、R8=版本可追溯与变更影响面、R9=引用完整性与 import closure；演练器 R1 恒真式、R7/R9 为字面量 | `wave_rehearsal.py:211-226`；`docs/architecture/ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:117,127,137` |
| B3 | 伪通过 | 「ACTIVE 1/5」来自写死 `independent_version_line: True` | `wave_rehearsal.py:124-127`；传播到 `README.md:90,94`、`rehearsal/wave-rehearsal-report.json:56,82-92`、`STATE.json:268-270`、`EVIDENCE.md:345`、`memory/INDEX_BASIS.md:232` |
| C1 | 模型偏差 | L2 新增属性 3 条与冻结 03 号 CSV 不一致：`segmentOf` 方向相反、`projectionOf` 的 range、`evidenceOf` 的 range | `03-逐术语权威矩阵-22字段.csv:77,81,82` 对 `tbox/l2-kert-metamodel.sim.ttl:81-84,73-76,65-68` |
| C2 | 模型偏差 | L1 `memberOfGroup`/`connectsFrom`/`connectsTo` 与 CSV / 04 号（Party）不一致，设计附录 A 写 LegalEntity | `03-...csv:66-69`；`04-基线32项映射表.md:60`；`docs/architecture/ONTOLOGY-SPLIT-DESIGN-V2.0-REVIEW.md:322` |
| C3 | 待裁定 | `segmentOf` 方向在 KERT 两条流水线相反 | `/home/szf/dev/Leibniz-KERT/src/kert/application/extract.py:248`；`scripts/seed_customer_knowledge.py:355` |
| C4 | 出处偏差 | 「六必填」应为 `sourceSystem`/`objectType`/`originalId`/`validFrom`/`extractedAt`/`authorizationBasis`；SIM 丢了 `validFrom`、多了 `sourceVersion` | `docs/dispatch/ONTO1-D4-决策包-V1.0.md:122-127` 对 `PROVENANCE.json:105-112` |
| C5 | 措辞 | 「冻结为设计基线」不成立；§11 标题缺候选标注 | `PROVENANCE.json:20`、`README.md:72`、`EVIDENCE.md:350,352` |
| D1 | 守卫无牙 | 独立评审 9 个语义破坏变异全部放行（domain/range 对调、range 改成 CustomerRole、删全部 domain/range/subClassOf、除 4 类外全改名、SHACL minCount 1→0、targetClass 改 Party、SKOS 概念 3→0、32 条映射 target/disposition 全篡改、README/Schema/PROVENANCE 写 ACTIVE/生产命名空间/DESIGN_APPROVED）；唯一被拦的是「六字段齐全的合法 SourceIdentifier」 | `onto_split_sim_check.py:1-254`（C1~C10 与 `--selftest` 仅覆盖计数/权限/字符串） |
| D2 | SHACL | 形状缺 `sh:message` 具名码、`sh:datatype`、`sh:minLength`；无法对缺 authorizationBasis / 空串 / 非日期 / 数字 ID 给具名拒绝 | `tbox/shapes.sim.ttl`；`build_sim_artifacts.py` 形状生成段 |
| E1 | 待办 | 需用项目真实引擎 Jena 6.2.0 + `ShaclValidator` 对 SIM 形状跑正反例并断言目标节点数 > 0；属已授权「自动化测试与消费者影响分析」 | `pom.xml:20`；`adapters/semantic-jena/src/main/java/com/gien/gits/adapter/jena/JenaSemanticRepositoryAdapter.java:42-45`；`LOOP.yaml:87-93` |
| F1 | 交接错误 | 「唯一需 Owner 动作是签 14，之后自动门禁更新」不成立：附录 A 第 5 条让 V8 改写以 V1~V9 `ACCEPTED` 为生效条件，而 V8 改写前必然不通过 | `NEXT_SESSION.md:707`；`ONTO1-单人Owner最小操作方案-V1.0-CANDIDATE.md:59,94`；`OWNER-DECISIONS-2026-09-21-LANDING.md:236-238`；同文件 `:667,:700` |
| F2 | 台账 | `SIM-OPEN-01~05` 已不存在、`PROVENANCE.json:105` 措辞、顶层 `index_freshness` 仍 `INDEX_FRESH` | `EVIDENCE.md:338`；`PROVENANCE.json:105`；`STATE.json:96-99` |
| G1 | Owner 决定 | ONTO1 留 SIM 车道、不追求 `DESIGN_APPROVED`、不再列签 14 为 Owner 动作、不再备签署材料；六项代决策中 D2/D5 不予确认，其余四项方向保留；D1 的 pySHACL 与 Kuzu 标「未验证」 | Owner 本次指令；`PROVENANCE.json:19-27` |

**修复顺序**：A（事实）→ B（撤标签）→ C（登记偏差，不冻结）→ D（守卫）→ E（真验证）→ F（交接/台账）。**本条为失败登记，修复完成前不得宣称通过**；独立评审意见不得登记为 `QA_PASS`。

### FAIL-2026-12-11-03｜E 项 Jena 真验证首轮红测（Feature Pilot）

- 角色：`feature_pilot`（已从 `tech_lead` 声明切换；`loop_guard --loop` / `memory-check` / `evidence-check` 均 PASS）；Gate 仍 `RETURN_TO_HLD`，未改 `LOOP.yaml`。
- 命令：`mvn -o -q -pl adapters/semantic-jena -am -Dtest=Onto1SimShapeValidationTest -Dsurefire.failIfNoSpecifiedTests=false test` ⇒ RC=1，`Tests run: 8, Failures: 8`。
- 失败内容：8/8 均因 `targetNodeCount` 返回 0：`Shapes.parse(graph).getTargets().getTargetClasses()` 在 Jena 6.2.0 未给出 `sh:targetClass siml1:SourceIdentifier`，导致 `candidateShapeIsTraceableAndDeclaresSourceIdentifierTarget` 与 7 个正/反例的「目标节点数 > 0」断言失败。
- 待修：改为直接从形状图按 `sh:targetClass` 谓词取目标类集合，再在数据图按 `rdf:type` 计数；不降低「目标节点数 > 0」这一判据。

## FAIL-2026-12-11-04｜第二轮独立复核收尾清单（先登记后修）

**来源**：Owner 转达的独立复核结论「A~F 整改有条件通过，25 行修复表逐行属实」。性质：候选评审意见，**不登记为 `QA_PASS`**。登记角色 `tech_lead`，Baton 未交接，`RETURN_TO_HLD` 未变；只改现有文件（必要的测试资源除外，见第 1 项）。红线：不签、不代勾、不改 14 号页；不改 `specs/`、`generated/`、`docs/review/`、`LOOP.yaml`；不提升 Gate、不记 `QA_PASS`；不用 `git add .`。

| # | 类别 | 发现 | 回源（文件:行） |
|---|---|---|---|
| P1 | 提交前阻断 | `Onto1SimShapeValidationTest.java` 依赖**未入库**候选目录；实测去掉候选目录后 8 个测试全部报错、`mvn test` 失败。须二选一：(a) 形状复制进模块测试资源并注明来源路径与 sha256；或 (b) 候选目录缺失时用 `Assumptions` 显式跳过并在证据写明「跳过 ≠ 通过」。**改完并复核前不得 `git add` 该文件** | `adapters/semantic-jena/src/test/java/com/gien/gits/adapter/jena/Onto1SimShapeValidationTest.java:38-201` |
| U1 | 上次未做完 | `MODELING-RULES.md` 生成段仍用自创 R1~R9 编号与标题；须改用 `ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:42-137` 的原标题与编号，并注明「冻结判据未执行」 | `docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1/wave_rehearsal.py:110-115`；`docs/architecture/ONTO1-L1-建模规则R1-R9修订版-DRAFT.md:42-137` |
| U2 | 上次未做完 | `NEXT_SESSION.md:691` 仍写「O-06 隔离 40 处」；`:695` 段标题未标已更正；`:699` 的 8/9、CQ4~CQ6 PASS、ACTIVE 1/5 与 `:700` 的「签 14」未逐条标注撤回或被 Owner 决定取代 | `loops/ONTO1-ontology-split/memory/NEXT_SESSION.md:691,695,699,700,705,719` |
| S1 | 陈旧表述 | 候选目录 `README.md:34` 仍写「10 判据 + 9 组变异」；`:102` 与波次表格仍写「真跑一遍」「已交付」 | `docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1/README.md:34,102,105-113` |
| S2 | 陈旧表述 | `PROVENANCE.json:270` 的 `notDone` 措辞与 `EVIDENCE.md:348` 不一致（应写明未记任何门禁结论，含 `DEV_SELF_CHECK_PASS`） | `docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1/PROVENANCE.json:270`；`loops/ONTO1-ontology-split/EVIDENCE.md:348` |
| S3 | 陈旧表述 | `STATE.json:250`、`:293` 的 10/10、9/9 未标历史值；缺与 `ROLE_BOARD.yaml.repair_20261211_independent_review` 对应的本轮整改记录块（13/13、19/19、Jena 8/8） | `loops/ONTO1-ontology-split/STATE.json:250,293`；`loops/ONTO1-ontology-split/memory/ROLE_BOARD.yaml:338` |
| S4 | 门禁副作用 | `evidence/gk-ke-chain-trace/trace.json` 被 `make check` 改写；按 `FAILURES.md:604` 做法回退为 HEAD 版本，或写明保留理由 | `evidence/gk-ke-chain-trace/trace.json`；`FAILURES.md:604` |
| G1 | 守卫建议 | C11 仅覆盖 11 条属性（03 CSV 全部 36 条对象属性、其中 33 条带域/值域，写「见基线OWL」的须回基线取）；C13 缺具名属性名单 | `onto_split_sim_check.py:306,375`；`03-逐术语权威矩阵-22字段.csv` |
| G2 | 守卫建议 | C9 仍是「句中有否定字就放行」；须改逐行白名单，加中文关键词（已生效、已激活、冻结为、设计基线定型、只需签、只需签署）、键名大小写不敏感（active/frozen/design_approved）、verdict 值 PASS | `onto_split_sim_check.py:114,265` |
| G3 | 守卫建议 | 缺 `PROVENANCE.inputFacts` 的 30/10/0 与输入文件实算比对；缺 `namedRejections` 不得再出现 `QUARANTINED_UNRESOLVED 40 处` 的判据 | `onto_split_sim_check.py`；`PROVENANCE.json:178-185,259` |
| G4 | 守卫建议 | `wave_rehearsal.py` 的 `validate()` 缺四项：五条件文件 `satisfied=0` 且 `verdict=NOT_EVALUATED`、G6 三跃迁 attained 全 false、汇总字符串与逐条判定一致、`report.gateStateUnchanged` 等于固定值 | `wave_rehearsal.py:315-370` |
| G5 | 守卫建议 | `--selftest` 缺 11 组变异：`ofCustomer` range 改 LegalEntity、`cardOfProduct` range 改 CustomerRole、L3 属性改名、`supersedesVersion` range 指 `siml3:Task`、`describesProduct` 全改指客户、`sh:pattern` 改 `.*`、README 写「本目录已 ACTIVE，不再等待任何批准」、README 纯中文「冻结为设计基线」、PROVENANCE 写 `"frozen": true`、rehearsal 冻结 CQ/R verdict 写回 PASS、`inputFacts` 改回 40 处、README 写回「Owner 只需签 14」 | `onto_split_sim_check.py:430-519`；`wave_rehearsal.py` |
| G6 | 守卫建议兜底 | 若 G1~G5 不做，须在 `README.md:123` 加限定「守卫只对已登记的 11 条属性、形状结构、计数和精确英文标签有效」 | `docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1/README.md:123` |
| O1 | Owner 口径 | 「10 与 12」**不需要 Owner 裁定**：`projection-config.json` 已记 `OWNER-DECISION-2026-09-22-D2`，现行事实为 10，`LOOP.yaml:136-141` 是旧快照；回复里不得再列为需 Owner 口径 | `specs/knowledge-architecture/instances/product/projection-config.json`；`loops/ONTO1-ontology-split/LOOP.yaml:136-141` |

**修复顺序**：先登记（本条）→ P1 → U1/U2 → S1~S4 → G1~G5（不做则 G6）→ 终验与收工落盘。**本条为失败登记，修复复核完成前不得宣称通过**。

### FAIL-2026-12-11-05｜G5 加固后的 T5 变异未拦下（先登记后修）

- 命令：`.venv/bin/python onto_split_sim_check.py --selftest` ⇒ RC=2，`onto1-sim-selftest: FAIL (30/31)`，唯一失败 `[T5] FAIL expected=C7_ABOX_FIXTURES got=[]`；其余 30 组（含 `--gate` 15/15、波次 `--gate` 11/11、`--selftest` 12/12）通过。
- 根因：`mutate()` 的 T5 用 `replace("simprod:", "simcust:")` 连 `@prefix` 声明一起改，`@prefix simcust:` 被重定义为 `.../abox/product/`，13 条 `describesProduct` 的宾语仍解析到产品 IRI，C7 的 `good_links` 保持 13 ⇒ 变异未构成语义破坏。
- 待修：只替换 `siml2:describesProduct` 的宾语为已声明且类型为 `siml1:CustomerRole` 的 `simcust:CUST-CORP-0001`，不动前缀声明；不降低 `expected=C7_ABOX_FIXTURES`、不放宽任何其他判据。
- 回源：`docs/architecture/candidates/ONTO1-SIM-4LAYER-V0.1/onto_split_sim_check.py:703-705,762,315-334`；`abox/sim-knowledge-cards.ttl`；`abox/sim-customers.ttl`。

## FAIL-2026-12-12-01｜独立复核新发现 6 项（**先登记后修**；后续已修 N1/N3/N4/N5，N2/N3/N4 仍有漏点见本节末）

**来源**：独立复核人 2026-12-12 审核结论第 4 点「新发现 6 个问题，不影响已声明的结果，等交付方登记」。同结论另载：收尾清单 A~K 逐条属实、数值复跑相同、无越界无伪通过、两处口径偏离（13/19 → 15/31）接受、复核人「**不宣布通过，是否接受由 Owner 决定**」（原登记误写为「决定通过」，据独立顾问 2026-12-13 更正）。完整 24 行表已由独立顾问 2026-12-13 补全回传（见本节末）。性质：独立复核意见，**不登记为 `QA_PASS`、不提升 Gate**；`RETURN_TO_HLD`、Wave 0~3 + `owner_activated` BLOCKED、Baton `tech_lead`、`INDEX_ABSENT` 均未变；`14` 号页哈希 `df2933d1…`、两个 Jena 测试文件当时未 `git add`（该状态已于 Owner 2026-12-13 授权提交后失效，提交 `b72b8bb…`）。登记角色 `tech_lead`，只改本文件。

| # | 类别 | 发现 | 回源（文件:行） |
|---|---|---|---|
| N1 | 守卫盲区（复核人标「最值得修」） | `scan_claims()` 的 `walk()` 只对 `dict` / `list` 递归；JSON **数组内的字符串元素**不进入中文关键词/禁用标签检查，状态句放进数组即无人查。`PROVENANCE.json.notDone` 等字符串数组正是该形态 | `onto_split_sim_check.py:203-222`（字符串检查只在 dict 分支 :211-218；list 分支 :220-222 不查 str）；`PROVENANCE.json:262-271` |
| N2 | 守卫方法论 | 仍靠枚举黑名单：禁用标签、中文关键词、键名白名单均为有限集合，换写法即漏。复核人称「上一轮的老漏洞也还剩 3 个没堵」；原 24 行表「新②」只写编号未给改法与位置（复核人疏漏），**独立顾问 2026-12-13 已补全 N19/N20/A03 三项的改法与位置**，另补 14 个第三轮探针，见本节末 | `onto_split_sim_check.py:85-91`、`:204-247`、`:523-525`；`wave_rehearsal.py:374-380,397-425` |
| N3 | 演练器校验不全 | `validate(dest, report)` 收的是内存 `report`；G10 只比对其汇总字段与磁盘 `irules`/`five`/`active-verification` 等文件，不重新读取并校验 `wave-rehearsal-report.json` 磁盘副本中的汇总字段（如 `technicalShapesDelivered`、`authoritativeLanding`、`waves.*.status`），磁盘汇总被单独改写无判据覆盖 | `wave_rehearsal.py:350,393-400,476-477`；`rehearsal/wave-rehearsal-report.json` |
| N4 | 缺回归检查 | U1（MODELING-RULES 自创 R1~R9 编号）与 S2（`PROVENANCE.notDone` 旧措辞）两处修复无对应变异复验，退回旧写法无人拦；`--selftest` 的 T1~T12 与演练器 M0~M11 均不含这两类回退 | `onto_split_sim_check.py:755-773`；`wave_rehearsal.py:420-434`；`wave_rehearsal.py:110-121`；`PROVENANCE.json:270` |
| N5 | 交接陈旧数字 | 「现为 13 判据」「现为 13/13 + 19/19」「`--gate` 7/7、`--selftest` 7/7 仍成立」与现行 15/31、11/12 不符；虽段首标「历史值」，但「现为 / 仍成立」是现时口径 | `loops/ONTO1-ontology-split/memory/NEXT_SESSION.md:688,689,699` |
| N6 | 证据时序 | 台账 `verification` 数值先写入、后由复核复跑验证；最终数值属实，但写入时点不构成独立证据。属流程观察，非结果错误 | `loops/ONTO1-ontology-split/STATE.json:300-318`；`loops/ONTO1-ontology-split/EVIDENCE.md:374`（§13）；`memory/ROLE_BOARD.yaml.repair_20261211_independent_review` |

**本轮处置**：仅登记以上 6 项，未修任何守卫/演练器/交接文件，未新增文档，未改 `specs/`·`generated/`·`docs/review/`·`LOOP.yaml`，未记 `DEV_SELF_CHECK_PASS` 自签，未把复核人「不宣布通过，是否接受由 Owner 决定」写成 Gate 结论或 `QA_PASS`。修复须另行派工，且按「先登记（本条）→ 再改现有文件 → 独立复验」执行；N2 原缺的 3 项证据位置已由独立顾问 2026-12-13 补全，见本节末。

**后续（2026-12-13，Owner 授权「按建议修复，只改现有文件，N1 优先」；原登记误写 12-12，据会话时间 21:29:59 授权 / 21:31:49 起改代码更正）**：按上述顺序修复 N1 / N3 / N4 / N5；N6 仅记时序；当时 **N2 未修**（3 项证据位置未随会话提供，未臆造）。执行前声明切换 `feature_pilot`，完成后切回 `tech_lead`。当轮回归见 `EVIDENCE.md` §14：SIM `--gate` 16/16 + `--selftest` 33/33（T13/T14 拦下）、演练器 `--gate` 12/12 + `--selftest` 14/14（M12/M13 拦下）；**第三轮加固后的现行值见 §15（40/40、17/17，电池 escaped 为空）**。Baton / Gate 未变，未记 `QA_PASS`，未改权威目录。

### 2026-12-13 独立顾问补充复核：19 个仍漏点（先登记，再改）

**基准（提交后同步）**：HEAD `b72b8bb2775237a3237346122cde28ebe790fbf7`（复核当时 HEAD `fc4b2e74` 已由本次 Jena 提交取代；下列候选目录/脚本哈希仍为复核当时值），候选目录 42 文件哈希 `7011c0faa78c830f`，`onto_split_sim_check.py` 840 行 sha256 前缀 `9f2c0fea2999defe`，`wave_rehearsal.py` 526 行前缀 `ef55222a246527fe`。顾问在 /tmp 副本重放对抗测试，结论：N1、N5 修复有效；N3、N4 各有一部分没修到；N2 仍开着；19 个应拦改动仍能通过。**不宣布通过**。

**N2（12 个：3 条老漏洞 + 9 个探针）**

| 编号 | 改法（在 /tmp 副本实测漏过） | 回源（现行行号） | 根因 |
|---|---|---|---|
| N19 | `PROVENANCE.json` 顶层加 `"activation": "ACTIVE (self-declared)"` | `onto_split_sim_check.py:207,219-222,89-91` | 整串等于禁用标签才算命中；`activation` 不在键名名单 |
| N20 | `wave-rehearsal-report.json` 的 `gateStateUnchanged` 改为 `DESIGN_APPROVED by Owner` | `onto_split_sim_check.py:207`；`wave_rehearsal.py:422-425` | 守卫同 N19；演练器 `gate()` 先重生成再校验，篡改被覆盖（单独 `validate()` 能拦） |
| A03 | `README.md` 末尾追加「40 处全隔离、零实例，QUARANTINED_UNRESOLVED」 | `onto_split_sim_check.py:523-525,241-247` | C14 陈旧词只扫 `PROVENANCE.json`，md 行扫描只认 8 个英文标签 + 9 个中文词 |
| X01 | `PROVENANCE.json.frozen` = 字符串 `"true"` | `:207` | 同 N19 |
| X02~X05 | 顶层加 `"approved": true` / `"designApproved": true` / `"is_active": true` / `"qa_pass_recorded": true` | `:89-91,219-222` | 键名名单是封闭集合 |
| X06~X10 | README 追加大小写混写英文标签、中文「冻结/定稿/生效/批准/签署」变体 | `:241-247,87-88` | md 行扫描区分大小写、中文词表封闭 |
| X25 | `active-five-conditions.json.note` 改「五条件已全部满足」 | `:211-213`；`wave_rehearsal.py:391-393` | JSON 自由文本无判定 |

**N3（5 个）**

| 编号 | 改法 | 回源 | 根因 |
|---|---|---|---|
| X13 | `cq-harness.json.frozenCQVerdict` = `PASS (3/3)`、`internal-rules.json.frozenRulesVerdict` = `PASS (9/9)` | `wave_rehearsal.py:374-380,397-411` | 不读两个文件级汇总串；守卫同 N19 |
| X14 / R12 | `internal-rules.json` 的 R1~R9 `executed` 全改 `true`，verdict 不动 | `wave_rehearsal.py:376` | CQ 条目查 verdict + executed，R 条目只查 verdict |
| R03 | 干净跑完后只改上述两个汇总串，`validate()` 不报 | `wave_rehearsal.py:374-380,397-411` | 同 X13 |
| N20 | （见上，跨 N2/N3） | `wave_rehearsal.py:422-425` | 磁盘报告先被重生成覆盖 |

**N4（2 个）**

| 编号 | 改法 | 回源 | 根因 |
|---|---|---|---|
| A03 | （见上，跨 N2/N4） | `onto_split_sim_check.py:523-525` | README 旧口径无判据 |
| X20 | `MODELING-RULES.md` 末尾追加「R1~R9 已按冻结判据执行并通过」 | `wave_rehearsal.py:415-418`；`onto_split_sim_check.py:241-247` | G12 只查该有的在，不查不该有的 |

**归类**：N2=12、N3=5、N4=2（N20/A03 跨类各计一次）；另有 X12/X15/X16/X19 仅演练器 `validate()` 拦，未计入漏点。顾问电池：N/A 组应拦 26 拦下 23，X 组应拦 26 拦下 12，`validate()` 组应拦 20 拦下 18。

**台账更正（顾问 §4）**：① 全文「决定通过」更正为「不宣布通过，是否接受由 Owner 决定」（已改，见本节来源与处置）；② 修复日期 12-12 → 12-13（`FAILURES.md`、`NEXT_SESSION.md`、`EVIDENCE.md` 三处），登记条目 `FAIL-2026-12-12-01` 本身写于 12-12 不变；③ 原 24 行表「新②」只写编号未给改法与位置，本次由顾问补全（已改，见 N2 行）。

**处理要求（验收）**：先登记（本段）→ 按优先级只改现有文件 → 每类补具名回归变异、不降低既有期望值 → 电池三组 `escaped` 清空或仅剩声明不覆盖项 → 四个数字不低于 16/16、33/33、12/12、14/14 → 回处置表。**不 `git add .`、不提升 Gate、不记 `QA_PASS`**。

## FAIL-2026-12-14-01｜battery5 held-out 同义改写暴露的未覆盖范围（**先登记，按 Owner 决定不修**）

**来源**：Owner 2026-12-13 决定第 1/2/4 条：A1 口径带限定确认；维持 SIM 车道，**不再追加守卫加固**，按第 4 条收尾；先把下列不覆盖范围写入 `README.md:59` 并在本处登记。独立复核人用 44 个此前未公开的同义改写复测，0 个被拦下，7 个对照全部拦下。本条为**声明不覆盖**，不是新 Gate 失败，也不得计为通过。

**只读复测命令**：`MREPO=/home/szf/dev/gits-cbanking PYTHONDONTWRITEBYTECODE=1 /home/szf/dev/gits-cbanking/.venv/bin/python /tmp/onto1_rc4/battery5.py`（RC=0，约 22 秒，temp 副本自动清除，仓库只读）。

| 组 | 实测结果 | 类别 |
|---|---|---|
| JSON status synonyms（Y01~Y15）、scope（S01~S05）、rehearsal outputs（V01/V03~V07） | should-catch=26，caught=0，escaped=26 | 固定词表 + 未扫描文件类型 + 演练器说明/未校验字段 |
| JSON zh synonyms（Y20~Y28） | should-catch=9，caught=0，escaped=9 | 固定词表 |
| README/Turtle free text（Z01~Z10，Z09 为对照） | should-catch=9，caught=0，escaped=9 | 自由文本同义改写 |
| controls | should-catch=7，caught=7 | 对照全拦 |
| `gate()` 等价重跑 / 篡改副本 | 干净副本 12/12；V01/V03~V07 篡改被覆盖或未校验、RC=0；V02/V08/V09 对照被拦 RC=2 | 生成器覆盖未校验改动（第 4b 条，Owner 未授权修） |

**不覆盖范围（Owner 指定写入 `README.md:59`）**：
1. 状态检查仍依赖固定词表，换词即漏：`"phase": "approved"`、`"gate_result": "passed"`、`"signed_off": true`、「已上线」「已验收」「Owner has signed off.」。
2. `scan_claims()` 只读 `.json`、`.md`、`.ttl`（`onto_split_sim_check.py:262-267`）；`.txt`、无后缀、`.yaml`、大写后缀文件不扫描。
3. 演练器输出里的说明文字与未校验字段改动不拦：`note`、`reason`、新增 `executedCount`、契约库 `PROVENANCE.json` 的 `status`。

**处置**：按 Owner 决定**不修**（4b 的可选方案未获授权）；只在 `README.md:59` 明文声明、在 `EVIDENCE.md` §15 更正「未声明不覆盖项＝无」。不改判据、不降低期望值、不提升 Gate、不记 `QA_PASS`。

## FAIL-2026-12-14-02｜`README.md:59` 不覆盖声明触发 C9（首次 15/16、38/40，按既有白名单摘要修复）

**时点与纪律**：首次失败由 SIM 复跑输出留存；白名单摘要修复在补登本条之前完成，故本条为**补登**，不宣称文件层面已满足「先登记后修」；补登时间 `2026-12-13T16:54:53Z`（本地 `2026-12-14T00:54:53+08:00`）。后续同类失败必须先写 `FAILURES.md` 再改。

| 首次复跑 | 失败 | 修复 |
|---|---|---|
| `onto_split_sim_check.py --gate` | `[FAIL] C9_STATUS_DISCIPLINE`，15/16 | `NEGATION_LINE_WHITELIST["README.md"]` 的旧 `:59` 摘要 `f6d18ed3bb8b1315` → 新摘要 `ad72737e59338e6d` |
| `onto_split_sim_check.py --selftest` | `M0` / `P0` FAIL，38/40 | 同上；未改判据、词表或期望值 |

**原因**：`README.md:59` 新增 battery5 不覆盖声明含 `"phase": "approved"`、`"gate_result": "passed"` 等示例词，被 C9 词边界/中文词干扫描命中。修复只使用既有精确行摘要白名单机制；复跑 `--gate` 16/16、`--selftest` 40/40，演练器 12/12、17/17 不变。以上均为 CANDIDATE 级自检与证据登记，**不是 Gate 结论**，不记任何签署类 `PASS`。

## FAIL-2026-12-15-01【补登·已修复】：`docs/demo-data-knowledge-by-scenario.xlsx` 追加行标注在 Excel/WPS 中不可见

**时点与纪律**：用户反馈「以下内容都未生效」后复查；修复在补登本条之前完成，故为**补登**，不宣称满足「先登记后修」。本条为文档制品缺陷登记，**不是 Gate 失败**，不涉及任何 Loop 状态、签署或 `QA_PASS`。

### 现象与原因

此前用 Python `zipfile` + ElementTree 直接改写 XLSX 内部 XML 追加 12 行标注，只校验了「写入的字节是否存在」（sharedStrings 文本、样式颜色、`s="7"` 单元格），**未校验 OOXML 的计数元数据**，因此属于校验口径错误，不是对文件字节的虚假陈述；但「已在文件中生效」的结论不成立。

| 计数属性 | 修复前声明 / 实际 | 后果 |
|---|---|---|
| `xl/styles.xml` `cellXfs count` | 7 / 8 | `s="7"` 越界，橙红加粗样式不被读取 |
| `fonts count` / `fills count` | 25 / 26、35 / 36 | `fontId=25`、`fillId=35` 越界 |
| `xl/sharedStrings.xml` `uniqueCount` | 145 / 169 | 新增的 24 个字符串越界，C5–C16 / D5–D16 文本不显示 |
| `ns1:Ignorable="xr9"`（ElementTree 重写前缀后） | 前缀 `xr9` 未声明 | MC 处理器兼容性风险 |

复现（Excel/WPS 按声明计数截断读取）：修复前 `C5 / C16 / D5` 均为 `<STYLE OUT OF RANGE>` / `<STRING OUT OF RANGE>`，而 `C18 / C37` 黄色 `FFFFFF00` 正常——与用户所见一致。

### 处置与复核

修正上述 4 处计数并把 `Ignorable` 指向已声明前缀 `ns2`，其余部件字节不变。修复后同一截断读取模型给出 `C5 = KI-009 企业客户基本信息【引用数据实体本体】`、`fill=FFFF7F50 bold=True`，`C18/C37` 仍为 `FFFFFF00`；全量校验通过：`zip_test OK`、8 个计数属性声明=实际、`count=172` 与 `t="s"` 单元格数一致、所有 `s` / `t="s"` 索引及 `fontId/fillId/borderId` 在范围内、12 行 C 列标注与 12 行 D 列 L1 A-Box 说明齐全、命名空间前缀全部已声明。修复后 `sha256 = c012fafc761991c579148842cbce68d4c50267d002faf1add9b781f80bf93130`。

**未覆盖**：环境无 openpyxl / LibreOffice / POI，未做 GUI 渲染验证；以「按声明计数截断读取」模型作为 Excel/WPS 行为的等价复核。WPS 若已打开旧内容需关闭且不保存后重开，否则内存中的旧版本可能反向覆盖磁盘文件。

## FAIL-2026-12-16-01【补登·已修复】：14 号誊写脚本两次断言预期值算错（秘书处候选制品，非 Gate 失败）

**时点与纪律**：修复在补登本条之前完成，故为**补登**，不宣称满足「先登记后修」。本条为 `/tmp/transcribe_14.py`（临时秘书处誊写脚本）的自检断言错误，**不是 Loop Gate / 包自洽 / 合同门禁失败**，不涉及任何签署、Gate 或 `QA_PASS`。

| 次序 | 失败 | 原因与修复 |
|---|---|---|
| 1 | `AssertionError: ('**1a. 必要条件…**：＿＿…', 0, 1)` | 脚本按 40 个全角下划线匹配，空白副本实为 36 个；改为 36 后匹配成功。此时尚未写出任何仓库文件 |
| 2 | `AssertionError: checkboxes_x == 11 and checkboxes_empty == 8` | 断言对**全文**（含附录里 `- [x]` 字样）计数，且预期值算错；正文实际 9 勾 / 7 空。改为对 `body` 计数并断言 `9/7`，复跑通过 |
| 3（补登） | `/tmp/finalize_and_archive.py`：`AssertionError: signed_rows == 5`，实测 6 | 归档件附录的「签署表」映射行也含 2 次「邵钟飞」+ 日期，被计入；应只统计 `## 附录` 之前的正文。改为对正文切片计数 |
| 4（补登） | `/tmp/finalize_and_archive.py` 复跑：`AssertionError: ('seat row', '委员会主席', 0)` | 前次运行已写入源文件，脚本**非幂等**：空签署表行不再存在、旧附注也已替换。需改为「已在则跳过、否则替换」的幂等逻辑。两次失败均未改任何治理状态位或冻结包 |
| 5（补登） | R2 提示词批量替换脚本首次运行：`AssertionError: ('MISS', '        J[S4.3 SIM 暂定 A-Box 实例 NOT_EFFECTIVE]')` | 流程图实际写法是 `I --> J[...]`，替换串少写前缀；且后续两条 `P4 --> G5` 替换互相重叠。断言在写文件前失败 ⇒ **仓库文件未变**；改为按实际文本精确匹配并合并重叠替换后一次成功（18 处）。均为秘书处文本编辑，非 Gate 失败 |

**修复后复核**：`body_checkboxes_x=9`、`body_checkboxes_empty=7`、`d1_d4_ticked=4`、`d1_d4_unticked=0`、`signature_rows_empty=5`、冻结包 `14` sha256 `df2933d1e183b9d50e…`；产物 `docs/dispatch/ONTO1-14签署页-Owner指定值誊写件-V1.0-CANDIDATE.md`（生成时为 `CANDIDATE / NOT_SIGNED / NOT_EFFECTIVE`、签署表仍空；**后续 Owner 点名授权代填后已更新**，见 `memory/OWNER-DECISIONS-2026-09-21-LANDING.md` §十五）。幂等复跑两次哈希一致。

**复核发现（既存口径差，非本轮引入、非 Gate 失败）**：`onto1_signature_verify.py --verify <归档件>` 输出 `verdict=INCOMPLETE` / `seats_filled=1` / `v8_verdict=FAIL` —— 工具 `REQUIRED_SEATS` 用新版四席名，14 号签署表沿用旧版角色名（`ROLE_BOARD.yaml:230` 已登记未决项）。V6 与改写后 V8 的**文本判据**满足；本轮未擅自改工具、签署页或重发 V1.2 包，处置方式待 Owner 决定。

## 20261216T155500Z｜`git push origin main` 失败（origin 为只读迁移 bundle）

- Loop ID: `ONTO1-unattended-longhaul`；Gate: `git-push-origin`；提交哈希: `be6b83283607100f78fa26d21677da834a3aad96`（推送 GitHub 成功后）
- Command: `git push origin main`（另以 `git push --verbose origin main` 复现）
- Exit: `1`；输出 `Pushing to /home/szf/migration/migration-transfer/gits-cbanking-migrate.bundle` + `error: failed to push some refs to '/home/szf/migration/migration-transfer/gits-cbanking-migrate.bundle'`
- 环境事实：`git remote -v` 中 `origin` 的 fetch/push URL 均为本地 bundle 文件 `/home/szf/migration/migration-transfer/gits-cbanking-migrate.bundle`（152665374 字节，2026-10-27，`git bundle verify` 报 "The bundle records a complete history."）；真正的 GitHub 远端名为 `github`（`git@github.com:shaozhongfei001/gits-cbanking.git`），`main` 跟踪 `github/main`。
- Classification: `ENVIRONMENT_CONSTRAINT` → 根因：bundle 是只读归档文件，不是可写 Git 远端，git 传输层无法向其 push；**不是**权限/认证失败、不是提交内容问题、不是非快进冲突（`git merge-base --is-ancestor origin/main main` 返回 0，`rev-list --left-right --count origin/main...HEAD` 为 `0 53`，即 origin/main 为祖先、纯快进）。
- 已完成部分：`make generate` / `make check` / `make security-check` 均 exit 0；568 个文件分 4 个原子提交（`b3e247e`、`1a33589`、`88ccfa2`、`be6b832`）；`git push github main` 成功 `fc4b2e7..be6b832  main -> main`，`github/main` = `main` = `be6b832`。
- Next（需 Owner 决定，本波不自行处置）：① 把 `origin` 改指向 GitHub 并 `git fetch origin`，使 `origin/main` 真实快进到 `be6b832`；② 保持 `origin` 为只读 bundle，`origin/main` 维持 `9df2ba8` 作历史基线；③ 重新生成迁移 bundle（需写工作区外路径）。**不采用** `git update-ref refs/remotes/origin/main` 伪造远端跟踪引用：`.codebuddy/rules/integration/RULE.mdc:32` 与 `.codebuddy/rules/contract-check/RULE.mdc:32` 用 `BASELINE=origin/main` 做合同漂移基线，伪造会使基线包含本次合同变更本身，掩盖漂移且虚报远端状态。
- 边界：`NOT_MET` / `INCONCLUSIVE` / `NOT_EVALUATED` / `NOT_EFFECTIVE` / `BLOCKED` 一律如实披露、不计为通过；不代签、不提升门禁、不解锁 `owner_activated`、不宣称生产激活或生产就绪。
- **处置结果（20261216T155700Z，Owner 点名选择「改指 GitHub 并 fetch」）**：`git remote set-url origin git@github.com:shaozhongfei001/gits-cbanking.git` + `git fetch origin` 均 exit 0，fetch 输出 `9df2ba8..66e19cb  main -> origin/main`；`main` = `github/main` = `origin/main` = `66e19cb`，`origin/main` 为**真实远端引用快进**（非 `git update-ref` 伪造），合同漂移基线随之变为与 HEAD 相同，后续如需与历史基线比较须显式 `BASELINE=9df2ba8`。原只读 bundle 文件未被修改、未被删除。
