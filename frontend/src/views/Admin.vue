<template>
  <div class="admin">
    <!-- 顶栏 -->
    <header class="admin-header">
      <button class="back-btn" @click="goHome">
        <el-icon><ArrowLeft /></el-icon>
        <span>返回首页</span>
      </button>
      <div class="header-title">
        <strong>信达通 · 性能看板</strong>
        <span class="mono">XDT-Algo · {{ runtimeStats.cityNetworks.length }} networks · {{ algorithmCatalog.length }} algorithms</span>
      </div>
      <div class="header-meta mono">
        {{ buildDate }} · build 20260418
      </div>
    </header>

    <div class="admin-layout">
      <!-- 侧栏 -->
      <aside class="sidebar">
        <nav class="side-menu">
          <button
            v-for="item in menu"
            :key="item.key"
            :class="['menu-item', { active: activeMenu === item.key }]"
            @click="activeMenu = item.key"
          >
            <el-icon><component :is="item.icon" /></el-icon>
            <span>{{ item.label }}</span>
          </button>
        </nav>
      </aside>

      <!-- 主内容 -->
      <main class="main-content">
        <!-- 仪表板 -->
        <section v-if="activeMenu === 'dashboard'" class="pane">
          <!-- 4 stat cards -->
          <div class="stats-grid">
            <div class="stat-card">
              <div class="stat-label mono">训练 EPISODES</div>
              <div class="stat-value mono">80,000</div>
              <div class="stat-cap">{{ runtimeStats.trainOdPairs }} OD pairs · d̃ = {{ runtimeStats.embedDim }}</div>
            </div>
            <div class="stat-card ours">
              <div class="stat-label mono">平均 SOTA 概率</div>
              <div class="stat-value mono">0.78</div>
              <div class="stat-cap">成都主城高峰 · vs LET 0.52</div>
            </div>
            <div class="stat-card">
              <div class="stat-label mono">平均决策耗时</div>
              <div class="stat-value mono">45<span class="unit">ms</span></div>
              <div class="stat-cap">vs DOT 8.3 s · −180×</div>
            </div>
            <div class="stat-card">
              <div class="stat-label mono">模型状态</div>
              <div class="stat-value status">
                <i class="dot" :class="{ online: modelLoaded }"></i>
                <span class="mono">{{ modelLoaded ? 'LOADED' : 'DEGRADED' }}</span>
              </div>
              <div class="stat-cap mono">xdt-1.0.0 · /api/health {{ modelLoaded ? '200 OK' : 'FALLBACK' }}</div>
            </div>
          </div>

          <!-- 双图 -->
          <div class="chart-row">
            <div class="chart-panel">
              <div class="panel-head">
                <strong>SOTA 概率对比</strong>
                <span class="mono">成都主城 · 工作日高峰 · T = 1.0 × tLET</span>
              </div>
              <v-chart class="chart" :option="sotaChartOption" autoresize />
            </div>

            <div class="chart-panel">
              <div class="panel-head">
                <strong>训练曲线</strong>
                <span class="mono">信达通 · CTD · PQL</span>
              </div>
              <v-chart class="chart" :option="trainingChartOption" autoresize />
            </div>
          </div>

          <!-- 场景矩阵 -->
          <div class="matrix-panel">
            <div class="panel-head">
              <strong>城市 × 时段性能矩阵</strong>
              <span class="mono">信达通 vs LET · P(SOTA)</span>
            </div>
            <table class="matrix-table">
              <thead>
                <tr>
                  <th>城市</th>
                  <th>时段</th>
                  <th class="mono">信达通</th>
                  <th class="mono">LET</th>
                  <th class="mono">Δ pp</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="row in scenarioMatrix" :key="`${row.city}-${row.period}`">
                  <td>{{ row.city }}</td>
                  <td>{{ row.period }}</td>
                  <td class="mono ours-text">{{ row.xdt.toFixed(2) }}</td>
                  <td class="mono">{{ row.let.toFixed(2) }}</td>
                  <td class="mono delta">+{{ Math.round((row.xdt - row.let) * 100) }}</td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <!-- 数据统计 -->
        <section v-if="activeMenu === 'statistics'" class="pane">
          <div class="chart-panel">
            <div class="panel-head">
              <strong>消融实验 · 各模块对 SOTA 概率的贡献</strong>
              <span class="mono">成都主城高峰</span>
            </div>
            <v-chart class="chart tall" :option="ablationChartOption" autoresize />
          </div>

          <div class="chart-panel">
            <div class="panel-head">
              <strong>决策耗时对比</strong>
              <span class="mono">log scale · ms</span>
            </div>
            <v-chart class="chart tall" :option="decisionChartOption" autoresize />
            <p class="panel-note mono">
              信达通、PQL、CTD 均为亚秒级；DOT / OS-MIP / FMA 因卷积积分或 MILP 求解需要数秒到数十秒。
            </p>
          </div>
        </section>

        <!-- 训练 OD 集 -->
        <section v-if="activeMenu === 'odset'" class="pane">
          <div class="chart-panel">
            <div class="panel-head">
              <strong>训练 OD 集</strong>
              <span class="mono">
                {{ odTrainedCount }} Trained · {{ odHeldCount }} Held-out · {{ odFailedCount }} Failed
              </span>
            </div>
            <el-table :data="trainingOdSet" style="width: 100%" size="small">
              <el-table-column prop="id" label="OD ID" width="110">
                <template #default="s">
                  <span class="mono">{{ s.row.id }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="origin" label="Origin" width="110">
                <template #default="s">
                  <span class="mono">{{ s.row.origin }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="destination" label="Destination" width="130">
                <template #default="s">
                  <span class="mono">{{ s.row.destination }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="budgetMin" label="Budget (min)" width="140">
                <template #default="s">
                  <span class="mono">{{ s.row.budgetMin }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="sotaProb" label="SOTA Prob" width="140">
                <template #default="s">
                  <span class="mono" :class="{ 'ours-text': s.row.sotaProb >= 0.75 }">{{ s.row.sotaProb.toFixed(2) }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="status" label="Status">
                <template #default="s">
                  <span
                    class="status-pill mono"
                    :class="`status-${s.row.status.toLowerCase().replace('-', '')}`"
                  >{{ s.row.status }}</span>
                </template>
              </el-table-column>
            </el-table>
          </div>
        </section>

        <!-- 系统设置 · 算法超参 -->
        <section v-if="activeMenu === 'settings'" class="pane">
          <div class="chart-panel">
            <div class="panel-head">
              <strong>算法超参</strong>
              <span class="mono">training hyperparameters</span>
            </div>
            <el-form :model="hyperParams" label-width="180px" class="hyper-form">
              <el-form-item label="图嵌入维度 d̃">
                <el-input-number v-model="hyperParams.embedDim" :min="8" :max="128" :step="8" />
              </el-form-item>
              <el-form-item label="学习率 α">
                <el-input-number v-model="hyperParams.lr" :min="0.00001" :max="0.1" :step="0.0001" />
              </el-form-item>
              <el-form-item label="预采集轨迹 M">
                <el-input-number v-model="hyperParams.bufferSize" :min="10" :max="1000" :step="10" />
              </el-form-item>
              <el-form-item label="最大训练 episodes">
                <el-input-number v-model="hyperParams.maxEpisodes" :min="1000" :max="500000" :step="1000" />
              </el-form-item>
              <el-form-item label="加权重要性采样">
                <el-switch v-model="hyperParams.wis" />
              </el-form-item>
              <el-form-item label="控制变量">
                <el-switch v-model="hyperParams.cv" />
              </el-form-item>
              <el-form-item label="城市网络">
                <el-select v-model="hyperParams.city">
                  <el-option label="成都主城" value="chengdu" />
                  <el-option label="北京主城" value="beijing" />
                  <el-option label="Anaheim" value="anaheim" />
                  <el-option label="Sioux Falls" value="sfn" />
                </el-select>
              </el-form-item>
              <el-form-item label="交通时段">
                <el-select v-model="hyperParams.period">
                  <el-option label="工作日高峰" value="weekday-peak" />
                  <el-option label="工作日非高峰" value="weekday-off" />
                  <el-option label="周末高峰" value="weekend-peak" />
                  <el-option label="周末非高峰" value="weekend-off" />
                </el-select>
              </el-form-item>
              <el-form-item>
                <button class="submit-btn" @click.prevent="submitTraining">开始训练</button>
              </el-form-item>
            </el-form>
          </div>
        </section>
      </main>
    </div>
  </div>
</template>

<script>
import {
  ArrowLeft,
  Monitor,
  TrendCharts,
  DataLine,
  Setting
} from '@element-plus/icons-vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart, BarChart } from 'echarts/charts'
import {
  TooltipComponent,
  LegendComponent,
  GridComponent
} from 'echarts/components'
import VChart from 'vue-echarts'
import { mapActions, mapState } from 'vuex'
import {
  algorithmCatalog,
  sotaScore,
  decisionTimeMs,
  trainingCurve,
  ablation,
  scenarioMatrix,
  runtimeStats,
  trainingOdSet
} from '@/data/algorithm'

use([CanvasRenderer, LineChart, BarChart, TooltipComponent, LegendComponent, GridComponent])

export default {
  name: 'Admin',
  components: {
    ArrowLeft,
    Monitor,
    TrendCharts,
    DataLine,
    Setting,
    VChart
  },
  data() {
    return {
      activeMenu: 'dashboard',
      algorithmCatalog,
      runtimeStats,
      sotaScore,
      decisionTimeMs,
      trainingCurve,
      ablation,
      scenarioMatrix,
      trainingOdSet,
      menu: [
        { key: 'dashboard',  label: '仪表板',     icon: 'Monitor' },
        { key: 'statistics', label: '数据统计',   icon: 'TrendCharts' },
        { key: 'odset',      label: '训练 OD 集', icon: 'DataLine' },
        { key: 'settings',   label: '系统设置',   icon: 'Setting' }
      ],
      hyperParams: {
        embedDim: 32,
        lr: 0.001,
        bufferSize: 100,
        maxEpisodes: 80000,
        wis: true,
        cv: true,
        city: 'chengdu',
        period: 'weekday-peak'
      }
    }
  },
  computed: {
    ...mapState(['modelStatus']),
    modelLoaded() {
      return !!this.modelStatus?.ml_service?.model_loaded
    },
    buildDate() {
      const d = new Date()
      const y = d.getFullYear()
      const m = String(d.getMonth() + 1).padStart(2, '0')
      const day = String(d.getDate()).padStart(2, '0')
      return `${y}-${m}-${day}`
    },
    odTrainedCount() {
      return this.trainingOdSet.filter((r) => r.status === 'Trained').length
    },
    odHeldCount() {
      return this.trainingOdSet.filter((r) => r.status === 'Held-out').length
    },
    odFailedCount() {
      return this.trainingOdSet.filter((r) => r.status === 'Failed').length
    },
    sotaChartOption() {
      const sorted = [...this.sotaScore].sort((a, b) => a.prob - b.prob)
      return {
        grid: { left: 80, right: 60, top: 8, bottom: 16 },
        xAxis: {
          type: 'value',
          min: 0,
          max: 1,
          axisLine: { lineStyle: { color: '#D4C9BC' } },
          axisLabel: { color: '#78716C', fontFamily: 'JetBrains Mono', fontSize: 11, formatter: (v) => v.toFixed(1) },
          splitLine: { lineStyle: { color: '#E8E2D9', type: 'dashed' } }
        },
        yAxis: {
          type: 'category',
          data: sorted.map((d) => d.algo === 'XDT' ? '信达通' : d.algo),
          axisLine: { lineStyle: { color: '#D4C9BC' } },
          axisTick: { show: false },
          axisLabel: { color: '#1C1917', fontWeight: 600, fontSize: 12 }
        },
        tooltip: {
          trigger: 'item',
          backgroundColor: '#1C1917',
          borderColor: '#1C1917',
          textStyle: { color: '#fff' },
          formatter: (p) => `${p.name} · P=${p.value.toFixed(2)}`
        },
        series: [{
          type: 'bar',
          data: sorted.map((d) => ({
            value: d.prob,
            itemStyle: { color: d.algo === 'XDT' ? '#10b981' : '#D4C9BC', borderRadius: [0, 4, 4, 0] }
          })),
          barWidth: 16,
          label: {
            show: true, position: 'right',
            color: '#1C1917', fontFamily: 'JetBrains Mono', fontSize: 11, fontWeight: 600,
            formatter: (p) => p.value.toFixed(2)
          }
        }]
      }
    },
    trainingChartOption() {
      return {
        grid: { left: 56, right: 20, top: 40, bottom: 40 },
        legend: {
          top: 8,
          textStyle: { color: '#78716C', fontSize: 11, fontFamily: 'DM Sans' },
          icon: 'circle',
          itemWidth: 8,
          itemHeight: 8,
          data: ['信达通', 'CTD', 'PQL']
        },
        xAxis: {
          type: 'value',
          name: 'episode × 100',
          nameTextStyle: { color: '#A8A29E', fontSize: 10, fontFamily: 'JetBrains Mono' },
          nameGap: 20,
          nameLocation: 'middle',
          axisLine: { lineStyle: { color: '#D4C9BC' } },
          axisLabel: { color: '#78716C', fontFamily: 'JetBrains Mono', fontSize: 10 },
          splitLine: { lineStyle: { color: '#E8E2D9', type: 'dashed' } }
        },
        yAxis: {
          type: 'value',
          min: 0,
          max: 1,
          axisLine: { lineStyle: { color: '#D4C9BC' } },
          axisLabel: { color: '#78716C', fontFamily: 'JetBrains Mono', fontSize: 10, formatter: (v) => v.toFixed(1) },
          splitLine: { lineStyle: { color: '#E8E2D9', type: 'dashed' } }
        },
        tooltip: {
          trigger: 'axis',
          backgroundColor: '#1C1917',
          borderColor: '#1C1917',
          textStyle: { color: '#fff', fontFamily: 'DM Sans' }
        },
        series: [
          {
            name: '信达通',
            type: 'line',
            smooth: true,
            symbol: 'circle',
            symbolSize: 6,
            lineStyle: { color: '#10b981', width: 3 },
            itemStyle: { color: '#10b981' },
            areaStyle: { color: 'rgba(16, 185, 129, 0.08)' },
            data: this.trainingCurve.map((p) => [p.ep, p.xdt])
          },
          {
            name: 'CTD',
            type: 'line',
            smooth: true,
            symbol: 'circle',
            symbolSize: 5,
            lineStyle: { color: '#06b6d4', width: 2 },
            itemStyle: { color: '#06b6d4' },
            data: this.trainingCurve.map((p) => [p.ep, p.ctd])
          },
          {
            name: 'PQL',
            type: 'line',
            smooth: true,
            symbol: 'circle',
            symbolSize: 5,
            lineStyle: { color: '#ec4899', width: 2 },
            itemStyle: { color: '#ec4899' },
            data: this.trainingCurve.map((p) => [p.ep, p.pql])
          }
        ]
      }
    },
    ablationChartOption() {
      return {
        grid: { left: 200, right: 60, top: 16, bottom: 16 },
        xAxis: {
          type: 'value',
          min: 0,
          max: 1,
          axisLine: { lineStyle: { color: '#D4C9BC' } },
          axisLabel: { color: '#78716C', fontFamily: 'JetBrains Mono', fontSize: 11, formatter: (v) => v.toFixed(1) },
          splitLine: { lineStyle: { color: '#E8E2D9', type: 'dashed' } }
        },
        yAxis: {
          type: 'category',
          data: this.ablation.map((d) => d.variant),
          axisLine: { lineStyle: { color: '#D4C9BC' } },
          axisTick: { show: false },
          axisLabel: { color: '#1C1917', fontSize: 12, fontWeight: 500 }
        },
        tooltip: {
          trigger: 'item',
          backgroundColor: '#1C1917',
          borderColor: '#1C1917',
          textStyle: { color: '#fff' },
          formatter: (p) => `${p.name} · P=${p.value.toFixed(2)}`
        },
        series: [{
          type: 'bar',
          data: this.ablation.map((d, i) => {
            const isLast = i === this.ablation.length - 1
            const shades = ['#a7f3d0', '#86efac', '#6ee7b7', '#34d399', '#10b981']
            return {
              value: d.prob,
              itemStyle: { color: isLast ? '#10b981' : shades[i], borderRadius: [0, 4, 4, 0] }
            }
          }),
          barWidth: 20,
          label: {
            show: true, position: 'right',
            color: '#1C1917', fontFamily: 'JetBrains Mono', fontSize: 11, fontWeight: 600,
            formatter: (p) => p.value.toFixed(2)
          }
        }]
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
          axisLine: { lineStyle: { color: '#D4C9BC' } },
          axisLabel: { color: '#78716C', fontFamily: 'JetBrains Mono', fontSize: 11 },
          splitLine: { lineStyle: { color: '#E8E2D9', type: 'dashed' } }
        },
        yAxis: {
          type: 'category',
          data: sorted.map((d) => d.algo === 'XDT' ? '信达通' : d.algo),
          axisLine: { lineStyle: { color: '#D4C9BC' } },
          axisTick: { show: false },
          axisLabel: { color: '#1C1917', fontWeight: 600, fontSize: 12 }
        },
        tooltip: {
          trigger: 'item',
          backgroundColor: '#1C1917',
          borderColor: '#1C1917',
          textStyle: { color: '#fff' },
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
          barWidth: 16,
          label: {
            show: true, position: 'right',
            color: '#1C1917', fontFamily: 'JetBrains Mono', fontSize: 11, fontWeight: 600,
            formatter: (p) => (p.value >= 1000 ? `${(p.value / 1000).toFixed(1)} s` : `${p.value} ms`)
          }
        }]
      }
    }
  },
  mounted() {
    this.fetchModelStatus && this.fetchModelStatus()
  },
  methods: {
    ...mapActions(['fetchModelStatus']),
    goHome() {
      this.$router.push('/')
    },
    submitTraining() {
      this.$message.success('训练任务已提交（demo）')
    }
  }
}
</script>

<style scoped lang="scss">
.admin {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background: var(--bg-soft);
}

/* —— 顶栏 —— */
.admin-header {
  height: 64px;
  display: grid;
  grid-template-columns: 160px 1fr auto;
  align-items: center;
  gap: 24px;
  padding: 0 28px;
  background: var(--bg-base);
  border-bottom: 1px solid var(--rule);
}

.back-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  height: 34px;
  padding: 0 12px;
  border: 0;
  background: transparent;
  color: var(--ink-500);
  font-size: 13px;
  cursor: pointer;
  border-radius: var(--r-md);
  transition: all 0.15s;

  &:hover {
    background: var(--bg-soft);
    color: var(--ink-900);
  }
}

.header-title {
  strong {
    font-family: var(--font-display);
    font-style: italic;
    font-size: 20px;
    font-weight: 400;
    letter-spacing: -0.01em;
  }

  span {
    display: block;
    margin-top: 2px;
    font-size: 11px;
    color: var(--ink-300);
    font-family: var(--font-mono);
    letter-spacing: 0.04em;
  }
}

.header-meta {
  font-size: 12px;
  color: var(--ink-500);
}

/* —— 主布局 —— */
.admin-layout {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.sidebar {
  width: 220px;
  background: var(--bg-card);
  border-right: 1px solid var(--rule);
  padding: 16px 0;
}

.side-menu {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.menu-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 24px;
  border: 0;
  background: transparent;
  color: var(--ink-500);
  font-size: 14px;
  cursor: pointer;
  text-align: left;
  position: relative;
  transition: all 0.15s;

  :deep(.el-icon) {
    font-size: 16px;
  }

  &:hover {
    color: var(--ink-900);
    background: var(--bg-soft);
  }

  &.active {
    color: var(--ours-deep);
    font-weight: 600;
    background: var(--ours-tint);

    &::before {
      content: '';
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 3px;
      background: var(--ours);
    }
  }
}

.main-content {
  flex: 1;
  padding: 24px;
  overflow-y: auto;
}

.pane {
  display: flex;
  flex-direction: column;
  gap: 20px;
  max-width: 1400px;
}

/* —— stat cards —— */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.stat-card {
  background: var(--bg-card);
  border: 1px solid var(--rule);
  border-radius: var(--r-md);
  padding: 20px 22px;
  box-shadow: var(--shadow-card);

  .stat-label {
    font-size: 11px;
    color: var(--ink-500);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-weight: 600;
    margin-bottom: 12px;
  }

  .stat-value {
    font-size: 40px;
    font-weight: 600;
    line-height: 1;
    color: var(--ink-900);
    margin-bottom: 10px;

    .unit {
      margin-left: 4px;
      font-size: 14px;
      font-weight: 500;
      color: var(--ink-500);
    }

    &.status {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 22px;

      .dot {
        width: 10px;
        height: 10px;
        border-radius: 999px;
        background: var(--ink-300);

        &.online {
          background: var(--ours);
          box-shadow: 0 0 0 4px var(--ours-tint);
          animation: pulse 1.6s ease-in-out infinite;
        }
      }
    }
  }

  .stat-cap {
    font-size: 11px;
    color: var(--ink-500);
  }

  &.ours {
    background: var(--ours-tint);
    border-color: var(--ours-soft);

    .stat-value {
      color: var(--ours-deep);
    }

    .stat-label, .stat-cap {
      color: var(--ours-deep);
    }
  }
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

/* —— 图表面板 —— */
.chart-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.chart-panel {
  background: var(--bg-card);
  border: 1px solid var(--rule);
  border-radius: var(--r-md);
  padding: 20px 22px;
  box-shadow: var(--shadow-card);
}

.panel-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--rule);
  margin-bottom: 14px;

  strong {
    font-size: 15px;
    font-weight: 600;
  }

  span {
    font-size: 11px;
    color: var(--ink-500);
  }
}

.chart {
  height: 280px;
  width: 100%;

  &.tall {
    height: 380px;
  }
}

.panel-note {
  margin-top: 12px;
  font-size: 11px;
  color: var(--ink-500);
  line-height: 1.6;
}

/* —— 场景矩阵表 —— */
.matrix-panel {
  background: var(--bg-card);
  border: 1px solid var(--rule);
  border-radius: var(--r-md);
  padding: 20px 22px;
  box-shadow: var(--shadow-card);
}

.matrix-table {
  width: 100%;
  border-collapse: collapse;

  th, td {
    padding: 10px 14px;
    text-align: left;
    font-size: 13px;
    border-bottom: 1px solid var(--rule);
  }

  th {
    font-size: 11px;
    color: var(--ink-500);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-weight: 600;
    background: var(--bg-soft);
  }

  td {
    color: var(--ink-700);
  }

  td.mono {
    text-align: right;
  }

  .ours-text {
    color: var(--ours-deep);
    font-weight: 600;
  }

  .delta {
    color: var(--ours-deep);
    font-weight: 600;
  }

  tr:last-child td {
    border-bottom: 0;
  }
}

/* —— 状态小徽标 —— */
.status-pill {
  display: inline-flex;
  align-items: center;
  height: 22px;
  padding: 0 10px;
  border-radius: 999px;
  font-size: 11px;
  font-weight: 600;

  &.status-trained {
    background: var(--ours-tint);
    color: var(--ours-deep);
    border: 1px solid var(--ours-soft);
  }

  &.status-heldout {
    background: var(--bg-tint);
    color: var(--ink-700);
    border: 1px solid var(--rule);
  }

  &.status-failed {
    background: #fef3c7;
    color: #92400e;
    border: 1px solid #fde68a;
  }
}

.ours-text {
  color: var(--ours-deep);
  font-weight: 600;
}

/* —— 表单 —— */
.hyper-form {
  max-width: 640px;
  margin-top: 8px;

  :deep(.el-form-item__label) {
    color: var(--ink-500);
    font-size: 12px;
    font-weight: 500;
  }

  :deep(.el-input-number),
  :deep(.el-select) {
    width: 240px;
  }
}

.submit-btn {
  height: 40px;
  padding: 0 28px;
  border: 0;
  border-radius: var(--r-md);
  background: var(--ours);
  color: #fff;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.15s;

  &:hover {
    background: var(--ours-deep);
  }
}

@media (max-width: 1180px) {
  .stats-grid { grid-template-columns: 1fr 1fr; }
  .chart-row { grid-template-columns: 1fr; }
}

@media (max-width: 768px) {
  .admin-layout { flex-direction: column; }
  .sidebar {
    width: 100%;
    border-right: 0;
    border-bottom: 1px solid var(--rule);
    padding: 8px 0;
  }
  .side-menu {
    flex-direction: row;
    overflow-x: auto;
    padding: 0 16px;

    .menu-item {
      padding: 8px 14px;
      white-space: nowrap;

      &.active::before {
        left: 8px;
        right: 8px;
        top: auto;
        bottom: 0;
        width: auto;
        height: 2px;
      }
    }
  }
  .stats-grid { grid-template-columns: 1fr 1fr; }
  .admin-header {
    grid-template-columns: auto 1fr;
    padding: 12px 16px;
    height: auto;

    .header-meta { display: none; }
  }
}
</style>
