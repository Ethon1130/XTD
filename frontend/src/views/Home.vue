<template>
  <div class="home">
    <!-- 01 顶栏 -->
    <header class="top-bar">
      <div class="brand">
        <strong>信达通</strong>
        <span class="mono">XinDaTong</span>
      </div>
      <nav class="nav-links">
        <router-link to="/" class="nav-item active">概览</router-link>
        <router-link to="/navigation" class="nav-item">路径规划</router-link>
        <router-link to="/admin" class="nav-item">性能看板</router-link>
      </nav>
      <div class="meta mono">v1.0 · build 20260418</div>
    </header>

    <!-- 02 Hero -->
    <section class="hero">
      <div class="hero-left">
        <div class="kicker mono">原创算法 · 大学生创新创业训练计划</div>
        <h1 class="hero-title">信达通智能导航系统</h1>
        <div class="hero-sub">基于图嵌入的广义离策略强化学习算法</div>
        <p class="hero-desc">
          针对复杂随机路网下的<strong>准时到达 (SOTA)</strong> 难题，团队提出
          基于图嵌入的广义离策略强化学习算法。通过非累加性 MDP 建模、离策略
          采样及双重方差缩减技术，解决了传统算法<strong>计算效率低、训练不稳定
          及泛化能力弱</strong>的三大痛点，并完成了多个标准网络上的基准测试与
          全网零样本泛化验证。
        </p>
        <div class="hero-cta">
          <router-link to="/navigation" class="btn primary">→ 进入路径规划演示</router-link>
          <router-link to="/admin" class="btn ghost">→ 查看性能看板</router-link>
        </div>
      </div>

      <div class="hero-right">
        <div class="stat-grid">
          <div class="stat-cell highlight">
            <div class="stat-num mono">+26<span class="unit">pp</span></div>
            <div class="stat-label">SOTA 概率提升</div>
            <div class="stat-cap">vs LET 基线</div>
          </div>
          <div class="stat-cell highlight">
            <div class="stat-num mono">&lt;50<span class="unit">ms</span></div>
            <div class="stat-label">单次决策耗时</div>
            <div class="stat-cap">vs DP 类 −180×</div>
          </div>
          <div class="stat-cell">
            <div class="stat-num mono">1052<span class="unit">N</span></div>
            <div class="stat-label">最大测试网络</div>
            <div class="stat-cap">成都主城 · 2836 边</div>
          </div>
          <div class="stat-cell">
            <div class="stat-num mono">8<span class="unit">×10⁴</span></div>
            <div class="stat-label">训练 episodes</div>
            <div class="stat-cap">100 OD pairs · d̃=32</div>
          </div>
        </div>
      </div>
    </section>

    <!-- 03 痛点 → 解法 -->
    <section class="band">
      <div class="band-inner">
        <div class="section-head">
          <div class="kicker mono">Three Pain Points · Three Solutions</div>
          <h2 class="section-title">解决传统方法的三大痛点</h2>
        </div>

        <div class="pain-grid">
          <article v-for="item in painPoints" :key="item.index" class="pain-card">
            <div class="pain-index mono">{{ item.index }}</div>
            <h3 class="pain-issue">{{ item.issue }}</h3>
            <p class="pain-cause">{{ item.cause }}</p>
            <div class="pain-divider">信达通解法</div>
            <p class="pain-solve">{{ item.solve }}</p>
            <div class="pain-result">
              <span class="result-label">实测效果</span>
              <strong class="result-value">{{ item.result }}</strong>
              <span class="result-metric mono">{{ item.metric }}</span>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- 04 算法定位表 -->
    <section class="white-band">
      <div class="band-inner">
        <div class="section-head">
          <div class="kicker mono">Capability Matrix</div>
          <h2 class="section-title">四维能力上首次同时满足全部条件</h2>
        </div>

        <table class="cap-table">
          <thead>
            <tr>
              <th class="algo-col">算法</th>
              <th v-for="col in capabilityMatrix.columns" :key="col.key" class="mono">{{ col.label }}</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="row in capabilityMatrix.rows"
              :key="row.algo"
              :class="{ 'is-ours': row.algo === 'XDT' }"
            >
              <td class="algo-col">
                <span class="algo-tag" :style="tagStyle(row.algo)">{{ algoByKey[row.algo].label }}</span>
              </td>
              <td v-for="col in capabilityMatrix.columns" :key="col.key" class="cell-icon">
                <span v-if="row[col.key] === true" class="cell-mark ok" aria-label="支持">
                  <svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true">
                    <path d="M3.5 8.2 L6.5 11 L12.5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
                  </svg>
                </span>
                <span v-else-if="row[col.key] === false" class="cell-mark no" aria-label="不支持"></span>
                <span v-else class="cell-mark dash" aria-label="不适用">—</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- 05 关键性能图表 -->
    <section class="band">
      <div class="band-inner">
        <div class="section-head">
          <div class="kicker mono">Benchmark Results</div>
          <h2 class="section-title">关键性能：SOTA 概率与决策耗时</h2>
        </div>

        <div class="chart-row">
          <div class="chart-card">
            <div class="chart-card-head">
              <strong>SOTA 概率对比</strong>
              <span class="mono">成都主城 · 工作日高峰 · T = 1.0 × tLET</span>
            </div>
            <v-chart class="chart" :option="sotaChartOption" autoresize />
          </div>

          <div class="chart-card">
            <div class="chart-card-head">
              <strong>单次决策耗时</strong>
              <span class="mono">log scale · ms</span>
            </div>
            <v-chart class="chart" :option="decisionChartOption" autoresize />
          </div>
        </div>

        <p class="chart-caption mono">
          数据基于成都主城路网（1052 节点 · 2836 边），自建测试环境（Ryzen 5 3600 · 16GB RAM）。详见性能看板。
        </p>
      </div>
    </section>

    <!-- 06 算法核心架构 -->
    <section class="white-band">
      <div class="band-inner">
        <div class="section-head">
          <div class="kicker mono">System Architecture</div>
          <h2 class="section-title">图嵌入 → Actor-Critic → 离策略 → 信达通核心</h2>
        </div>

        <div class="arch-flow">
          <div class="arch-node">
            <strong>图嵌入层</strong>
            <span class="mono">one-hot ψ(i) → 32 维 φ(ψ(i))</span>
          </div>
          <div class="arch-arrow"></div>

          <div class="arch-pair">
            <div class="arch-node">
              <strong>μ<sub>θ</sub></strong>
              <span class="mono">行为策略</span>
            </div>
            <div class="arch-node">
              <strong>π<sub>θ</sub></strong>
              <span class="mono">评估策略</span>
            </div>
          </div>
          <div class="arch-arrow"></div>

          <div class="arch-node">
            <strong>离策略 + 双重方差缩减</strong>
            <span class="mono">加权重要性采样 · 控制变量</span>
          </div>
          <div class="arch-arrow"></div>

          <div class="arch-node">
            <strong>广义策略梯度 + 扩展价值函数</strong>
            <span class="mono">非累加性 MDP 适配</span>
          </div>
          <div class="arch-arrow"></div>

          <div class="arch-node final">
            <strong>信达通算法核心</strong>
            <span class="mono">∇<sub>θ</sub> J<sub>s</sub>(π<sub>θ</sub>)</span>
          </div>
        </div>
      </div>
    </section>

    <!-- 07 演示工作流 -->
    <section class="band">
      <div class="band-inner">
        <div class="section-head">
          <div class="kicker mono">Workflow</div>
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

    <!-- 08 页脚 -->
    <footer class="bottom-bar">
      <div class="foot-left">
        信达通 · XinDaTong · 2026 大学生创新创业训练计划
      </div>
      <div class="foot-right mono">
        7 algorithms · 4 networks · build 20260418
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
        grid: { left: 80, right: 64, top: 8, bottom: 16 },
        xAxis: {
          type: 'value',
          min: 0,
          max: 1,
          axisLine: { lineStyle: { color: '#cbd5e1' } },
          axisLabel: {
            color: '#64748b',
            fontFamily: 'JetBrains Mono, monospace',
            fontSize: 11,
            formatter: (v) => v.toFixed(1)
          },
          splitLine: { lineStyle: { color: '#e2e8f0', type: 'dashed' } }
        },
        yAxis: {
          type: 'category',
          data: sorted.map((d) => d.algo === 'XDT' ? '信达通算法' : d.algo),
          axisLine: { lineStyle: { color: '#cbd5e1' } },
          axisTick: { show: false },
          axisLabel: {
            color: '#0f172a',
            fontFamily: 'Inter, sans-serif',
            fontSize: 12,
            fontWeight: 600
          }
        },
        tooltip: {
          trigger: 'item',
          backgroundColor: '#0f172a',
          borderColor: '#0f172a',
          textStyle: { color: '#fff', fontFamily: 'Inter, sans-serif' },
          formatter: (p) => `${p.name} · P(SOTA) = ${p.value.toFixed(2)}`
        },
        series: [
          {
            type: 'bar',
            data: sorted.map((d) => ({
              value: d.prob,
              itemStyle: { color: d.algo === 'XDT' ? '#10b981' : '#cbd5e1', borderRadius: [0, 4, 4, 0] }
            })),
            barWidth: 18,
            label: {
              show: true,
              position: 'right',
              color: '#0f172a',
              fontFamily: 'JetBrains Mono, monospace',
              fontSize: 12,
              fontWeight: 600,
              formatter: (p) => p.value.toFixed(2)
            }
          }
        ]
      }
    },
    decisionChartOption() {
      const sorted = [...this.decisionTimeMs].sort((a, b) => a.ms - b.ms)
      return {
        grid: { left: 80, right: 80, top: 8, bottom: 16 },
        xAxis: {
          type: 'log',
          min: 1,
          max: 100000,
          axisLine: { lineStyle: { color: '#cbd5e1' } },
          axisLabel: {
            color: '#64748b',
            fontFamily: 'JetBrains Mono, monospace',
            fontSize: 11,
            formatter: (v) => `${v}`
          },
          splitLine: { lineStyle: { color: '#e2e8f0', type: 'dashed' } }
        },
        yAxis: {
          type: 'category',
          data: sorted.map((d) => d.algo === 'XDT' ? '信达通算法' : d.algo),
          axisLine: { lineStyle: { color: '#cbd5e1' } },
          axisTick: { show: false },
          axisLabel: {
            color: '#0f172a',
            fontFamily: 'Inter, sans-serif',
            fontSize: 12,
            fontWeight: 600
          }
        },
        tooltip: {
          trigger: 'item',
          backgroundColor: '#0f172a',
          borderColor: '#0f172a',
          textStyle: { color: '#fff', fontFamily: 'Inter, sans-serif' },
          formatter: (p) => {
            const ms = p.value
            const text = ms >= 1000 ? `${(ms / 1000).toFixed(1)} s` : `${ms} ms`
            return `${p.name} · 决策 ${text}`
          }
        },
        series: [
          {
            type: 'bar',
            data: sorted.map((d) => ({
              value: d.ms,
              itemStyle: { color: d.algo === 'XDT' ? '#10b981' : '#cbd5e1', borderRadius: [0, 4, 4, 0] }
            })),
            barWidth: 18,
            label: {
              show: true,
              position: 'right',
              color: '#0f172a',
              fontFamily: 'JetBrains Mono, monospace',
              fontSize: 12,
              fontWeight: 600,
              formatter: (p) => (p.value >= 1000 ? `${(p.value / 1000).toFixed(1)} s` : `${p.value} ms`)
            }
          }
        ]
      }
    }
  },
  methods: {
    tagStyle(algoKey) {
      const item = this.algoByKey[algoKey]
      if (!item) return {}
      return algoKey === 'XDT'
        ? { background: item.color, color: '#fff' }
        : { background: 'transparent', color: '#0f172a', border: `1px solid ${item.color}` }
    }
  }
}
</script>

<style scoped lang="scss">
.home {
  min-height: 100vh;
  background: var(--bg-base);
  color: var(--ink-900);
}

/* —— 顶栏 —— */
.top-bar {
  height: 64px;
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  gap: 32px;
  padding: 0 40px;
  border-bottom: 1px solid var(--rule);
  background: var(--bg-base);
  position: sticky;
  top: 0;
  z-index: 10;

  .brand {
    display: flex;
    align-items: baseline;
    gap: 10px;

    strong {
      font-size: 20px;
      font-weight: 700;
      letter-spacing: -0.01em;
    }

    span {
      font-size: 12px;
      color: var(--ink-500);
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }
  }

  .nav-links {
    display: flex;
    justify-content: center;
    gap: 28px;

    .nav-item {
      color: var(--ink-700);
      text-decoration: none;
      font-size: 14px;
      padding-bottom: 4px;
      border-bottom: 2px solid transparent;
      transition: color 0.2s, border-color 0.2s;

      &:hover {
        color: var(--ink-900);
      }

      &.active {
        color: var(--ink-900);
        border-bottom-color: var(--ours);
        font-weight: 600;
      }
    }
  }

  .meta {
    font-size: 12px;
    color: var(--ink-500);
  }
}

/* —— Hero —— */
.hero {
  display: grid;
  grid-template-columns: 1.4fr 1fr;
  gap: 56px;
  padding: 80px 40px 64px;
  max-width: 1280px;
  margin: 0 auto;
}

.hero-left {
  display: flex;
  flex-direction: column;
}

.kicker {
  font-size: 12px;
  font-weight: 500;
  color: var(--accent);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  margin-bottom: 18px;
}

.hero-title {
  font-size: var(--t-hero);
  font-weight: 700;
  line-height: 1.05;
  letter-spacing: -0.02em;
  margin-bottom: 14px;
}

.hero-sub {
  font-size: 18px;
  color: var(--ink-700);
  margin-bottom: 24px;
  font-weight: 500;
}

.hero-desc {
  font-size: 15px;
  line-height: 1.75;
  color: var(--ink-700);
  max-width: 560px;
  margin-bottom: 32px;

  strong {
    color: var(--ink-900);
    font-weight: 600;
  }
}

.hero-cta {
  display: flex;
  gap: 12px;
}

.btn {
  display: inline-flex;
  align-items: center;
  height: 44px;
  padding: 0 22px;
  border-radius: var(--r-md);
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  transition: transform 0.15s, background 0.15s, color 0.15s;

  &.primary {
    background: var(--ours);
    color: #fff;

    &:hover {
      background: var(--ours-deep);
    }
  }

  &.ghost {
    border: 1px solid var(--rule-strong);
    color: var(--ink-900);
    background: transparent;

    &:hover {
      background: var(--bg-soft);
    }
  }
}

.hero-right {
  display: flex;
  align-items: center;
}

.stat-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  width: 100%;
  border: 1px solid var(--rule);
  border-radius: var(--r-md);
  background: var(--bg-base);
  overflow: hidden;
}

.stat-cell {
  padding: 28px 24px;
  border-right: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);

  &:nth-child(2n) { border-right: 0; }
  &:nth-child(n+3) { border-bottom: 0; }

  .stat-num {
    font-size: 56px;
    font-weight: 600;
    line-height: 1;
    color: var(--ink-900);

    .unit {
      margin-left: 4px;
      font-size: 16px;
      font-weight: 500;
      color: var(--ink-500);
    }
  }

  .stat-label {
    margin-top: 12px;
    font-size: 13px;
    font-weight: 500;
    color: var(--ink-700);
  }

  .stat-cap {
    margin-top: 4px;
    font-size: 11px;
    color: var(--ink-500);
    font-family: var(--font-mono);
  }

  &.highlight .stat-num {
    color: var(--ours-deep);
  }
}

/* —— 分区 —— */
.band {
  background: var(--bg-soft);
  padding: 80px 40px;
}

.white-band {
  background: var(--bg-base);
  padding: 80px 40px;
  border-top: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
}

.band-inner {
  max-width: 1280px;
  margin: 0 auto;
}

.section-head {
  margin-bottom: 48px;
}

.section-title {
  font-size: var(--t-h2);
  font-weight: 700;
  letter-spacing: -0.015em;
  margin-top: 8px;
}

/* —— 痛点三栏 —— */
.pain-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.pain-card {
  padding: 32px 28px;
  background: var(--bg-base);
  border: 1px solid var(--rule);
  border-radius: var(--r-md);
  display: flex;
  flex-direction: column;

  .pain-index {
    font-size: 14px;
    color: var(--ink-300);
    margin-bottom: 16px;
  }

  .pain-issue {
    font-size: 24px;
    font-weight: 700;
    margin-bottom: 12px;
    color: var(--ink-900);
  }

  .pain-cause {
    font-size: 14px;
    color: var(--ink-700);
    line-height: 1.7;
    margin-bottom: 24px;
  }

  .pain-divider {
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--accent);
    padding-top: 16px;
    border-top: 1px solid var(--rule);
    margin-bottom: 8px;
  }

  .pain-solve {
    font-size: 14px;
    color: var(--ink-900);
    font-weight: 500;
    margin-bottom: 20px;
    line-height: 1.6;
  }

  .pain-result {
    margin-top: auto;
    padding: 14px 16px;
    background: var(--ours-tint);
    border-radius: var(--r-sm);
    border-left: 3px solid var(--ours);
    display: flex;
    flex-direction: column;
    gap: 4px;

    .result-label {
      font-size: 11px;
      color: var(--ours-deep);
      text-transform: uppercase;
      letter-spacing: 0.08em;
      font-weight: 600;
    }

    .result-value {
      font-size: 16px;
      color: var(--ours-deep);
    }

    .result-metric {
      font-size: 12px;
      color: var(--ours-deep);
      opacity: 0.75;
    }
  }
}

/* —— 算法定位表 —— */
.cap-table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  border: 1px solid var(--rule);
  border-radius: var(--r-md);
  overflow: hidden;

  th,
  td {
    padding: 18px 24px;
    text-align: center;
    font-size: 14px;
  }

  th {
    background: var(--bg-soft);
    color: var(--ink-500);
    font-weight: 500;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    border-bottom: 1px solid var(--rule);
  }

  .algo-col {
    text-align: left;
    width: 200px;
  }

  td {
    border-bottom: 1px solid var(--rule);
    color: var(--ink-700);
  }

  tr:last-child td {
    border-bottom: 0;
  }

  tr.is-ours {
    background: var(--ours-tint);

    td {
      color: var(--ours-deep);
      font-weight: 600;
      border-bottom-color: var(--ours-soft);
    }

    td.algo-col {
      position: relative;
    }

    td.algo-col::before {
      content: '';
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 4px;
      background: var(--ours);
    }
  }
}

.algo-tag {
  display: inline-flex;
  align-items: center;
  height: 28px;
  padding: 0 12px;
  border-radius: 999px;
  font-size: 13px;
  font-weight: 600;
  font-family: var(--font-sans);
}

.cell-icon {
  font-size: 0;
}

.cell-mark {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  border-radius: 999px;
  font-size: 12px;
  font-family: var(--font-mono);

  &.ok {
    background: var(--ours);
    color: #fff;
  }

  &.no {
    background: transparent;
    border: 1.5px solid var(--ink-300);
  }

  &.dash {
    color: var(--ink-300);
    font-weight: 500;
  }
}

/* —— 关键性能图表 —— */
.chart-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}

.chart-card {
  background: var(--bg-base);
  border: 1px solid var(--rule);
  border-radius: var(--r-md);
  padding: 24px;

  .chart-card-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 20px;
    padding-bottom: 16px;
    border-bottom: 1px solid var(--rule);

    strong {
      font-size: 16px;
      font-weight: 600;
    }

    span {
      font-size: 11px;
      color: var(--ink-500);
    }
  }

  .chart {
    height: 320px;
    width: 100%;
  }
}

.chart-caption {
  margin-top: 20px;
  text-align: center;
  font-size: 11px;
  color: var(--ink-500);
}

/* —— 算法核心架构 —— */
.arch-flow {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0;
}

.arch-node {
  min-width: 360px;
  padding: 18px 28px;
  border: 1px solid var(--rule-strong);
  border-radius: var(--r-md);
  background: var(--bg-base);
  text-align: center;
  display: flex;
  flex-direction: column;
  gap: 4px;

  strong {
    font-size: 16px;
    font-weight: 600;
    color: var(--ink-900);
  }

  span {
    font-size: 12px;
    color: var(--ink-500);
  }

  &.final {
    min-width: 380px;
    padding: 24px 32px;
    border: 2px solid var(--ours);
    background: var(--ours-tint);
    box-shadow: 0 0 0 4px var(--ours-tint), 0 0 0 5px var(--ours);

    strong {
      color: var(--ours-deep);
      font-size: 18px;
    }

    span {
      color: var(--ours-deep);
      opacity: 0.8;
    }
  }
}

.arch-pair {
  display: flex;
  gap: 28px;

  .arch-node {
    min-width: 180px;
  }
}

.arch-arrow {
  width: 1px;
  height: 32px;
  background: var(--rule-strong);
  position: relative;

  &::after {
    content: '';
    position: absolute;
    bottom: -1px;
    left: 50%;
    transform: translateX(-50%);
    width: 0;
    height: 0;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid var(--rule-strong);
  }
}

/* —— 工作流四步 —— */
.flow-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}

.flow-card {
  padding: 28px 24px;
  background: var(--bg-base);
  border: 1px solid var(--rule);
  border-radius: var(--r-md);
  display: flex;
  flex-direction: column;
  gap: 10px;

  .flow-num {
    font-size: 40px;
    font-weight: 600;
    color: var(--ours);
    line-height: 1;
  }

  .flow-title {
    font-size: 18px;
    font-weight: 600;
    margin-top: 8px;
  }

  .flow-desc {
    font-size: 13px;
    color: var(--ink-500);
    line-height: 1.6;
  }
}

/* —— 页脚 —— */
.bottom-bar {
  padding: 28px 40px;
  border-top: 1px solid var(--rule);
  background: var(--bg-base);
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  color: var(--ink-500);
}

/* —— 响应式 —— */
@media (max-width: 1180px) {
  .hero {
    grid-template-columns: 1fr;
    gap: 40px;
    padding: 56px 32px;
  }
  .pain-grid { grid-template-columns: 1fr 1fr; }
  .pain-grid .pain-card:last-child { grid-column: 1 / -1; }
  .chart-row { grid-template-columns: 1fr; }
  .flow-grid { grid-template-columns: repeat(2, 1fr); }
}

@media (max-width: 768px) {
  .top-bar {
    grid-template-columns: 1fr;
    height: auto;
    padding: 16px 20px;
    gap: 12px;

    .meta { display: none; }
  }
  .hero { padding: 40px 20px; }
  .hero-title { font-size: 36px; }
  .stat-grid { grid-template-columns: 1fr; }
  .stat-cell {
    border-right: 0;
    border-bottom: 1px solid var(--rule);

    &:last-child { border-bottom: 0; }
  }
  .band, .white-band { padding: 56px 20px; }
  .pain-grid { grid-template-columns: 1fr; }
  .pain-grid .pain-card:last-child { grid-column: auto; }
  .flow-grid { grid-template-columns: 1fr; }
  .arch-node, .arch-node.final { min-width: 0; width: 100%; }
  .arch-pair { width: 100%; }
  .cap-table {
    th, td { padding: 12px 8px; font-size: 12px; }
    .algo-col { width: auto; }
  }
}
</style>
