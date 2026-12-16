<script setup lang="ts">
/**
 * 非正式建议书草稿 · 银行报告式展现（P24 新建向导 / P25 记录页共用）。
 *
 * 设计基线：`proposal-draft-preview.html`（银行生产在用报告风格）+ `theme.css` V9.0 项目配色。
 * 呈现原则：
 * - 白纸文档 / 章节导航 / 章横幅 / 图表化与表格化数据 / 章末待确认 / 附录；
 * - 内容 **100% 取自 KERT 回包**（content.proposalDraft / citations / unknowns / limitations /
 *   gateRecommendations / ruleViolations），本组件只做结构排版与同一数据的格式化呈现，
 *   不新增、不改写任何业务文字；无法识别的行一律按正文保留；
 * - 引用 / 待确认按 chapterRef / relatedChapter（CH01…CH08）归章；无法归章的项目仍在附录全量呈现；
 * - 原始 Markdown 收入「原始文本」折叠面板（默认收起），供复制与逐字核对。
 */
import { computed } from 'vue'
import type { Citation, ServiceProposal, Unknown } from '../../api/v14'
import {
  draftParagraphs,
  normalizeChapterCode,
  parseDraftInline,
  splitParagraphTables,
  splitProposalDraft,
  type DraftBlock,
  type InlineToken,
  type PresentationBlock,
} from '../../composables/proposalDraft'
import { formatKertTimestamp } from '../../stores/proposalDraft'

const props = withDefaults(
  defineProps<{
    proposal: ServiceProposal
    /** 卡片区标题；无文档标题时兜底 */
    heading?: string
  }>(),
  { heading: '非正式建议书草稿' },
)

const FACT_ORDER = ['F', 'C', 'H', 'P', 'B', 'A']
const FACT_TEXT: Record<string, string> = {
  F: '事实', C: '推断', H: '假设', P: '计划', B: '背景', A: '已批准',
}
const FACT_COLOR: Record<string, string> = {
  F: 'var(--c3)', C: 'var(--c1)', H: 'var(--c4)',
  P: 'var(--c2)', B: 'var(--c5)', A: 'var(--c6)',
}

const draft = computed(() => props.proposal?.content?.proposalDraft?.trim() ?? '')
const citations = computed<Citation[]>(() => props.proposal?.citations ?? [])
const unknowns = computed<Unknown[]>(() => props.proposal?.unknowns ?? [])
const limitations = computed<string[]>(() => props.proposal?.limitations ?? [])
const ruleViolations = computed(() => props.proposal?.ruleViolations ?? [])
const gates = computed(() => props.proposal?.gateRecommendations ?? null)
const outline = computed(() => splitProposalDraft(draft.value))

/** 文档标题分层（组织名 + 文书类型），不改变原文字符。 */
const docTitleParts = computed(() => {
  const title = outline.value.docTitle || props.heading
  const match = title.match(/^(.+?)(综合金融服务建议书)$/)
  return match ? { org: match[1], doc: match[2] } : { org: '', doc: title }
})

/** 章代码 → 引用（按 CH01…CH08 归章；未归章的引用仍在附录全量呈现） */
const citationsByChapter = computed(() => {
  const map = new Map<string, Citation[]>()
  for (const item of citations.value) {
    const code = normalizeChapterCode(item.chapterRef)
    if (!code) continue
    const list = map.get(code) ?? []
    list.push(item)
    map.set(code, list)
  }
  return map
})

const unknownsByChapter = computed(() => {
  const map = new Map<string, Unknown[]>()
  for (const item of unknowns.value) {
    const code = normalizeChapterCode(item.relatedChapter)
    if (!code) continue
    const list = map.get(code) ?? []
    list.push(item)
    map.set(code, list)
  }
  return map
})

/** 无法归章（chapterRef 缺失/非 CH 形态）的引用与待确认，需显式提示，不得静默丢弃 */
const unassignedCitations = computed(() =>
  citations.value.filter(item => normalizeChapterCode(item.chapterRef) === null),
)
const unassignedUnknowns = computed(() =>
  unknowns.value.filter(item => normalizeChapterCode(item.relatedChapter) === null),
)

function chapterCitations(code: string): Citation[] {
  return citationsByChapter.value.get(code) ?? []
}

function chapterUnknowns(code: string): Unknown[] {
  return unknownsByChapter.value.get(code) ?? []
}

/** 事实标签构成（按 citations.factLabel），用于证据构成堆叠条。 */
const factMix = computed(() => {
  const counts = new Map<string, number>()
  for (const item of citations.value) {
    const key = (item.factLabel || '—').trim()
    counts.set(key, (counts.get(key) ?? 0) + 1)
  }
  const total = citations.value.length || 1
  return [...counts.entries()]
    .sort((a, b) => {
      const ia = FACT_ORDER.indexOf(a[0])
      const ib = FACT_ORDER.indexOf(b[0])
      return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib)
    })
    .map(([label, count]) => ({
      label,
      text: FACT_TEXT[label] ?? label,
      count,
      color: FACT_COLOR[label] ?? 'var(--c5)',
      pct: (count / total) * 100,
    }))
})

/** 指定章的事实标签构成。 */
function chapterMix(code: string) {
  const counts = new Map<string, number>()
  for (const item of chapterCitations(code)) {
    const key = (item.factLabel || '—').trim()
    counts.set(key, (counts.get(key) ?? 0) + 1)
  }
  const total = chapterCitations(code).length || 1
  return [...counts.entries()]
    .sort((a, b) => FACT_ORDER.indexOf(a[0]) - FACT_ORDER.indexOf(b[0]))
    .map(([label, count]) => ({
      label,
      text: FACT_TEXT[label] ?? label,
      count,
      color: FACT_COLOR[label] ?? 'var(--c5)',
      pct: (count / total) * 100,
    }))
}

/** 各章引用 / 待确认双条图（同一回包字段计数）。 */
const chapterBars = computed(() => outline.value.chapters.map(ch => ({
  code: ch.code,
  name: ch.title,
  cites: chapterCitations(ch.code).length,
  unknowns: chapterUnknowns(ch.code).length,
})))
const maxCites = computed(() => Math.max(...chapterBars.value.map(x => x.cites), 1))
const maxUnknowns = computed(() => Math.max(...chapterBars.value.map(x => x.unknowns), 1))

/** 授信额度结构：数值逐字取自正文，未匹配到则不渲染该图（不推断）。 */
const credit = computed(() => {
  const totalUsed = draft.value.match(/授信总额\s*([\d.]+\s*亿元)[，,、]?\s*已使用\s*([\d.]+\s*亿元)/)
  const rate = draft.value.match(/授信使用率约?\s*([\d.]+)%/)
  const remain = draft.value.match(/剩余可用额度约?\s*([\d.]+\s*亿元)/)
  if (!totalUsed || !rate) return null
  const value = Number(rate[1])
  if (!Number.isFinite(value)) return null
  return { total: totalUsed[1], used: totalUsed[2], remain: remain?.[1] ?? '', rate: rate[1], pct: value }
})

const gateCells = computed(() => gates.value?.checklist ?? [])

function gateClass(state: string): string {
  const value = (state || '').toLowerCase()
  if (value === 'passed') return 'passed'
  if (value === 'blocked') return 'blocked'
  return 'pending'
}

function blockParagraphs(block: DraftBlock): string[] {
  return draftParagraphs(block.paragraphs)
}

function chapterParagraphs(chapter: { paragraphs: string[] }): string[] {
  return draftParagraphs(chapter.paragraphs)
}

/** 段落 → 正文段 / 格式化表格（展示层切分，不改写文字）。 */
function presentation(paragraphs: string[]): PresentationBlock[] {
  return splitParagraphTables(draftParagraphs(paragraphs))
}

/** 行内标记 → 逐片段渲染（不使用 v-html）。 */
function inline(text: string): InlineToken[] {
  return parseDraftInline(text)
}

function isNumericCell(text: string): boolean {
  return /^[+~约≥]?\d/.test(text.trim())
}

/** 详情页内跳转：滚动到指定章卡片（标题区留出吸顶高度）。 */
function scrollToChapter(anchor: string) {
  if (typeof document === 'undefined') return
  const target = document.getElementById(anchor)
  if (target) {
    target.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }
}

function chapterLabel(chapter: { marker: string; index: number; title: string }): string {
  return `${chapter.marker || String(chapter.index + 1).padStart(2, '0')} ${chapter.title}`
}
</script>

<template>
  <div class="draft-view" data-testid="proposal-draft-view">
    <p v-if="!draft" class="draft-empty" data-testid="proposal-draft-empty">KERT 未返回建议书草稿</p>

    <template v-else>
      <!-- 顶部章节导航（文档索引） -->
      <nav v-if="outline.chapters.length > 1" class="doc-nav" data-testid="proposal-toc">
        <span class="doc-brand"><span>GITS</span> · 建议书预览</span>
        <div class="doc-nav-links">
          <a
            v-for="chapter in outline.chapters"
            :key="`toc-${chapter.anchor}`"
            :href="`#${chapter.anchor}`"
            class="toc-item"
            data-testid="proposal-toc-item"
            @click.prevent="scrollToChapter(chapter.anchor)"
          >
            <span class="nav-code">{{ chapter.code }}</span>{{ chapter.title }}
          </a>
        </div>
        <span class="doc-nav-status">非正式草稿 · 预览版</span>
      </nav>

      <main class="sheet">
        <!-- 封面 -->
        <header class="cover">
          <div class="doc-line">
            <span>建议书 PROPOSAL</span>
            <span class="mono">{{ proposal.skillId || 'SP-20' }} / {{ proposal.schemaVersion }}</span>
          </div>
          <h3 class="draft-title">
            <span v-if="docTitleParts.org" class="cover-org">{{ docTitleParts.org }}</span>
            <span class="cover-doc">{{ docTitleParts.doc }}</span>
          </h3>
          <div class="cover-rule"></div>
        </header>

        <!-- 图 1 授信额度结构（数值取自正文，条件渲染） -->
        <section v-if="credit" class="figure">
          <h4 class="figure-title">图 1 · 授信额度结构</h4>
          <p class="figure-sub">已用额度与剩余额度按已批总额归一化；数值逐字取自正文经营现状段落。</p>
          <div class="stack-wrap">
            <div class="stack">
              <div class="stack-seg used" :style="{ width: credit.pct + '%' }">
                已用 {{ credit.used }} · {{ credit.rate }}%
              </div>
              <div class="stack-seg remain" :style="{ width: (100 - credit.pct) + '%' }">
                剩余 {{ credit.remain || '额度' }}
              </div>
            </div>
            <div class="axis"><span>0</span><span>已批总额 {{ credit.total }}</span><span>100%</span></div>
          </div>
        </section>

        <!-- 图 2 各章引用 / 待确认分布 -->
        <section class="figure">
          <h4 class="figure-title">图 2 · 各章引用与待确认分布</h4>
          <p class="figure-sub">按 citations.chapterRef 与 unknowns.relatedChapter 统计，共 {{ citations.length }} 条引用、{{ unknowns.length }} 项待确认。</p>
          <div class="bar-chart">
            <div v-for="row in chapterBars" :key="row.code" class="bar-row">
              <span class="bar-label"><span class="nav-code">{{ row.code }}</span>{{ row.name }}</span>
              <div class="dual-bars">
                <div class="bar-track"><div class="bar-fill cite" :style="{ width: (row.cites / maxCites * 100) + '%' }"></div></div>
                <div class="bar-track"><div class="bar-fill unknown" :style="{ width: (row.unknowns / maxUnknowns * 100) + '%' }"></div></div>
              </div>
              <span class="bar-value">{{ row.cites }} / {{ row.unknowns }}</span>
            </div>
          </div>
          <div class="legend">
            <span><i class="dot-cite"></i>引用</span><span><i class="dot-unknown"></i>待确认</span>
          </div>
        </section>

        <!-- 图 3 引用事实标签构成 -->
        <section v-if="factMix.length" class="figure">
          <h4 class="figure-title">图 3 · 引用事实标签构成</h4>
          <p class="figure-sub">按 citations.factLabel 统计，未标标签计入「—」。</p>
          <div class="stack100">
            <span
              v-for="part in factMix"
              :key="part.label"
              class="part"
              :style="{ width: part.pct + '%', background: part.color }"
              :title="`${part.label} ${part.count}`"
            >{{ part.pct >= 7 ? part.count : '' }}</span>
          </div>
          <div class="legend">
            <span v-for="part in factMix" :key="`lg-${part.label}`">
              <i :style="{ background: part.color }"></i>{{ part.label }} {{ part.text }} {{ part.count }}
            </span>
          </div>
        </section>

        <!-- 章节 -->
        <div class="draft-chapters">
          <article
            v-for="chapter in outline.chapters"
            :id="chapter.anchor"
            :key="chapter.anchor"
            class="draft-chapter"
            data-testid="proposal-chapter"
            :data-chapter-code="chapter.code"
          >
            <header class="chapter-banner">
              <span class="chapter-no">{{ chapter.code }}</span>
              <h4 class="chapter-title" data-testid="proposal-chapter-title">
                {{ chapterLabel(chapter) }}
              </h4>
              <span class="chapter-side">
                {{ chapterCitations(chapter.code).length }} 条引用 · {{ chapterUnknowns(chapter.code).length }} 项待确认
              </span>
            </header>

            <div v-if="chapterMix(chapter.code).length" class="chapter-overview">
              <span class="overview-label">本章证据构成</span>
              <div class="stack100">
                <span
                  v-for="part in chapterMix(chapter.code)"
                  :key="`mix-${part.label}`"
                  class="part"
                  :style="{ width: part.pct + '%', background: part.color }"
                  :title="`${part.label} ${part.count}`"
                >{{ part.pct >= 12 ? part.count : '' }}</span>
              </div>
              <div class="legend">
                <span v-for="part in chapterMix(chapter.code)" :key="`clg-${part.label}`">
                  <i :style="{ background: part.color }"></i>{{ part.label }} {{ part.text }} {{ part.count }}
                </span>
              </div>
            </div>

            <div class="chapter-body">
              <p v-for="(para, i) in chapterParagraphs(chapter)" :key="`lead-${i}`" class="chapter-text">
                <template v-for="(token, ti) in inline(para)" :key="`lead-${i}-${ti}`">
                  <strong v-if="token.type === 'strong'">{{ token.text }}</strong>
                  <code v-else-if="token.type === 'code'" class="inline-code">{{ token.text }}</code>
                  <span v-else-if="token.type === 'src'" class="src">{{ token.text }}</span>
                  <span v-else-if="token.type === 'lab'" class="lab">{{ token.text }}</span>
                  <template v-else>{{ token.text }}</template>
                </template>
              </p>

              <div
                v-for="section in chapter.sections"
                :key="section.key"
                class="chapter-section"
                data-testid="proposal-section"
              >
                <h5 v-if="section.heading" class="section-title">{{ section.heading }}</h5>
                <template v-for="(block, bi) in presentation(section.paragraphs)" :key="`sec-${section.key}-${bi}`">
                  <p v-if="block.kind === 'text'" class="chapter-text">
                    <template v-for="(token, ti) in inline(block.text)" :key="`s-${section.key}-${bi}-${ti}`">
                      <strong v-if="token.type === 'strong'">{{ token.text }}</strong>
                      <code v-else-if="token.type === 'code'" class="inline-code">{{ token.text }}</code>
                      <span v-else-if="token.type === 'src'" class="src">{{ token.text }}</span>
                      <span v-else-if="token.type === 'lab'" class="lab">{{ token.text }}</span>
                      <template v-else>{{ token.text }}</template>
                    </template>
                  </p>
                  <div v-else class="table-wrap">
                    <table class="data-table">
                      <thead><tr><th v-for="(cell, ci) in block.table.head" :key="`th-${ci}`" scope="col">{{ cell }}</th></tr></thead>
                      <tbody>
                        <tr v-for="(row, ri) in block.table.rows" :key="`tr-${ri}`">
                          <td v-for="(cell, ci) in row" :key="`td-${ri}-${ci}`" :class="{ num: isNumericCell(cell) }">{{ cell }}</td>
                        </tr>
                      </tbody>
                    </table>
                  </div>
                </template>

                <div
                  v-for="child in section.children"
                  :key="child.key"
                  class="section-child"
                  data-testid="proposal-subsection"
                >
                  <h6 v-if="child.heading" class="subsection-title">{{ child.heading }}</h6>
                  <template v-for="(block, bi) in presentation(child.paragraphs)" :key="`sub-${child.key}-${bi}`">
                    <p v-if="block.kind === 'text'" class="chapter-text">
                      <template v-for="(token, ti) in inline(block.text)" :key="`u-${child.key}-${bi}-${ti}`">
                        <strong v-if="token.type === 'strong'">{{ token.text }}</strong>
                        <code v-else-if="token.type === 'code'" class="inline-code">{{ token.text }}</code>
                        <span v-else-if="token.type === 'src'" class="src">{{ token.text }}</span>
                        <span v-else-if="token.type === 'lab'" class="lab">{{ token.text }}</span>
                        <template v-else>{{ token.text }}</template>
                      </template>
                    </p>
                    <div v-else class="table-wrap">
                      <table class="data-table">
                        <thead><tr><th v-for="(cell, ci) in block.table.head" :key="`cth-${ci}`" scope="col">{{ cell }}</th></tr></thead>
                        <tbody>
                          <tr v-for="(row, ri) in block.table.rows" :key="`ctr-${ri}`">
                            <td v-for="(cell, ci) in row" :key="`ctd-${ri}-${ci}`" :class="{ num: isNumericCell(cell) }">{{ cell }}</td>
                          </tr>
                        </tbody>
                      </table>
                    </div>
                  </template>
                </div>
              </div>
            </div>

            <!-- 本章待确认项 -->
            <details v-if="chapterUnknowns(chapter.code).length > 0" class="chapter-unknowns">
              <summary>本章待确认项 · {{ chapterUnknowns(chapter.code).length }}</summary>
              <ol class="unknown-list">
                <li v-for="item in chapterUnknowns(chapter.code)" :key="item.id">
                  <span class="unknown-id">{{ item.id }}</span>{{ item.description }}
                  <span v-if="item.suggestedAction" class="unknown-action">建议：{{ item.suggestedAction }}</span>
                </li>
              </ol>
            </details>
            <div class="chapter-foot">
              <span>{{ docTitleParts.doc }} | 预览版</span>
              <span class="mono">{{ chapter.code }}</span>
            </div>
          </article>
        </div>

        <!-- 附录 -->
        <section class="annex">
          <h4 class="annex-title">附录 · 证据、闸门与放行状态</h4>
          <p class="annex-sub">以下内容逐字取自 KERT SP-20 回包字段；章节编号沿用回包 chapterRef / relatedChapter。</p>

          <div v-if="gateCells.length" class="gate-track">
            <div v-for="gate in gateCells" :key="gate.gate" class="gate" :class="gateClass(gate.state)">
              <span class="gate-id">{{ gate.gate }}</span>
              <span class="gate-name">{{ gate.name }}</span>
              <span class="gate-state">{{ gate.state }}</span>
            </div>
          </div>

          <details class="annex-panel">
            <summary>引用来源 · {{ citations.length }} 条</summary>
            <div class="panel-list">
              <div v-for="item in citations" :key="item.id" class="citation-item">
                <span class="citation-ref">{{ item.chapterRef || '未标章' }}</span>
                <span class="citation-claim">{{ item.claim }}</span>
                <span class="citation-source">来源：{{ item.source }}（{{ item.date }}）</span>
                <span v-if="item.factLabel" class="citation-label">{{ item.factLabel }}</span>
              </div>
              <p v-if="!citations.length" class="panel-empty">无引用</p>
            </div>
          </details>

          <details class="annex-panel">
            <summary>待确认项 · {{ unknowns.length }} 项</summary>
            <div class="panel-list">
              <div v-for="item in unknowns" :key="item.id" class="unknown-panel-item">
                <span class="citation-ref">{{ item.relatedChapter || '未标章' }}</span>
                <span class="unknown-text">{{ item.description }}</span>
                <span v-if="item.suggestedAction" class="unknown-action">建议：{{ item.suggestedAction }}</span>
              </div>
              <p v-if="!unknowns.length" class="panel-empty">无待确认项</p>
              <p v-if="unassignedUnknowns.length" class="panel-empty">
                其中 {{ unassignedUnknowns.length }} 项未标注所属章，仅在本面板列出。
              </p>
            </div>
          </details>

          <details class="annex-panel">
            <summary>边界限制 · {{ limitations.length }} 项</summary>
            <div class="panel-list">
              <div v-for="(text, i) in limitations" :key="`lim-${i}`" class="limitation-item">{{ text }}</div>
              <p v-if="!limitations.length" class="panel-empty">无边界限制</p>
            </div>
          </details>

          <details v-if="gates" class="annex-panel">
            <summary>闸门推荐 · {{ gates.currentGate }}</summary>
            <div class="panel-list">
              <p class="gate-line">当前闸门：{{ gates.currentGate }} · 就绪度：{{ gates.overallReadiness }}</p>
              <p class="gate-line">已通过：{{ gates.passedGates.join('、') || '无' }}</p>
              <p v-for="prereq in gates.nextGatePrerequisites" :key="prereq" class="gate-line">前置：{{ prereq }}</p>
            </div>
          </details>

          <details v-if="ruleViolations.length" class="annex-panel">
            <summary>规则违规 · {{ ruleViolations.length }} 项</summary>
            <div class="panel-list">
              <div v-for="item in ruleViolations" :key="item.code" class="violation-item">
                <span class="badge" :class="item.severity === 'ERROR' ? 'danger' : 'warn'">{{ item.severity }}</span>
                <span>{{ item.message }}</span>
                <span v-if="item.ruleRef" class="citation-source">（{{ item.ruleRef }}）</span>
              </div>
            </div>
          </details>

          <p v-if="unassignedCitations.length" class="annex-sub">
            {{ unassignedCitations.length }} 条引用未标注所属章，已全量列于「引用来源」。
          </p>

          <!-- 原始 Markdown：默认收起，内容常驻 DOM 以便逐字核对与复制 -->
          <details class="raw-panel" data-testid="proposal-draft-raw-panel">
            <summary class="raw-summary">原始 Markdown（逐字核对 / 复制用）</summary>
            <pre class="raw-draft" data-testid="proposal-draft-raw">{{ draft }}</pre>
          </details>
        </section>

        <footer class="page-foot">
          <span>{{ docTitleParts.doc }} · 预览版</span>
          <span>KERT SP-20 · {{ proposal.runId }}</span>
          <span class="mono">{{ formatKertTimestamp(proposal.timestamp) }}</span>
        </footer>
      </main>
    </template>
  </div>
</template>

<style scoped>
/* 全部颜色来自 theme.css 语义 token 与 --c1..--c6 图表色板 */
.draft-view { display: flex; flex-direction: column; gap: 12px; }
.draft-empty { margin: 0; font-size: 13px; color: var(--text-secondary); }
.mono, .nav-code, .bar-value, .gate-id { font-family: var(--font-mono); font-variant-numeric: tabular-nums; }

/* ── 顶部文档索引 ── */
.doc-nav {
  position: sticky; top: 0; z-index: 8;
  display: flex; align-items: center; gap: 16px;
  padding: 8px 16px;
  background: var(--bg-surface);
  border-bottom: 1px solid var(--border-light);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-sm);
}
.doc-brand { flex-shrink: 0; font-size: 12.5px; font-weight: 700; white-space: nowrap; }
.doc-brand span { color: var(--brand-primary); }
.doc-nav-links { display: flex; gap: 2px; min-width: 0; flex: 1 1 auto; overflow-x: auto; scrollbar-width: thin; }
.toc-item {
  padding: 4px 9px; font-size: 11.5px; white-space: nowrap; text-decoration: none;
  color: var(--text-secondary); border-bottom: 2px solid transparent; border-radius: var(--radius-xs);
}
.toc-item:hover, .toc-item:focus-visible { color: var(--brand-primary); background: var(--bg-active); border-bottom-color: var(--brand-primary); }
.nav-code { font-size: 10px; color: var(--text-tertiary); margin-right: 5px; }
.doc-nav-status {
  flex-shrink: 0; font-size: 10.5px; font-weight: 700; white-space: nowrap;
  color: var(--warn-700); background: var(--color-warning-bg);
  border: 1px solid var(--color-warning-border); padding: 3px 8px; border-radius: var(--radius-xs);
}

/* ── 白纸文档 ── */
.sheet {
  background: var(--bg-surface);
  border: 1px solid var(--border-light);
  border-top: 3px solid var(--brand-primary);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  overflow: hidden;
}

/* ── 封面 ── */
.cover { padding: 32px 40px 26px; border-bottom: 1px solid var(--border-light); }
.doc-line { display: flex; justify-content: space-between; gap: 12px; font-size: 11px; color: var(--text-secondary); letter-spacing: .04em; }
.draft-title { margin: 24px 0 0; font-size: clamp(24px, 3vw, 34px); font-weight: 700; line-height: 1.35; color: var(--text-primary); }
.cover-org { display: block; font-size: .6em; font-weight: 700; color: var(--text-secondary); margin-bottom: 6px; letter-spacing: .02em; }
.cover-doc { display: block; }
.cover-rule { width: 68px; height: 3px; background: var(--brand-primary); margin: 18px 0 14px; }
.badge {
  font-size: 11px; font-weight: 500; padding: 3px 9px; border-radius: var(--radius-xs);
  border: 1px solid var(--border-light); background: var(--bg-surface-soft); color: var(--text-secondary);
}
.badge.warn { color: var(--warn-700); background: var(--color-warning-bg); border-color: var(--color-warning-border); }
.badge.danger { color: var(--danger-700); background: var(--color-danger-bg); border-color: var(--color-danger-border); }

/* ── 图表区 ── */
.figure { padding: 22px 40px 4px; }
.figure-title { margin: 0 0 4px; font-size: 14px; font-weight: 700; color: var(--text-primary); }
.figure-sub { margin: 0 0 16px; font-size: 11.5px; color: var(--text-secondary); line-height: 1.7; }
.stack-wrap { margin: 22px 0 6px; }
.stack { display: flex; height: 34px; background: var(--bg-surface-soft); border: 1px solid var(--border-light); overflow: hidden; }
.stack-seg { display: flex; align-items: center; padding: 0 10px; color: var(--text-inverse); font-family: var(--font-mono); font-size: 12px; font-weight: 700; white-space: nowrap; }
.stack-seg.used { background: var(--brand-primary); }
.stack-seg.remain { background: var(--brand-100); color: var(--brand-primary-dark); }
.axis { display: flex; justify-content: space-between; font-family: var(--font-mono); font-size: 10px; color: var(--text-secondary); margin-top: 6px; }
.bar-chart { display: flex; flex-direction: column; gap: 9px; }
.bar-row { display: grid; grid-template-columns: 190px minmax(0, 1fr) 62px; gap: 10px; align-items: center; }
.bar-label { font-size: 11.5px; color: var(--text-primary); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.dual-bars { display: flex; flex-direction: column; gap: 3px; }
.bar-track { height: 7px; background: var(--bg-surface-soft); border: 1px solid var(--border-light); }
.bar-fill { height: 100%; min-width: 1px; }
.bar-fill.cite { background: var(--brand-primary); }
.bar-fill.unknown { background: var(--warn-600); }
.bar-value { text-align: right; font-size: 10.5px; color: var(--text-secondary); }
.stack100 { display: flex; height: 20px; width: 100%; background: var(--bg-surface-soft); border: 1px solid var(--border-light); overflow: hidden; }
.stack100 .part { display: flex; align-items: center; justify-content: center; color: var(--text-inverse); font-family: var(--font-mono); font-size: 9.5px; font-weight: 700; min-width: 1px; }
.legend { display: flex; flex-wrap: wrap; gap: 7px 16px; margin: 10px 0 0; }
.legend span { display: inline-flex; align-items: center; gap: 5px; font-family: var(--font-mono); font-size: 10.5px; color: var(--text-secondary); }
.legend i { width: 9px; height: 9px; border-radius: 1px; display: inline-block; }
.dot-cite { background: var(--brand-primary); }
.dot-unknown { background: var(--warn-600); }

/* ── 章节 ── */
.draft-chapters { display: flex; flex-direction: column; }
.draft-chapter { scroll-margin-top: 120px; }
.chapter-banner {
  display: flex; align-items: center; gap: 18px;
  padding: 14px 40px;
  background: var(--color-info-bg); color: var(--text-primary);
  border-top: 3px solid var(--brand-primary);
  border-bottom: 1px solid var(--color-info-border);
}
.chapter-no {
  font-family: var(--font-mono); font-size: 24px; font-weight: 700; line-height: 1;
  color: var(--brand-primary); border-right: 1px solid var(--color-info-border);
  padding-right: 18px; min-width: 88px;
}
.chapter-title { margin: 0; font-size: 18px; font-weight: 700; color: var(--text-primary); }
.chapter-side { margin-left: auto; text-align: right; font-family: var(--font-mono); font-size: 10.5px; color: var(--text-secondary); line-height: 1.8; white-space: nowrap; }
.chapter-overview { padding: 16px 40px 2px; }
.overview-label { display: block; font-size: 12px; font-weight: 700; color: var(--text-primary); margin-bottom: 8px; }
.chapter-body { padding: 8px 40px 26px; max-width: 900px; }
.chapter-text {
  margin: 0 0 12px; font-size: 13px; line-height: 1.9; color: var(--text-primary);
  white-space: pre-wrap; word-break: break-word;
}
.chapter-text strong { color: var(--text-primary); }
.inline-code { font-family: var(--font-mono); font-size: .92em; background: var(--bg-surface-soft); border: 1px solid var(--border-light); border-radius: var(--radius-xs); padding: 0 3px; }
.src { font-size: .86em; color: var(--text-secondary); }
.lab { font-family: var(--font-mono); font-size: .86em; font-weight: 700; color: var(--brand-primary); }
.chapter-section { margin-top: 4px; }
.section-title { margin: 24px 0 10px; font-size: 15px; font-weight: 700; color: var(--v8-dark); padding-bottom: 6px; border-bottom: 1px solid var(--border-light); }
.section-child { margin: 8px 0 8px 12px; }
.subsection-title { margin: 18px 0 8px; font-size: 13px; font-weight: 700; color: var(--text-primary); }
.table-wrap { overflow-x: auto; margin: 14px 0 18px; max-width: 100%; }
.data-table { width: 100%; border-collapse: collapse; font-size: 12.5px; min-width: 520px; }
.data-table thead th { background: var(--bg-surface-soft); border-top: 2px solid var(--brand-primary); border-bottom: 1px solid var(--border-light); padding: 8px 10px; text-align: left; font-weight: 700; color: var(--text-primary); white-space: nowrap; }
.data-table tbody td { padding: 8px 10px; border-bottom: 1px solid var(--border-light); vertical-align: top; line-height: 1.65; }
.data-table td.num { text-align: right; font-family: var(--font-mono); font-variant-numeric: tabular-nums; white-space: nowrap; }

/* 章末待确认 */
.chapter-unknowns { margin: 0 40px 22px; border: 1px solid var(--color-warning-border); background: var(--color-warning-bg); border-radius: var(--radius-xs); }
.chapter-unknowns summary { cursor: pointer; padding: 9px 13px; font-size: 12px; font-weight: 700; color: var(--warn-700); list-style: none; }
.chapter-unknowns summary::-webkit-details-marker { display: none; }
.chapter-unknowns summary::before { content: '+ '; font-family: var(--font-mono); }
.chapter-unknowns[open] summary::before { content: '− '; }
.unknown-list { margin: 0; padding: 0 14px 12px 30px; }
.unknown-list li { margin-bottom: 9px; font-size: 12px; line-height: 1.7; }
.unknown-id { font-family: var(--font-mono); font-size: 10.5px; color: var(--warn-700); margin-right: 6px; }
.unknown-action { display: block; color: var(--text-secondary); font-size: 11.5px; }
.chapter-foot { display: flex; justify-content: space-between; gap: 12px; padding: 9px 40px; border-top: 1px solid var(--border-light); font-size: 10.5px; color: var(--text-secondary); }

/* ── 附录 ── */
.annex { padding: 28px 40px 32px; border-top: 3px solid var(--v8-dark); background: var(--bg-surface-soft); }
.annex-title { margin: 0 0 4px; font-size: 19px; font-weight: 700; color: var(--text-primary); }
.annex-sub { margin: 0 0 18px; font-size: 11.5px; color: var(--text-secondary); line-height: 1.7; }
.gate-track { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 6px; margin-bottom: 18px; }
.gate { background: var(--bg-surface); border: 1px solid var(--border-light); border-top: 3px solid var(--border-normal); padding: 10px 9px; border-radius: var(--radius-xs); }
.gate.passed { border-top-color: var(--color-success); }
.gate.blocked { border-top-color: var(--color-danger); background: var(--color-danger-bg); }
.gate-id { display: block; font-weight: 700; font-size: 12px; }
.gate-name { display: block; font-size: 10.5px; color: var(--text-secondary); margin: 1px 0 4px; }
.gate-state { font-family: var(--font-mono); font-size: 9.5px; }
.gate.passed .gate-state { color: var(--ok-700); }
.gate.blocked .gate-state { color: var(--danger-700); }
.gate.pending .gate-state { color: var(--text-secondary); }
.annex-panel, .raw-panel { background: var(--bg-surface); border: 1px solid var(--border-light); border-radius: var(--radius-xs); margin-bottom: 6px; }
.annex-panel > summary, .raw-summary { cursor: pointer; padding: 9px 13px; font-size: 12px; font-weight: 700; list-style: none; color: var(--text-primary); }
.annex-panel > summary::-webkit-details-marker, .raw-summary::-webkit-details-marker { display: none; }
.annex-panel > summary::before, .raw-summary::before { content: '+ '; font-family: var(--font-mono); color: var(--brand-primary); }
.annex-panel[open] > summary::before, .raw-panel[open] .raw-summary::before { content: '− '; }
.panel-list { display: flex; flex-direction: column; gap: 8px; max-height: 420px; overflow: auto; padding: 0 13px 12px; }
.citation-item, .unknown-panel-item { display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px; padding: 6px 0; font-size: 12px; border-bottom: 1px dashed var(--border-light); }
.citation-item:last-child, .unknown-panel-item:last-child { border-bottom: 0; }
.citation-ref { flex-shrink: 0; font-size: 11px; font-weight: 700; color: var(--brand-primary); font-family: var(--font-mono); }
.citation-claim { font-weight: 600; color: var(--text-primary); }
.citation-source { color: var(--text-secondary); }
.citation-label { color: var(--brand-primary); font-family: var(--font-mono); }
.unknown-text { color: var(--warn-700); }
.limitation-item { padding: 4px 0; font-size: 12px; line-height: 1.6; color: var(--text-primary); border-bottom: 1px dashed var(--border-light); }
.gate-line { margin: 0; font-size: 12px; line-height: 1.6; color: var(--text-primary); }
.violation-item { display: flex; align-items: center; gap: 6px; font-size: 12px; padding: 4px 0; }
.panel-empty { margin: 0; font-size: 12px; color: var(--text-secondary); }
.raw-draft { max-height: 420px; margin: 8px 13px 13px; padding: 10px 12px; overflow: auto; font-size: 12px; line-height: 1.6; white-space: pre-wrap; word-break: break-word; background: var(--bg-surface-soft); border-radius: var(--radius-xs); }
.page-foot { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px 20px; padding: 14px 40px 18px; border-top: 1px solid var(--border-light); font-size: 10.5px; color: var(--text-secondary); }

@media (max-width: 900px) {
  .cover, .figure, .chapter-body, .annex, .page-foot { padding-left: 24px; padding-right: 24px; }
  .chapter-banner { padding-left: 24px; padding-right: 24px; }
  .chapter-overview { padding-left: 24px; padding-right: 24px; }
  .chapter-foot { padding-left: 24px; padding-right: 24px; }
  .chapter-unknowns { margin-left: 24px; margin-right: 24px; }
  .doc-nav { flex-wrap: wrap; gap: 8px; }
  .doc-nav-status { margin-left: 0; }
  .draft-chapter { scroll-margin-top: 132px; }
}
@media (max-width: 640px) {
  .bar-row { grid-template-columns: 108px minmax(0, 1fr) 52px; gap: 7px; }
  .bar-label .nav-code { display: none; }
  .chapter-banner { flex-wrap: wrap; gap: 8px 12px; padding-top: 12px; padding-bottom: 12px; }
  .chapter-no { font-size: 20px; min-width: 72px; padding-right: 10px; }
  .chapter-title { font-size: 16px; }
  .chapter-side { width: 100%; text-align: left; margin-left: 0; white-space: normal; }
  .gate-track { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .draft-chapter { scroll-margin-top: 132px; }
}
@media print {
  .doc-nav { display: none; }
  .sheet { border: 0; box-shadow: none; }
  .draft-chapter { break-before: page; }
  .figure, .data-table, .stack, .stack100 { break-inside: avoid; }
  .badge, .stack-seg { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
}
</style>
