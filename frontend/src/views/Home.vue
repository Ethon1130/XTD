<template>
  <div class="home">
    <!-- 顶栏 -->
    <header class="top-bar">
      <div class="brand">
        <span class="brand-name">信达通</span>
        <span class="brand-en mono">XinDaTong</span>
      </div>
      <nav class="nav-links">
        <router-link to="/" class="nav-item active">概览</router-link>
        <router-link to="/navigation" class="nav-item">路径规划</router-link>
        <router-link to="/admin" class="nav-item">性能看板</router-link>
      </nav>
      <div class="top-meta mono">v1.0 · build 20260418</div>
    </header>

    <!-- Hero -->
    <section class="hero">
      <div class="hero-inner">
        <div class="hero-left">
          <div class="eyebrow mono">原创算法 · 大学生创新创业训练计划</div>
          <h1 class="hero-title">信达通<br /><em>智能导航系统</em></h1>
          <p class="hero-algo">基于图嵌入的广义离策略强化学习算法</p>
          <p class="hero-desc">
            针对复杂随机路网下的<strong>准时到达 (SOTA)</strong> 难题，团队提出基于图嵌入的广义离策略强化学习算法。通过非累加性 MDP 建模、离策略采样及双重方差缩减技术，解决了传统算法计算效率低、训练不稳定及泛化能力弱的三大痛点，并完成多个标准网络上的全网零样本泛化验证。
          </p>
          <div class="hero-cta">
            <router-link to="/navigation" class="btn-primary">进入路径规划演示</router-link>
            <router-link to="/admin" class="btn-ghost">查看性能看板</router-link>
          </div>
        </div>

        <div class="hero-right">
          <div class="stat-grid">
            <div class="stat-cell accent">
              <div class="stat-num mono">+26<span class="unit">pp</span></div>
              <div class="stat-desc">SOTA 概率提升</div>
              <div class="stat-sub mono">vs LET 基线</div>
            </div>
            <div class="stat-cell accent">
              <div class="stat-num mono">&lt;50<span class="unit">ms</span></div>
              <div class="stat-desc">单次决策耗时</div>
              <div class="stat-sub mono">vs DP 类 −180×</div>
            </div>
            <div class="stat-cell">
              <div class="stat-num mono">1052<span class="unit">N</span></div>
              <div class="stat-desc">最大测试网络</div>
              <div class="stat-sub mono">成都主城 · 2836 边</div>
            </div>
            <div class="stat-cell">
              <div class="stat-num mono">8×10⁴</div>
              <div class="stat-desc">训练 episodes</div>
              <div class="stat-sub mono">100 OD pairs · d̃=32</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 痛点 → 解法 -->
    <section class="section-warm">
      <div class="section-inner">
        <div class="section-head">
          <div class="eyebrow mono">Three Pain Points · Three Solutions</div>
          <h2 class="section-title">解决传统方法的三大痛点</h2>
        </div>
        <div class="pain-grid">
          <article v-for="item in painPoints" :key="item.index" class="pain-card">
            <div class="pain-index mono">{{ item.index }}</div>
            <h3 class="pain-issue">{{ item.issue }}</h3>
            <p class="pain-cause">{{ item.cause }}</p>
            <div class="pain-sep">信达通解法</div>
            <p class="pain-solve">{{ item.solve }}</p>
            <div class="pain-result">
              <span class="result-tag">实测效果</span>
              <strong class="result-val">{{ item.result }}</strong>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- 算法能力矩阵 -->
    <section class="section-white">
      <div class="section-inner">
        <div class="section-head">
          <div class="eyebrow mono">Capability Matrix</div>
          <h2 class="section-title">四维能力上首次同时满足全部条件</h2>
        </div>
        <div class="table-wrap">
          <table class="cap-table">
            <thead>
              <tr>
                <th class="col-algo">算法</th>
                <th v-for="col in capabilityMatrix.columns" :key="col.key" class="col-cap mono">{{ col.label }}</th>
              </tr>
            </thead>
            <tbody>
              <tr
                v-for="row in capabilityMatrix.rows"
                :key="row.algo"
                :class="{ 'row-ours': row.algo === 'XDT' }"
              >
                <td class="col-algo">
                  <span class="algo-chip" :style="chipStyle(row.algo)">
                    {{ algoByKey[row.algo].label }}
                  </span>
                </td>
                <td v-for="col in capabilityMatrix.columns" :key="col.key" class="col-cap">
                  <span v-if="row[col.key] === true" class="mark-ok">
                    <svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M3 8.5L6.5 12 13 5" />
                    </svg>
                  </span>
                  <span v-else-if="row[col.key] === false" class="mark-no">
                    <svg viewBox="0 0 16 16" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
                      <path d="M4 4l8 8M12 4l-8 8" />
                    </svg>
                  </span>
                  <span v-else class="mark-dash">—</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- 性能图表 -->
    <section class="section-warm">
      <div class="section-inner">
        <div class="section-head">
          <div class="eyebrow mono">Benchmark Results</div>
          <h2 class="section-title">关键性能：SOTA 概率与决策耗时</h2>
        </div>
        <div class="chart-row">
          <div class="chart-card">
            <div class="chart-head">
              <strong>SOTA 概率对比</strong>
              <span class="mono chart-sub">成都主城 · 工作日高峰 · T = 1.0 × t<sub>LET</sub></span>
            </div>
            <v-chart class="chart" :option="sotaChartOption" autoresize />
          </div>
          <div class="chart-card">
            <div class="chart-head">
              <strong>单次决策耗时</strong>
              <span class="mono chart-sub">log scale · ms</span>
            </div>
            <v-chart class="chart" :option="decisionChartOption" autoresize />
          </div>
        </div>
        <p class="chart-caption mono">
          数据基于成都主城路网（1052 节点 · 2836 边），自建测试环境（Ryzen 5 3600 · 16GB RAM）。详见性能看板。
        </p>
      </div>
    </section>

    <!-- 算法核心架构 -->
    <section class="section-white">
      <div class="section-inner">
        <div class="section-head">
          <div class="eyebrow mono">System Architecture</div>
          <h2 class="section-title">图嵌入 → Actor-Critic → 离策略 → 信达通核心</h2>
        </div>
        <div class="arch-flow">
          <div class="arch-node">
            <strong>图嵌入层</strong>
            <span class="mono">one-hot ψ(i) → 32 维 φ(ψ(i))</span>
          </div>
          <div class="arch-arrow">↓</div>
          <div class="arch-pair">
            <div class="arch-node half">
              <strong>μ<sub>θ</sub></strong>
              <span class="mono">行为策略</span>
            </div>
            <div class="arch-node half">
              <strong>π<sub>θ</sub></strong>
              <span class="mono">评估策略</span>
            </div>
          </div>
          <div class="arch-arrow">↓</div>
          <div class="arch-node">
            <strong>离策略 + 双重方差缩减</strong>
            <span class="mono">加权重要性采样 · 控制变量</span>
          </div>
          <div class="arch-arrow">↓</div>
          <div class="arch-node">
            <strong>广义策略梯度 + 扩展价值函数</strong>
            <span class="mono">非累加性 MDP 适配</span>
          </div>
          <div class="arch-arrow">↓</div>
          <div class="arch-node arch-final">
            <strong>信达通算法核心</strong>
            <span class="mono">∇<sub>θ</sub> J<sub>s</sub>(π<sub>θ</sub>)</span>
          </div>
        </div>
      </div>
    </section>

    <!-- 演示工作流 -->
    <section class="section-warm">
      <div class="section-inner">
        <div class="section-head">
          <div class="eyebrow mono">Workflow</div>
          <h2 class="section-title">从模型推理到地图微调的端到端演示</h2>
        </div>
        <div class="flow-grid">
          <div v-for="(step, i) in workflow" :key="step.title" class="flow-card">
            <div class="flow-num mono">{{ String(i + 1).padStart(2, '0') }}</div>
            <strong class="flow-title">{{ step.title }}</strong>
            <p class="flow-desc">{{ step.desc }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 页脚 -->
    <footer class="footer">
      <div class="footer-inner">
        <span>信达通 · XinDaTong · 2026 大学生创新创业训练计划</span>
        <span class="mono footer-meta">7 algorithms · 4 networks · build 20260418</span>
      </div>
    </footer>
  </div>
</template>

<script>
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { BarChart } from 'echarts/charts'
import { TooltipComponent, GridComponent } from 'echarts/components'
import VChart from 'vue-echarts'
import {
  algorithmCatalog,
  algorithmByKey,
  painPoints,
  capabilityMatrix,
  sotaScore,
  decisionTimeMs
} from '@/data/algorithm'

use([CanvasRenderer, BarChart, TooltipComponent, GridComponent])

const WARM_GRID = '#E8E2D9'
const WARM_AXIS = '#D4C9BC'
const INK = '#1C1917'
const INK_MID = '#78716C'
const FONT_MONO = "'JetBrains Mono', monospace"
const FONT_SANS = "'DM Sans', sans-serif"

export default {
  name: 'Home',
  components: { VChart },
  data() {
    return {
      painPoints,
      capabilityMatrix,
      algoByKey: algorithmByKey,
      catalog: algorithmCatalog,
      sotaScore,
      decisionTimeMs,
      workflow: [
        { title: '算法推理', desc: '信达通策略网络给出最优候选路径并附上 SOTA 概率与决策耗时。' },
        { title: '地图叠加', desc: '将信达通、CTD、LET 三种算法的路径同图渲染对比，一眼看出差异。' },
        { title: '人工微调', desc: '在地图上拖动 waypoint 贴合实际公路与桥位，保证演示路线可解释。' },
        { title: '坐标固化', desc: '一键复制坐标数组，粘回 routeOptions 即可持久化为出厂路线。' }
      ]
    }
  },
  computed: {
    sotaChartOption() {
      const sorted = [...this.sotaScore].sort((a, b) => a.prob - b.prob)
      return {
        backgroundColor: 'transparent',
        grid: { left: 90, right: 64, top: 8, bottom: 16 },
        xAxis: {
          type: 'value', min: 0, max: 1,
          axisLine: { lineStyle: { color: WARM_AXIS } },
          axisLabel: { color: INK_MID, fontFamily: FONT_MONO, fontSize: 11, formatter: (v) => v.toFixed(1) },
          splitLine: { lineStyle: { color: WARM_GRID, type: 'dashed' } }
        },
        yAxis: {
          type: 'category',
          data: sorted.map((d) => d.algo === 'XDT' ? '信达通算法' : d.algo),
          axisLine: { lineStyle: { color: WARM_AXIS } },
          axisTick: { show: false },
          axisLabel: { color: INK, fontFamily: FONT_SANS, fontSize: 12, fontWeight: 600 }
        },
        tooltip: {
          trigger: 'item',
          backgroundColor: '#1C1917',
          borderColor: '#1C1917',
          textStyle: { color: '#fff', fontFamily: FONT_SANS },
          formatter: (p) => `${p.name} · P(SOTA) = ${p.value.toFixed(2)}`
        },
        series: [{
          type: 'bar',
          data: sorted.map((d) => ({
            value: d.prob,
            itemStyle: { color: d.algo === 'XDT' ? '#10b981' : '#D4C9BC', borderRadius: [0, 4, 4, 0] }
          })),
          barWidth: 20,
          label: {
            show: true, position: 'right',
            color: INK, fontFamily: FONT_MONO, fontSize: 12, fontWeight: 600,
            formatter: (p) => p.value.toFixed(2)
          }
        }]
      }
    },
    decisionChartOption() {
      const sorted = [...this.decisionTimeMs].sort((a, b) => a.ms - b.ms)
      return {
        backgroundColor: 'transparent',
        grid: { left: 90, right: 80, top: 8, bottom: 16 },
        xAxis: {
          type: 'log', min: 1, max: 100000,
          axisLine: { lineStyle: { color: WARM_AXIS } },
          axisLabel: { color: INK_MID, fontFamily: FONT_MONO, fontSize: 11 },
          splitLine: { lineStyle: { color: WARM_GRID, type: 'dashed' } }
        },
        yAxis: {
          type: 'category',
          data: sorted.map((d) => d.algo === 'XDT' ? '信达通算法' : d.algo),
          axisLine: { lineStyle: { color: WARM_AXIS } },
          axisTick: { show: false },
          axisLabel: { color: INK, fontFamily: FONT_SANS, fontSize: 12, fontWeight: 600 }
        },
        tooltip: {
          trigger: 'item',
          backgroundColor: '#1C1917',
          borderColor: '#1C1917',
          textStyle: { color: '#fff', fontFamily: FONT_SANS },
          formatter: (p) => {
            const ms = p.value
            return `${p.name} · ${ms >= 1000 ? (ms / 1000).toFixed(1) + ' s' : ms + ' ms'}`
          }
        },
        series: [{
          type: 'bar',
          data: sorted.map((d) => ({
            value: d.ms,
            itemStyle: { color: d.algo === 'XDT' ? '#10b981' : '#D4C9BC', borderRadius: [0, 4, 4, 0] }
          })),
          barWidth: 20,
          label: {
            show: true, position: 'right',
            color: INK, fontFamily: FONT_MONO, fontSize: 12, fontWeight: 600,
            formatter: (p) => p.value >= 1000 ? `${(p.value / 1000).toFixed(1)} s` : `${p.value} ms`
          }
        }]
      }
    }
  },
  methods: {
    chipStyle(algoKey) {
      const item = this.algoByKey[algoKey]
      if (!item) return {}
      return algoKey === 'XDT'
        ? { background: '#10b981', color: '#fff', borderColor: '#10b981' }
        : { background: 'transparent', color: '#44403C', borderColor: '#D4C9BC' }
    }
  }
}
</script>

<style scoped lang="scss">
.home {
  min-height: 100vh;
  background: var(--bg-base);
  color: var(--ink-900);
  font-family: var(--font-sans);
}

/* ── 顶栏 ── */
.top-bar {
  height: 64px;
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  gap: 32px;
  padding: 0 48px;
  background: var(--bg-base);
  border-bottom: 1px solid var(--rule);
  position: sticky;
  top: 0;
  z-index: 20;
}

.brand {
  display: flex;
  align-items: baseline;
  gap: 10px;
}
.brand-name {
  font-family: var(--font-display);
  font-style: italic;
  font-size: 22px;
  color: var(--ink-900);
  letter-spacing: -0.01em;
}
.brand-en {
  font-size: 11px;
  color: var(--ink-300);
  letter-spacing: 0.1em;
  text-transform: uppercase;
}

.nav-links {
  display: flex;
  justify-content: center;
  gap: 32px;
}
.nav-item {
  color: var(--ink-500);
  text-decoration: none;
  font-size: 14px;
  font-weight: 400;
  letter-spacing: 0.01em;
  padding-bottom: 2px;
  border-bottom: 1.5px solid transparent;
  transition: color 0.15s, border-color 0.15s;
  &:hover { color: var(--ink-900); }
  &.active {
    color: var(--ink-900);
    border-bottom-color: var(--ours);
    font-weight: 500;
  }
}

.top-meta {
  font-size: 11px;
  color: var(--ink-300);
  letter-spacing: 0.04em;
}

/* ── Hero ── */
.hero {
  background: var(--bg-base);
  padding: 80px 0 72px;
}
.hero-inner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 48px;
  display: grid;
  grid-template-columns: 1.35fr 1fr;
  gap: 72px;
  align-items: center;
}

.hero-left {
  display: flex;
  flex-direction: column;
}

.eyebrow {
  font-size: 11px;
  font-weight: 500;
  color: var(--ours-deep);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  margin-bottom: 20px;
}

.hero-title {
  font-family: var(--font-display);
  font-size: clamp(52px, 6vw, 88px);
  font-weight: 400;
  line-height: 1.05;
  letter-spacing: -0.02em;
  color: var(--ink-900);
  margin-bottom: 16px;

  em {
    font-style: italic;
    color: var(--ours-deep);
  }
}

.hero-algo {
  font-size: 15px;
  color: var(--ink-500);
  margin-bottom: 24px;
  font-weight: 400;
  line-height: 1.6;
}

.hero-desc {
  font-size: 15px;
  line-height: 1.8;
  color: var(--ink-700);
  max-width: 520px;
  margin-bottom: 36px;
  strong { color: var(--ink-900); font-weight: 600; }
}

.hero-cta {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

.btn-primary {
  display: inline-flex;
  align-items: center;
  height: 42px;
  padding: 0 24px;
  background: var(--ours);
  color: #fff;
  border-radius: 6px;
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  transition: background 0.15s;
  &:hover { background: var(--ours-deep); }
}
.btn-ghost {
  display: inline-flex;
  align-items: center;
  height: 42px;
  padding: 0 20px;
  border: 1px solid var(--rule-warm);
  color: var(--ink-700);
  border-radius: 6px;
  text-decoration: none;
  font-size: 14px;
  font-weight: 400;
  background: transparent;
  transition: border-color 0.15s, color 0.15s;
  &:hover { border-color: var(--ink-500); color: var(--ink-900); }
}

/* Hero stat grid */
.stat-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}
.stat-cell {
  background: var(--bg-card);
  border: 1px solid var(--rule);
  border-radius: 10px;
  padding: 24px 20px 20px;
  box-shadow: var(--shadow-card);
  transition: box-shadow 0.2s;
  &:hover { box-shadow: var(--shadow-lift); }

  &.accent .stat-num { color: var(--ours-deep); }
}
.stat-num {
  font-size: 42px;
  font-weight: 600;
  line-height: 1;
  color: var(--ink-900);
  margin-bottom: 8px;
  letter-spacing: -0.03em;

  .unit {
    font-size: 16px;
    font-weight: 500;
    margin-left: 2px;
    opacity: 0.7;
  }
}
.stat-desc {
  font-size: 13px;
  font-weight: 500;
  color: var(--ink-700);
  margin-bottom: 4px;
}
.stat-sub {
  font-size: 11px;
  color: var(--ink-300);
  letter-spacing: 0.02em;
}

/* ── Section 公用 ── */
.section-warm {
  background: var(--bg-soft);
  padding: 80px 0;
}
.section-white {
  background: var(--bg-card);
  padding: 80px 0;
}
.section-inner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 48px;
}
.section-head {
  margin-bottom: 48px;
}
.section-title {
  font-family: var(--font-display);
  font-size: clamp(28px, 3vw, 42px);
  font-weight: 400;
  line-height: 1.15;
  letter-spacing: -0.02em;
  color: var(--ink-900);
  margin-top: 10px;
}

/* ── 痛点三栏 ── */
.pain-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}
.pain-card {
  background: var(--bg-card);
  border: 1px solid var(--rule);
  border-radius: 10px;
  padding: 32px 28px;
  box-shadow: var(--shadow-card);
  display: flex;
  flex-direction: column;
}
.pain-index {
  font-size: 40px;
  font-weight: 600;
  color: var(--ours);
  font-family: var(--font-display);
  font-style: italic;
  line-height: 1;
  margin-bottom: 16px;
  letter-spacing: -0.02em;
}
.pain-issue {
  font-size: 17px;
  font-weight: 600;
  color: var(--ink-900);
  margin-bottom: 12px;
}
.pain-cause {
  font-size: 13px;
  line-height: 1.7;
  color: var(--ink-500);
  margin-bottom: 20px;
  flex: 1;
}
.pain-sep {
  font-size: 11px;
  font-weight: 600;
  color: var(--ours-deep);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  margin-bottom: 10px;
  padding-top: 16px;
  border-top: 1px solid var(--rule);
}
.pain-solve {
  font-size: 13px;
  line-height: 1.65;
  color: var(--ink-700);
  margin-bottom: 16px;
}
.pain-result {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  margin-top: auto;
}
.result-tag {
  font-size: 11px;
  background: var(--ours-soft);
  color: var(--ours-deep);
  border-radius: 4px;
  padding: 2px 8px;
  font-weight: 500;
}
.result-val {
  font-size: 13px;
  font-weight: 600;
  color: var(--ours-deep);
  font-family: var(--font-mono);
}

/* ── 能力矩阵 ── */
.table-wrap {
  overflow-x: auto;
  border-radius: 10px;
  border: 1px solid var(--rule);
  box-shadow: var(--shadow-card);
}
.cap-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;

  th {
    background: var(--bg-soft);
    color: var(--ink-500);
    font-size: 12px;
    font-weight: 500;
    letter-spacing: 0.04em;
    padding: 14px 20px;
    text-align: left;
    border-bottom: 1px solid var(--rule);
    white-space: nowrap;

    &.col-cap {
      text-align: center;
      font-family: var(--font-mono);
      font-size: 11px;
    }
  }

  td {
    padding: 13px 20px;
    border-bottom: 1px solid var(--rule);
    vertical-align: middle;

    &.col-cap { text-align: center; }
  }

  tr:last-child td { border-bottom: none; }

  .row-ours td {
    background: var(--ours-soft);
    &:first-child { border-left: 3px solid var(--ours); }
  }
}
.col-algo { width: 160px; }
.col-cap  { width: 110px; }

.algo-chip {
  display: inline-block;
  padding: 3px 10px;
  border-radius: 5px;
  border: 1px solid;
  font-size: 12px;
  font-weight: 500;
  font-family: var(--font-mono);
  white-space: nowrap;
}

.mark-ok  { color: var(--ours); display: inline-flex; align-items: center; }
.mark-no  { color: var(--ink-300); display: inline-flex; align-items: center; }
.mark-dash { color: var(--ink-300); font-family: var(--font-mono); font-size: 14px; }

/* ── 图表 ── */
.chart-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin-bottom: 20px;
}
.chart-card {
  background: var(--bg-card);
  border: 1px solid var(--rule);
  border-radius: 10px;
  padding: 24px;
  box-shadow: var(--shadow-card);
}
.chart-head {
  display: flex;
  flex-direction: column;
  gap: 4px;
  margin-bottom: 16px;

  strong { font-size: 14px; font-weight: 600; color: var(--ink-900); }
}
.chart-sub {
  font-size: 11px;
  color: var(--ink-300);
  letter-spacing: 0.02em;
}
.chart {
  height: 280px;
  width: 100%;
}
.chart-caption {
  font-size: 11px;
  color: var(--ink-300);
  text-align: center;
  letter-spacing: 0.02em;
  line-height: 1.7;
}

/* ── 架构图 ── */
.arch-flow {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  max-width: 560px;
  margin: 0 auto;
}
.arch-node {
  width: 100%;
  background: var(--bg-base);
  border: 1px solid var(--rule);
  border-radius: 8px;
  padding: 16px 24px;
  display: flex;
  flex-direction: column;
  gap: 4px;
  box-shadow: var(--shadow-card);

  strong {
    font-size: 14px;
    font-weight: 600;
    color: var(--ink-900);
  }
  span {
    font-size: 12px;
    color: var(--ink-500);
  }

  &.half {
    flex: 1;
  }
}
.arch-pair {
  display: flex;
  gap: 12px;
  width: 100%;
}
.arch-arrow {
  font-size: 18px;
  color: var(--ink-300);
  line-height: 1;
  padding: 4px 0;
}
.arch-final {
  border: 2px solid var(--ours);
  background: var(--ours-tint);

  strong { color: var(--ours-deep); }
  span { color: var(--ours-deep); }
}

/* ── 工作流 ── */
.flow-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}
.flow-card {
  background: var(--bg-card);
  border: 1px solid var(--rule);
  border-radius: 10px;
  padding: 28px 24px;
  box-shadow: var(--shadow-card);
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.flow-num {
  font-size: 36px;
  font-weight: 600;
  color: var(--ours);
  line-height: 1;
  font-family: var(--font-display);
  font-style: italic;
  letter-spacing: -0.02em;
}
.flow-title {
  font-size: 15px;
  font-weight: 600;
  color: var(--ink-900);
}
.flow-desc {
  font-size: 13px;
  line-height: 1.7;
  color: var(--ink-500);
}

/* ── 页脚 ── */
.footer {
  background: var(--bg-soft);
  border-top: 1px solid var(--rule);
  padding: 24px 0;
}
.footer-inner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 48px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 13px;
  color: var(--ink-500);
}
.footer-meta {
  font-size: 11px;
  color: var(--ink-300);
  letter-spacing: 0.04em;
}

/* ── 响应式 ── */
@media (max-width: 1024px) {
  .hero-inner { grid-template-columns: 1fr; gap: 48px; }
  .pain-grid  { grid-template-columns: 1fr; }
  .chart-row  { grid-template-columns: 1fr; }
  .flow-grid  { grid-template-columns: 1fr 1fr; }
}
@media (max-width: 640px) {
  .top-bar { padding: 0 20px; }
  .section-inner, .hero-inner, .footer-inner { padding: 0 20px; }
  .stat-grid { grid-template-columns: 1fr 1fr; }
  .flow-grid { grid-template-columns: 1fr; }
}
</style>
