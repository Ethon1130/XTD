<template>
  <div class="admin">
    <!-- 导航栏 -->
    <el-header class="header" role="banner">
      <div class="header-content">
        <div class="logo">
          <el-button @click="goHome" text aria-label="返回首页">
            <el-icon><ArrowLeft /></el-icon>
            返回首页
          </el-button>
        </div>
        <h1>管理后台</h1>
        <div class="user-info" role="complementary" aria-label="用户信息">
          <el-avatar :size="32" icon="UserFilled" aria-hidden="true" />
          <span>管理员</span>
        </div>
      </div>
    </el-header>

    <div class="admin-layout">
      <!-- 侧边栏 -->
      <aside class="sidebar" role="complementary" aria-label="管理菜单">
        <nav role="navigation" aria-label="后台导航">
          <el-menu
            :default-active="activeMenu"
            class="sidebar-menu"
            @select="handleMenuSelect"
          >
            <el-menu-item index="dashboard">
              <el-icon><Monitor /></el-icon>
              <span>仪表板</span>
            </el-menu-item>
            <el-menu-item index="statistics">
              <el-icon><TrendCharts /></el-icon>
              <span>数据统计</span>
            </el-menu-item>
            <el-menu-item index="users">
              <el-icon><User /></el-icon>
              <span>用户管理</span>
            </el-menu-item>
            <el-menu-item index="system">
              <el-icon><Setting /></el-icon>
              <span>系统设置</span>
            </el-menu-item>
          </el-menu>
        </nav>
      </aside>

      <!-- 主内容区 -->
      <main class="main-content" role="main" aria-label="管理后台主内容">
        <!-- 仪表板 -->
        <div v-if="activeMenu === 'dashboard'" class="dashboard">
          <!-- 欢迎信息 -->
          <el-card class="welcome-card">
            <div class="welcome-content">
              <h1>欢迎回来, 管理员</h1>
              <p>{{ serviceStatusText }}</p>
            </div>
            <div class="welcome-status">
              <el-tag :type="modelLoaded ? 'success' : 'warning'" size="large">
                <el-icon><CircleCheck /></el-icon>
                {{ modelLoaded ? '正常' : '降级' }}
              </el-tag>
            </div>
          </el-card>

          <!-- 统计卡片 -->
          <div class="stats-grid">
            <el-card class="stat-card">
              <div class="stat-content">
                <div class="stat-icon success">
                  <el-icon><CircleCheck /></el-icon>
                </div>
                <div class="stat-info">
                  <div class="stat-value">{{ dashboardData?.tasks?.completed || 156 }}</div>
                  <div class="stat-label">已完成任务</div>
                </div>
              </div>
            </el-card>

            <el-card class="stat-card">
              <div class="stat-content">
                <div class="stat-number">12,450</div>
                <div class="stat-label">总用户数</div>
              </div>
            </el-card>

            <el-card class="stat-card">
              <div class="stat-content">
                <div class="stat-percentage">94.5%</div>
                <div class="stat-label">系统可用性</div>
              </div>
            </el-card>

            <el-card class="stat-card">
              <div class="stat-content">
                <div class="stat-info">
                  <div class="stat-value">{{ modelLoaded ? '已加载' : '未加载' }}</div>
                  <div class="stat-label">模型状态</div>
                </div>
              </div>
            </el-card>
          </div>

          <!-- 城市数据 -->
          <div class="city-data-section">
            <h3>城市运行数据</h3>
            <div class="city-grid">
              <el-card v-for="city in cities" :key="city.name" class="city-card">
                <div class="city-header">
                  <h4>{{ city.name }}</h4>
                  <el-tag :type="city.statusType">{{ city.status }}</el-tag>
                </div>
                <div class="city-metrics">
                  <div class="metric">
                    <span class="metric-label">可用性</span>
                    <div class="metric-value">{{ city.availability }}%</div>
                  </div>
                  <div class="metric">
                    <span class="metric-label">任务量</span>
                    <div class="metric-value">{{ city.tasks }}</div>
                  </div>
                  <div class="metric">
                    <span class="metric-label">交通流量</span>
                    <div class="metric-value">{{ city.trafficVolume }}</div>
                  </div>
                </div>
              </el-card>
            </div>
          </div>

          <!-- 实时图表 -->
          <el-card class="chart-card">
            <template #header>
              <div class="chart-header">
                <h3>实时路况与SOTA效率追踪 (北京)</h3>
                <el-button-group>
                  <el-button size="small">今日</el-button>
                  <el-button size="small">本周</el-button>
                  <el-button size="small">本月</el-button>
                </el-button-group>
              </div>
            </template>
            <div class="chart-container">
              <v-chart class="chart" :option="trafficChartOption" />
            </div>
          </el-card>
        </div>

        <!-- 数据统计 -->
        <div v-if="activeMenu === 'statistics'" class="statistics">
          <el-card class="chart-card">
            <template #header>
              <h3>交通趋势分析</h3>
            </template>
            <div class="chart-container">
              <v-chart class="chart" :option="trendChartOption" />
            </div>
          </el-card>

          <div class="stats-row">
            <el-card class="stats-card">
              <template #header>
                <h3>路径效率统计</h3>
              </template>
              <div class="efficiency-stats">
                <div class="efficiency-item">
                  <span class="label">平均时间</span>
                  <span class="value">{{ statistics?.route_efficiency?.average_time || 25.5 }}分钟</span>
                </div>
                <div class="efficiency-item">
                  <span class="label">平均距离</span>
                  <span class="value">{{ statistics?.route_efficiency?.average_distance || 12.3 }}km</span>
                </div>
                <div class="efficiency-item">
                  <span class="label">成功率</span>
                  <span class="value">{{ statistics?.route_efficiency?.success_rate || 94.2 }}%</span>
                </div>
              </div>
            </el-card>

            <el-card class="stats-card">
              <template #header>
                <h3>用户活跃度</h3>
              </template>
              <div class="activity-stats">
                <div class="activity-item">
                  <span class="label">活跃用户</span>
                  <span class="value">{{ statistics?.user_activity?.active_users || 1250 }}</span>
                </div>
                <div class="activity-item">
                  <span class="label">日请求量</span>
                  <span class="value">{{ statistics?.user_activity?.daily_requests || 3400 }}</span>
                </div>
                <div class="activity-item">
                  <span class="label">高峰时段</span>
                  <span class="value">{{ statistics?.user_activity?.peak_hours?.join(', ') || '08:00, 18:00' }}</span>
                </div>
              </div>
            </el-card>
          </div>
        </div>

        <!-- 用户管理 -->
        <div v-if="activeMenu === 'users'" class="users">
          <el-card>
            <template #header>
              <div class="card-header">
                <h3>用户管理</h3>
                <el-button type="primary">
                  <el-icon><Plus /></el-icon>
                  添加用户
                </el-button>
              </div>
            </template>
            <el-table :data="users" style="width: 100%">
              <el-table-column prop="id" label="ID" width="80" />
              <el-table-column prop="name" label="用户名" />
              <el-table-column prop="email" label="邮箱" />
              <el-table-column prop="role" label="角色" />
              <el-table-column prop="status" label="状态">
                <template #default="scope">
                  <el-tag :type="scope.row.status === 'active' ? 'success' : 'danger'">
                    {{ scope.row.status === 'active' ? '活跃' : '禁用' }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column label="操作">
                <template #default="scope">
                  <el-button size="small" @click="editUser(scope.row)">编辑</el-button>
                  <el-button size="small" type="danger" @click="deleteUser(scope.row)">删除</el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-card>
        </div>

        <!-- 系统设置 -->
        <div v-if="activeMenu === 'system'" class="system">
          <el-card>
            <template #header>
              <h3>系统设置</h3>
            </template>
            <el-form :model="systemSettings" label-width="120px">
              <el-form-item label="系统名称">
                <el-input v-model="systemSettings.systemName" />
              </el-form-item>
              <el-form-item label="地图API密钥">
                <el-input v-model="systemSettings.mapboxToken" type="password" />
              </el-form-item>
              <el-form-item label="数据更新间隔">
                <el-input-number v-model="systemSettings.updateInterval" :min="1" :max="60" />
                <span style="margin-left: 8px;">分钟</span>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="saveSettings">保存设置</el-button>
              </el-form-item>
            </el-form>
          </el-card>
        </div>
      </main>
    </div>
  </div>
</template>

<script>
import { 
  ArrowLeft, 
  Monitor, 
  TrendCharts, 
  User, 
  Setting, 
  CircleCheck,
  Plus
} from '@element-plus/icons-vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart, BarChart } from 'echarts/charts'
import {
  TitleComponent,
  TooltipComponent,
  LegendComponent,
  GridComponent
} from 'echarts/components'
import VChart from 'vue-echarts'
import { mapState, mapActions } from 'vuex'

use([
  CanvasRenderer,
  LineChart,
  BarChart,
  TitleComponent,
  TooltipComponent,
  LegendComponent,
  GridComponent
])

export default {
  name: 'Admin',
  components: {
    ArrowLeft,
    Monitor,
    TrendCharts,
    User,
    Setting,
    CircleCheck,
    Plus,
    VChart
  },
  data() {
    return {
      activeMenu: 'dashboard',
      cities: [
        {
          name: '北京',
          status: '正常',
          statusType: 'success',
          availability: 92,
          tasks: 156,
          trafficVolume: 1250
        },
        {
          name: '成都',
          status: '正常',
          statusType: 'success',
          availability: 88,
          tasks: 98,
          trafficVolume: 980
        },
        {
          name: '上海',
          status: '正常',
          statusType: 'success',
          availability: 95,
          tasks: 203,
          trafficVolume: 1450
        },
        {
          name: '广州',
          status: '正常',
          statusType: 'success',
          availability: 90,
          tasks: 167,
          trafficVolume: 1100
        }
      ],
      users: [
        { id: 1, name: '张三', email: 'zhangsan@example.com', role: '用户', status: 'active' },
        { id: 2, name: '李四', email: 'lisi@example.com', role: '管理员', status: 'active' },
        { id: 3, name: '王五', email: 'wangwu@example.com', role: '用户', status: 'inactive' }
      ],
      systemSettings: {
        systemName: '信大通智能导航系统',
        mapboxToken: '',
        updateInterval: 5
      }
    }
  },
  computed: {
    ...mapState(['dashboardData', 'statistics', 'loading', 'modelStatus']),
    modelLoaded() {
      return !!this.modelStatus?.ml_service?.model_loaded
    },
    serviceStatusText() {
      if (!this.modelStatus) return '系统运行正常，正在获取模型状态'
      if (this.modelStatus?.ml_service?.reachable) return '系统运行正常，模型服务在线'
      return '系统运行降级，模型服务暂不可达，已启用后端降级策略'
    },
    
    trafficChartOption() {
      return {
        title: {
          text: '实时路况监控',
          left: 'center',
          textStyle: { color: '#f0f4ff', fontWeight: '600' }
        },
        tooltip: {
          trigger: 'axis',
          backgroundColor: 'rgba(8, 12, 32, 0.95)',
          borderColor: 'rgba(80, 120, 255, 0.3)',
          textStyle: { color: '#f0f4ff' }
        },
        legend: {
          data: ['交通流量', '平均速度'],
          bottom: 0,
          textStyle: { color: '#8a9cc8' }
        },
        xAxis: {
          type: 'category',
          data: ['00:00', '04:00', '08:00', '12:00', '16:00', '20:00', '24:00'],
          axisLine: { lineStyle: { color: 'rgba(80, 120, 255, 0.2)' } },
          axisLabel: { color: '#8a9cc8' }
        },
        yAxis: [
          {
            type: 'value',
            name: '交通流量',
            position: 'left',
            nameTextStyle: { color: '#8a9cc8' },
            axisLine: { lineStyle: { color: 'rgba(80, 120, 255, 0.2)' } },
            axisLabel: { color: '#8a9cc8' },
            splitLine: { lineStyle: { color: 'rgba(80, 120, 255, 0.08)' } }
          },
          {
            type: 'value',
            name: '平均速度(km/h)',
            position: 'right',
            nameTextStyle: { color: '#8a9cc8' },
            axisLine: { lineStyle: { color: 'rgba(80, 120, 255, 0.2)' } },
            axisLabel: { color: '#8a9cc8' },
            splitLine: { show: false }
          }
        ],
        series: [
          {
            name: '交通流量',
            type: 'line',
            data: [120, 80, 450, 380, 520, 480, 200],
            smooth: true,
            lineStyle: { color: '#00e5ff', width: 3 },
            itemStyle: { color: '#00e5ff' },
            areaStyle: { color: { type: 'linear', x: 0, y: 0, x2: 0, y2: 1, colorStops: [{ offset: 0, color: 'rgba(59, 130, 246, 0.3)' }, { offset: 1, color: 'rgba(59, 130, 246, 0)' }] } }
          },
          {
            name: '平均速度',
            type: 'line',
            yAxisIndex: 1,
            data: [65, 75, 35, 45, 30, 35, 60],
            smooth: true,
            lineStyle: { color: '#7c5cff', width: 3 },
            itemStyle: { color: '#7c5cff' },
            areaStyle: { color: { type: 'linear', x: 0, y: 0, x2: 0, y2: 1, colorStops: [{ offset: 0, color: 'rgba(59, 130, 246, 0.2)' }, { offset: 1, color: 'rgba(59, 130, 246, 0)' }] } }
          }
        ]
      }
    },
    
    trendChartOption() {
      return {
        title: {
          text: '交通趋势分析',
          left: 'center',
          textStyle: { color: '#f0f4ff', fontWeight: '600' }
        },
        tooltip: {
          trigger: 'axis',
          backgroundColor: 'rgba(8, 12, 32, 0.95)',
          borderColor: 'rgba(80, 120, 255, 0.3)',
          textStyle: { color: '#f0f4ff' }
        },
        legend: {
          data: ['北京', '成都', '上海', '广州'],
          bottom: 0,
          textStyle: { color: '#8a9cc8' }
        },
        xAxis: {
          type: 'category',
          data: ['周一', '周二', '周三', '周四', '周五', '周六', '周日'],
          axisLine: { lineStyle: { color: 'rgba(80, 120, 255, 0.2)' } },
          axisLabel: { color: '#8a9cc8' }
        },
        yAxis: {
          type: 'value',
          name: '交通流量',
          nameTextStyle: { color: '#8a9cc8' },
          axisLine: { lineStyle: { color: 'rgba(80, 120, 255, 0.2)' } },
          axisLabel: { color: '#8a9cc8' },
          splitLine: { lineStyle: { color: 'rgba(80, 120, 255, 0.08)' } }
        },
        series: [
          {
            name: '北京',
            type: 'bar',
            data: [1200, 1400, 1000, 1600, 1800, 800, 600],
            itemStyle: { color: '#00e5ff', borderRadius: [6, 6, 0, 0] }
          },
          {
            name: '成都',
            type: 'bar',
            data: [900, 1100, 800, 1200, 1400, 600, 500],
            itemStyle: { color: '#7c5cff', borderRadius: [6, 6, 0, 0] }
          },
          {
            name: '上海',
            type: 'bar',
            data: [1400, 1600, 1200, 1800, 2000, 1000, 800],
            itemStyle: { color: '#ff3ec8', borderRadius: [6, 6, 0, 0] }
          },
          {
            name: '广州',
            type: 'bar',
            data: [1000, 1200, 900, 1400, 1600, 800, 700],
            itemStyle: { color: '#00e676', borderRadius: [6, 6, 0, 0] }
          }
        ]
      }
    }
  },
  mounted() {
    this.fetchDashboardData()
    this.fetchStatistics()
    this.fetchModelStatus()
  },
  methods: {
    ...mapActions(['fetchDashboardData', 'fetchStatistics', 'fetchModelStatus']),
    
    goHome() {
      this.$router.push('/')
    },
    
    handleMenuSelect(index) {
      this.activeMenu = index
    },
    
    editUser(user) {
      this.$message.info(`编辑用户: ${user.name}`)
    },
    
    deleteUser(user) {
      this.$confirm(`确定删除用户 ${user.name} 吗?`, '确认删除', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(() => {
        this.$message.success('删除成功')
      }).catch(() => {
        this.$message.info('已取消删除')
      })
    },
    
    saveSettings() {
      this.$message.success('设置保存成功')
    }
  }
}
</script>

<style scoped lang="scss">
.admin {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  padding: 24px;
  gap: 20px;
}

/* ========== 头部 ========== */
.header {
  background: var(--bg-card);
  box-shadow: var(--shadow-ambient);
  padding: 0 16px;
  height: 76px;
  border-radius: var(--radius-xl);
  border: 1px solid var(--border-accent);
  backdrop-filter: blur(16px);
  animation: fadeSlideUp var(--duration-slow) var(--ease-out-quart);
}

.header-content {
  max-width: 100%;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 100%;
  padding: 0 24px;

  h1 {
    margin: 0;
    font-size: 22px;
    font-weight: 700;
    color: var(--brand-primary);
  }
}

.user-info {
  display: flex;
  align-items: center;
  gap: 10px;

  span {
    color: var(--text-secondary);
    font-weight: 500;
  }
}

/* ========== 主布局 ========== */
.admin-layout {
  flex: 1;
  display: flex;
  gap: 20px;
  animation: fadeSlideUp var(--duration-slow) var(--ease-out-quart) 0.1s both;
}

/* ========== 侧边栏 ========== */
.sidebar {
  width: 220px;
  background: var(--bg-card);
  border: 1px solid var(--border-accent);
  border-radius: var(--radius-xl);
  overflow: hidden;
  backdrop-filter: blur(16px);
}

.sidebar-menu {
  border-right: none;
  height: 100%;
  padding: 16px 12px;
  background: transparent;

  :deep(.el-menu-item) {
    border-radius: var(--radius-md);
    margin-bottom: 6px;
    height: 48px;
    line-height: 48px;
    color: var(--text-secondary);
    transition: all var(--duration-normal) var(--ease-out-quart);

    &:hover {
      background: rgba(59, 130, 246, 0.12);
      color: var(--text-primary);
    }

    &:focus-visible {
      outline: 2px solid var(--brand-primary);
      outline-offset: -2px;
    }

    &.is-active {
      background: rgba(59, 130, 246, 0.12);
      color: var(--brand-primary);
      border: 1px solid rgba(59, 130, 246, 0.2);

      .el-icon {
        color: var(--brand-primary);
      }
    }

    .el-icon {
      margin-right: 10px;
      font-size: 18px;
      transition: color var(--duration-fast);
    }
  }
}

/* ========== 主内容区 ========== */
.main-content {
  flex: 1;
  padding: 24px;
  overflow-y: auto;
  background: var(--bg-card);
  border: 1px solid var(--border-accent);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-ambient);
  backdrop-filter: blur(16px);
}

/* ========== 欢迎卡片 ========== */
.welcome-card {
  margin-bottom: 24px;

  :deep(.el-card__body) {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 24px;
  }
}

.welcome-content {
  h1 {
    margin: 0 0 8px 0;
    font-size: 26px;
    font-weight: 700;
    color: var(--text-primary);
  }

  p {
    margin: 0;
    color: var(--text-secondary);
    font-size: 14px;
  }
}

.welcome-status {
  :deep(.el-tag) {
    padding: 10px 18px;
    border-radius: 999px;
    font-weight: 600;
    border: none;
  }
}

/* ========== 统计卡片 ========== */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 20px;
  margin-bottom: 24px;
}

.stat-card {
  :deep(.el-card__body) {
    padding: 24px;
  }
}

.stat-content {
  display: flex;
  align-items: center;
  gap: 18px;
}

.stat-icon {
  width: 64px;
  height: 64px;
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;

  &.success {
    background: rgba(0, 230, 118, 0.15);
    color: var(--brand-success);
  }

  .el-icon {
    font-size: 28px;
  }
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 28px;
  font-weight: 800;
  color: var(--text-primary);
  font-family: 'Syne', sans-serif;
}

.stat-number {
  font-size: 32px;
  font-weight: 800;
  color: var(--brand-primary);
  font-family: 'Syne', sans-serif;
}

.stat-percentage {
  font-size: 32px;
  font-weight: 800;
  color: var(--brand-success);
  font-family: 'Syne', sans-serif;
}

.stat-label {
  font-size: 14px;
  color: var(--text-secondary);
  margin-top: 6px;
  font-weight: 500;
}

/* ========== 城市数据 ========== */
.city-data-section {
  margin-bottom: 24px;

  h3 {
    margin-bottom: 18px;
    font-size: 20px;
    font-weight: 700;
    color: var(--text-primary);
  }
}

.city-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 20px;
}

.city-card {
  :deep(.el-card__body) {
    padding: 22px;
  }

  &:hover {
    transform: translateY(-4px);
  }
}

.city-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;

  h4 {
    margin: 0;
    font-size: 18px;
    font-weight: 700;
    color: var(--text-primary);
  }
}

.city-metrics {
  display: flex;
  flex-direction: column;
  gap: 14px;

  .metric {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 14px;
    background: rgba(8, 12, 32, 0.6);
    border-radius: var(--radius-md);
    border: 1px solid var(--border-subtle);
    transition: all var(--duration-normal);

    &:hover {
      background: rgba(59, 130, 246, 0.08);
      border-color: rgba(59, 130, 246, 0.2);
    }

    .metric-label {
      color: var(--text-secondary);
      font-size: 14px;
      font-weight: 500;
    }

    .metric-value {
      font-weight: 700;
      color: var(--brand-primary);
      font-size: 15px;
    }
  }
}

/* ========== 图表 ========== */
.chart-card {
  margin-bottom: 24px;

  :deep(.el-card__header) {
    padding: 18px 22px;
    border-bottom: 1px solid var(--border-subtle);
  }

  :deep(.el-card__body) {
    padding: 22px;
  }
}

.chart-header {
  display: flex;
  align-items: center;
  justify-content: space-between;

  h3 {
    margin: 0;
    font-size: 18px;
    font-weight: 700;
    color: var(--text-primary);
  }
}

.chart-container {
  height: 400px;
}

.chart {
  height: 100%;
  width: 100%;
}

/* ========== 统计数据 ========== */
.stats-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.stats-card {
  :deep(.el-card__header) {
    padding: 16px 22px;
    border-bottom: 1px solid var(--border-subtle);
  }

  :deep(.el-card__body) {
    padding: 20px;
  }

  h3 {
    margin: 0;
    font-size: 17px;
    font-weight: 700;
    color: var(--text-primary);
  }
}

.efficiency-stats,
.activity-stats {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.efficiency-item,
.activity-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 16px;
  background: rgba(8, 12, 32, 0.6);
  border-radius: var(--radius-md);
  border: 1px solid var(--border-subtle);
  transition: all var(--duration-normal);

  &:hover {
    background: rgba(59, 130, 246, 0.08);
    border-color: rgba(59, 130, 246, 0.2);
    transform: translateX(4px);
  }

  .label {
    color: var(--text-secondary);
    font-weight: 500;
  }

  .value {
    font-weight: 700;
    color: var(--brand-primary);
    font-size: 15px;
  }
}

/* ========== 用户管理 ========== */
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;

  h3 {
    margin: 0;
    font-size: 18px;
    font-weight: 700;
    color: var(--text-primary);
  }
}

:deep(.el-table) {
  --el-table-bg-color: transparent;
  --el-table-tr-bg-color: transparent;
  --el-table-header-bg-color: rgba(8, 12, 32, 0.8);
  --el-table-row-hover-bg-color: rgba(59, 130, 246, 0.08);
  --el-table-border-color: var(--border-subtle);
  --el-table-text-color: var(--text-primary);
  --el-table-header-text-color: var(--text-secondary);
  border-radius: var(--radius-lg);
  overflow: hidden;

  th.el-table__cell {
    font-weight: 600;
    font-size: 13px;
  }

  td.el-table__cell {
    font-size: 14px;
  }

  .el-button {
    border-radius: var(--radius-sm);
  }

  .el-button--small {
    padding: 8px 14px;
  }
}

/* ========== 系统设置 ========== */
.system {
  max-width: 600px;

  :deep(.el-card__header) {
    padding: 18px 22px;
    border-bottom: 1px solid var(--border-subtle);
  }

  :deep(.el-card__body) {
    padding: 24px;
  }

  h3 {
    margin: 0;
    font-size: 18px;
    font-weight: 700;
    color: var(--text-primary);
  }
}

:deep(.el-form-item__label) {
  color: var(--text-secondary);
  font-weight: 500;
}

:deep(.el-input__wrapper) {
  background: rgba(8, 12, 32, 0.8);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  box-shadow: none;
  transition: all var(--duration-fast);

  &:hover {
    border-color: rgba(59, 130, 246, 0.3);
  }

  &.is-focus {
    border-color: var(--brand-secondary);
    box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.15), var(--glow-primary);
  }
}

:deep(.el-input-number) {
  .el-input__wrapper {
    width: 120px;
  }
}

:deep(.el-button--primary) {
  background: var(--brand-secondary);
  border: none;
  box-shadow: 0 4px 16px rgba(59, 130, 246, 0.3);
  font-weight: 600;
  border-radius: var(--radius-md);
  transition: all var(--duration-normal) var(--ease-out-quart);
  color: #ffffff;

  &:hover {
    transform: translateY(-2px);
    filter: brightness(1.1);
    box-shadow: 0 8px 24px rgba(59, 130, 246, 0.4);
  }
}

/* ========== 响应式 ========== */
@media (max-width: 1024px) {
  .stats-row {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .admin {
    padding: 16px;
  }

  .admin-layout {
    flex-direction: column;
  }

  .sidebar {
    width: 100%;
    height: auto;
  }

  .sidebar-menu {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    padding: 12px;

    :deep(.el-menu-item) {
      flex: 1;
      min-width: 100px;
      margin-bottom: 0;
      text-align: center;

      .el-icon {
        margin-right: 6px;
      }
    }
  }

  .main-content {
    padding: 16px;
  }

  .stats-grid {
    grid-template-columns: 1fr;
  }

  .city-grid {
    grid-template-columns: 1fr;
  }

  .welcome-card :deep(.el-card__body) {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }
}
</style>
