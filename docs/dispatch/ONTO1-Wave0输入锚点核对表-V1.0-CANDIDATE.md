# ONTO1｜Wave 0 输入锚点核对表 V1.0（CANDIDATE）

| 项 | 值 |
|---|---|
| 文档编号 / 版本 | `ONTO1-W-1-W0-ANCHOR-01` / V1.0-CANDIDATE |
| 日期 | 2026-12-11 |
| 编制角色 | `tech_lead`（Wave -1 只读分析；Baton 未交接） |
| 门禁状态 | `RETURN_TO_HLD`（有效）；Wave 0~3 与 `owner_activated` 全部 `BLOCKED` |
| 索引新鲜度 | `INDEX_ABSENT`（`.ua/` 不存在；本表未依赖索引定位，全部结论逐条回源） |
| 本文性质 | **候选技术准备**。不是送审件、不是批准、不是结论；**不入 `evidence/`、不进 Gate 判定、不作 ADR 依据、不写入 `specs/` 或 `generated/`** |
| 依据 | `docs/dispatch/ONTO-SPLIT-本体四层落地执行计划-V2.0.md:58-62`（Wave 0 输入锚点与失败条件）、`loops/ONTO1-ontology-split/LOOP.yaml:19-60`、`docs/review/ARCH-ONTO-2026-001-rereview-package/MANIFEST.md` |

> **用途**：把 Wave 0 开工前必须逐件核对的锚点，从「文书里的一句话」变成「可复算的当前值」。签署件到达并判 `ACCEPTED` 后，按本表复核；任一失败条件命中 ⇒ **STOP 写 `BLOCKED`**，不得带病开工。

---

## 1. 锚点逐项核对（2026-12-11 实测）

| # | 锚点 | 期望值 | 当前磁盘值 | 状态 |
|---|---|---|---|---|
| A1 | 复审包版本 | `MANIFEST.md` V1.1，01~12 冻结哈希不变 | V1.1；`MANIFEST.md` sha256 `83d9bc2aa2cfe91f…` | READY |
| A2 | 01~14 逐件哈希 | 与 `MANIFEST.md:17-30` 登记逐字一致 | 14/14 一致；`--gate` 报 `[R1] frozen 01~12 一致 12/12`、`[R3] MANIFEST 登记 14 件` | READY |
| A3 | 可签署载体 | `13` + `14` 齐备且保持空白 | `13` sha256 `964a546c86e5cf80…`；`14` sha256 `df2933d1e183b9d5…`；`--gate` 报 `[R2] signable carriers` 两件 | READY |
| A4 | 基线本体 | `gits-core.owl.ttl` sha256 `705578d6324abd0c…` | 实测 `705578d6324abd0c…`；255 三元组 / 32 `owl:Class` / 0 `skos:Concept` / 0 `NamedIndividual` | READY |
| A5 | 32→45 分口径映射 | `04-基线32项映射表.md`：保留 19 / 迁移重构 10 / 转制品 3 / 退役 0；目标 39 OWL + 1 SKOS + 5 Schema | 文件在，sha256 `c4f00811701216ac…` | READY（**待委员会认可**，操作卡决议 5） |
| A6 | 逐术语权威矩阵 | `03-逐术语权威矩阵-22字段.csv`：45 项 × 22 字段，含 42 属性行 | 文件在，sha256 `6ace07b87e693a7e…` | READY |
| A7 | 四层归属矩阵 | `evidence/attribution-45-v2.csv` | 文件在，sha256 `05ec849e57a163a5…`；88 行（87 数据行） | READY |
| A8 | 消费者全量扫描 | `consumer-scan-obligations.csv` + `consumer-scan-summary.csv` 处置表零遗留 | sha256 `522a6ea5b10559e3…`（1053 行 / 1052 数据）、`ef7adf1c3ef060db…`（1406 行）；`--precheck` 报 `PENDING_TRIAGE=0` | READY |
| A9 | 基线提交 | `STATE.json.baseline_commit` 完整 SHA | `71169042227ce86f870cea81b50f77bf985ffe7f` | READY |
| A10 | 命名空间 ADR **签署件** | D3 双 Owner 联签、含真实根域 | **缺失**：仅 `ADR-ONTO1-namespace-neutral-iri-DRAFT.md`（sha256 `1a08d97a8c60947c…`），未预填根域、未联签 | **NOT_READY**（Wave 2 硬前置，不阻塞 Wave 0） |
| A11 | 委员会**已签署** `14` | 通过 V1~V9 九项有效性判定 | **缺失**：`RETURN_TO_HLD`，签署栏全空白 | **BLOCKING**（唯一能解 Wave 0 的卡点） |
| A12 | Loop 骨架 / 基线 v2 锁入 EVIDENCE | Wave 0 检查表 + 基线 v2 登记 | Loop 骨架已存在；**Wave 0 检查表与基线 v2 登记尚未建立**（本表即为其候选输入） | **PENDING**（Wave 0 内部动作） |

**失败条件**（执行计划 V2.0 `:62`，m-03「低风险非零风险」）：IRI 差异（A4/A10）、计数不符（A5/A6/A7/A8）、扫描缺漏（A8）。任一命中 ⇒ STOP 写 `BLOCKED`，不得因其他锚点全绿而放行。

---

## 2. 本轮送审包复验（只读，产物仅在 `/tmp`）

| 命令 | RC | 结果 |
|---|---|---|
| `python3 scripts/onto1_review_package_check.py --gate` | 0 | `onto1-review-package: PASS`（R1 12/12、R2 两件、R3 14 件） |
| `python3 scripts/onto1_review_package_check.py --selftest` | 0 | `PASS`：M1 静默改 01 ⇒ FAIL、M2 删 14 ⇒ FAIL、M0 对照 ⇒ PASS |
| `python3 scripts/onto1_zip_manifest_verify.py --dryrun` | **1** | **失败**：`FileNotFoundError: [Errno 2] No such file or directory: 'zip'`（本机无 `zip` 命令） |
| 替代路径（见 §4）`--zip /tmp/onto1-submit/rereview-package.zip` | 0 | `[V] zip members=15 missing=0 extra=0 mismatch=0` → `PASS` |

复验后 `git status --short` 在 `evidence/` 与 `docs/review/` 下**无新增脏项**；冻结包 01~14 与 `MANIFEST.md` 零改动。

---

## 3. 缺口登记（备齐过程中发现，均不自行改写历史文书）

| # | 缺口 | 事实 | 待裁定 |
|---|---|---|---|
| G1 | **本机缺 `zip` 命令** | 操作卡 `docs/dispatch/ONTO1-送审Owner操作卡-V1.0.md:49-58` 与 `--dryrun` 都依赖 `zip`；实测直接失败 | 采用 §4 的 Python 标准库等价命令，或由 Owner 批准升版操作卡 V1.1 后替换第 3 步 |
| G2 | **期望项数口径不一致** | 操作卡 `:70` 与送审清单 `:23` 写「预演 16 项（1 目录 + 15 件）」；实测校验脚本报 `zip members=15 repo expected=15`（只计文件成员） | 以脚本输出 `members=15 / missing=0 / extra=0 / mismatch=0` 为判据；文书里的 16 属含目录条目的 `unzip -l` 口径，需在升版时注明，避免 Owner 误判 |
| G3 | **《送审操作清单》V1.0 角色名过时** | `memory/handoffs/ONTO1-W-1-送审操作清单-V1.0.md:42-46` 仍为「架构委员（语义/本体）/（集成/合同）/（数据/标准）」；Owner 最终决议第 5 条为「主席 / 本体语义架构 / 数据治理 / 集成架构」（操作卡 `:13-19` 已是新名） | 即 `OWNER_REQUESTS.md §C-3-c`；以操作卡新名为准，或重发 V1.2 包统一 |
| G4 | **C-3 隐藏前置未进送审清单正文** | 操作卡 `:27-31` 已补登；`送审操作清单 V1.0` 正文只有「姓名栏留白」，未写明「填名会改哈希、破坏包自洽」与「评审独立性 V8」 | 即 `OWNER_REQUESTS.md §C-3-a/b`；建议升版清单时并入，或在发出说明中显式引用操作卡 `:27-31` |
| G5 | **`14` 在冻结包内** | sha256 `df2933d1e…` 与 `MANIFEST.md:30` 一致；填名即改哈希 | C-3-b：姓名手写填入（包不动）或 TL 重发 V1.2 包（新哈希 + 重跑 integrity/zip 自证） |

> 上述缺口全部属于**程序/环境层面**，不改变设计内容；**均不得由 TL 自行决定或代签**。本表只登记，不修改冻结包、不修改 `13`/`14`、不修改既有 V1.0 文书。

---

## 4. 可复制的替代打包与自证命令（已实测 PASS）

```bash
cd /home/szf/dev/gits-cbanking

python3 - <<'PY'
import zipfile, pathlib
src = pathlib.Path('docs/review/ARCH-ONTO-2026-001-rereview-package')
out = pathlib.Path('/tmp/onto1-submit/rereview-package.zip')
out.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.write(src, src.name + '/')
    for p in sorted(src.iterdir()):
        if p.is_file() and p.suffix != '.DS_Store':
            z.write(p, f'{src.name}/{p.name}')
print('created', out)
PY

python3 scripts/onto1_zip_manifest_verify.py --zip /tmp/onto1-submit/rereview-package.zip
python3 scripts/onto1_review_package_check.py --gate
sha256sum /tmp/onto1-submit/rereview-package.zip
```

判据：`--zip` 末行 `onto1-zip-manifest-verify: PASS` 且 `missing=0 extra=0 mismatch=0`；`--gate` 末行 `onto1-review-package: PASS`。zip 自身哈希含 mtime、仅供回执登记，不作一致性判据（操作卡 `:69-71`）。

---

## 5. Wave 0 开工硬前置（全在人类手上，TL 不得代做）

1. `OWNER_REQUESTS.md §C-1-a~e`：指定具名评审人与渠道 → 批准并发出送审函 `13` → 交付包 → 设定期限催办 → 收回已签署 `14` 并交回项目侧。
2. `OWNER_REQUESTS.md §C-3-a~c`：裁定评审独立性（补 ≥3 位真正独立具名评审或维持 `OWNER_REVIEW`）、填名方式、角色名统一。
3. 结论到达后按 `memory/handoffs/ONTO1-W-1-结论回收与门禁更新预案-V1.0.md:31-44` 做 V1~V9 判定；`INVALID_RETURN` ⇒ 门禁零动作。
4. V8 不通过时**只能记 `OWNER_REVIEW`**，不得记 `ARCHITECTURE_COMMITTEE_APPROVED`（`memory/ROLE_BOARD.yaml:223-224`）。
5. 并行但**不阻塞 Wave 0** 的人类动作：D1 标准文本、D2 产品 Owner 逐条分类、D3 双 Owner 联签（Wave 2 硬前置）、D4 数据+业务 Owner 会签（Wave 3 前）、两名临时 Owner 的正式任命（Wave 1 前）、O-D4-2 出口裁定。

---

## 6. 禁止声明

- 本表**不启动** Wave 0；未收到有效签署件前保持 `RETURN_TO_HLD`，Wave 0 及以后零动作。
- 不得据本表标 `DESIGN_APPROVED` / `FROZEN` / `ACTIVE`，不得拆本体、切消费入口、正式重钉，不得手改 `generated/`，不得签发任何国标符合性表述。
- 不得由 AI 代填 `13`/`14` 任何签署栏、不得代勾六项技术结论、不得充当独立 QA。
- A1~A9 全绿**只证明锚点就绪**，不证明设计技术正确；技术正确性只能由委员会书面复审裁定（`送审操作清单 V1.0:32` 的诚实声明）。
