<template>
  <div class="home">
    <el-header class="header shell-panel">
      <div class="header-content">
        <div class="logo">
          <span class="display-font">XDT</span>
          <h1 class="display-font">信达通轨迹中枢</h1>
        </div>
        <el-menu mode="horizontal" :default-active="activeIndex" class="nav-menu" @select="handleMenuSelect">
          <el-menu-item index="1">总览</el-menu-item>
          <el-menu-item index="2">导航控制台</el-menu-item>
          <el-menu-item index="3">运维后台</el-menu-item>
        </el-menu>
      </div>
    </el-header>

    <main class="main-content">
      <section class="hero-section shell-panel">
        <div class="hero-left">
          <span class="eyebrow display-font">CITY MOBILITY OS · v3.2</span>
          <h1 class="hero-title display-font">把城市路网变成<br />可编排的实时系统</h1>
          <p class="hero-subtitle">
            通过强化学习调度与流量孪生建模，在拥堵前完成路线重分配，提供可解释的智能路径决策。
          </p>
          <div class="hero-actions">
            <el-button type="primary" class="cta-button" @click="startNavigation">启动导航推演</el-button>
            <button class="ghost-btn" @click="handleMenuSelect('3')">查看后台状态</button>
          </div>
        </div>
        <div class="hero-right">
          <div class="signal-card">
            <span>网络通行指数</span>
            <strong class="display-font">98.6</strong>
            <p>较昨日 +2.4%，高峰缓行时长下降 18%</p>
          </div>
          <div class="signal-grid">
            <article>
              <em class="display-font">A1</em>
              <strong>快速收敛</strong>
            </article>
            <article>
              <em class="display-font">B4</em>
              <strong>异常绕行</strong>
            </article>
            <article>
              <em class="display-font">C2</em>
              <strong>高可用路段</strong>
            </article>
          </div>
        </div>
      </section>

      <section class="features-section">
        <h2 class="section-title display-font">核心能力矩阵</h2>
        <div class="features-grid">
          <div class="feature-card shell-panel">
            <div class="feature-icon"><el-icon><Check /></el-icon></div>
            <h3>鲁棒路径验证</h3>
            <p>多源约束与拓扑校验同步执行，复杂路况下仍保持高可靠推荐。</p>
          </div>
          <div class="feature-card shell-panel">
            <div class="feature-icon"><el-icon><Cpu /></el-icon></div>
            <h3>强化学习调优</h3>
            <p>Actor-Critic 策略持续在线更新，分钟级响应真实交通波动。</p>
          </div>
          <div class="feature-card shell-panel">
            <div class="feature-icon"><el-icon><TrendCharts /></el-icon></div>
            <h3>实时推演决策</h3>
            <p>结合流量预测与拥堵热力，自动评估备选路径并生成解释报告。</p>
          </div>
        </div>
      </section>

      <section class="stats-section shell-panel">
        <h2 class="section-title display-font">运行遥测</h2>
        <div class="stats-grid">
          <div class="stat-item">
            <div class="stat-number display-font">{{ formatNumber(stats.totalUsers) }}</div>
            <div class="stat-label">活跃节点</div>
          </div>
          <div class="stat-item">
            <div class="stat-number display-font">{{ formatNumber(stats.dailyRequests) }}</div>
            <div class="stat-label">今日路由请求</div>
          </div>
          <div class="stat-item">
            <div class="stat-number display-font">{{ stats.successRate }}%</div>
            <div class="stat-label">规划成功率</div>
          </div>
          <div class="stat-item">
            <div class="stat-number display-font">{{ stats.avgResponseTime }}ms</div>
            <div class="stat-label">平均推理时延</div>
          </div>
        </div>
      </section>
    </main>
  </div>
</template>

<script>
import { Check, Cpu, TrendCharts } from '@element-plus/icons-vue'

export default {
  name: 'Home',
  components: {
    Check,
    Cpu,
    TrendCharts
  },
  data() {
    return {
      activeIndex: '1',
      stats: {
        totalUsers: 12450,
        dailyRequests: 34200,
        successRate: 99.5,
        avgResponseTime: 120
      }
    }
  },
  methods: {
    handleMenuSelect(index) {
      switch(index) {
        case '1':
          this.$router.push('/')
          break
        case '2':
          this.$router.push('/navigation')
          break
        case '3':
          this.$router.push('/admin')
          break
      }
    },
    
    startNavigation() {
      this.$router.push('/navigation')
    },
    
    formatNumber(num) {
      return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',')
    }
  }
}
</script>

<style scoped lang="scss">
.home {
  min-height: 100vh;
  padding: 20px;
}

.header {
  position: sticky;
  top: 20px;
  z-index: 9;
  height: 78px;
  padding: 0 28px;
  margin-bottom: 20px;
}

.header-content {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.logo {
  display: flex;
  align-items: center;
  gap: 12px;

  span {
    display: inline-grid;
    place-items: center;
    width: 42px;
    height: 42px;
    border-radius: 10px;
    color: #051221;
    background: linear-gradient(135deg, var(--brand-cyan), var(--brand-violet));
    font-weight: 700;
  }
}

.logo h1 {
  margin: 0;
  font-size: 22px;
  color: var(--text-primary);
}

.nav-menu {
  border-bottom: none;
  background: transparent;
}

.nav-menu :deep(.el-menu-item) {
  color: var(--text-secondary);
  border-radius: 10px;
  margin: 0 4px;
  font-weight: 600;
}

.nav-menu :deep(.el-menu-item:hover) {
  color: var(--text-primary);
  background: rgba(132, 156, 255, 0.16);
}

.nav-menu :deep(.is-active) {
  color: var(--text-primary) !important;
  border-bottom: none !important;
  background: rgba(71, 245, 255, 0.16);
}

.main-content {
  display: grid;
  gap: 24px;
}

.hero-section {
  min-height: 560px;
  padding: 48px;
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: 30px;
}

.hero-left {
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.eyebrow {
  color: var(--brand-cyan);
  font-size: 13px;
  text-transform: uppercase;
}

.hero-right {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 16px;
}

.hero-title {
  margin: 14px 0;
  font-size: clamp(2rem, 4vw, 3.6rem);
  line-height: 1.08;
}

.hero-subtitle {
  max-width: 620px;
  font-size: 17px;
  color: var(--text-secondary);
  line-height: 1.6;
}

.hero-actions {
  margin-top: 28px;
  display: flex;
  gap: 14px;
}

.cta-button {
  height: 46px;
  border-radius: 12px;
  border: 0;
  font-weight: 700;
  background: linear-gradient(130deg, var(--brand-cyan), var(--brand-violet));
}

.ghost-btn {
  height: 46px;
  border-radius: 12px;
  border: 1px solid var(--border-glow);
  color: var(--text-primary);
  background: transparent;
  padding: 0 20px;
  font: inherit;
  font-weight: 600;
  cursor: pointer;
}

.signal-card {
  padding: 20px;
  border-radius: var(--radius-lg);
  border: 1px solid var(--border-glow);
  background: linear-gradient(145deg, rgba(72, 245, 255, 0.2), rgba(141, 102, 255, 0.18));
}

.signal-card span {
  display: block;
  color: var(--text-secondary);
}

.signal-card strong {
  display: block;
  margin: 8px 0;
  font-size: 52px;
}

.signal-card p {
  margin: 0;
  color: var(--text-primary);
}

.signal-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
}

.signal-grid article {
  padding: 14px;
  border-radius: var(--radius-md);
  border: 1px solid rgba(132, 156, 255, 0.2);
  background: rgba(15, 23, 54, 0.6);
}

.signal-grid em {
  color: var(--brand-pink);
  font-style: normal;
}

.signal-grid strong {
  display: block;
  margin-top: 8px;
  font-size: 14px;
}

.features-section, .stats-section {
  padding: 10px 8px;
}

.section-title {
  margin: 8px 0 22px;
  font-size: clamp(1.5rem, 2.8vw, 2.2rem);
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 18px;
}

.feature-card {
  padding: 24px;
}

.feature-icon {
  width: 56px;
  height: 56px;
  margin-bottom: 14px;
  border-radius: 14px;
  background: linear-gradient(145deg, var(--brand-violet), var(--brand-pink));
  display: flex;
  align-items: center;
  justify-content: center;
}

.feature-icon .el-icon {
  font-size: 28px;
  color: #fff;
}

.feature-card h3 {
  margin: 0 0 8px;
}

.feature-card p {
  margin: 0;
  color: var(--text-secondary);
}

.stats-section {
  padding: 24px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
}

.stat-item {
  padding: 16px;
  border-radius: var(--radius-md);
  background: rgba(13, 20, 48, 0.7);
  border: 1px solid rgba(113, 146, 255, 0.2);
}

.stat-number {
  font-size: clamp(1.6rem, 2.2vw, 2.2rem);
  color: var(--brand-cyan);
}

.stat-label {
  margin: 0;
  color: var(--text-secondary);
}

.shell-panel {
  border-radius: var(--radius-xl);
  border: 1px solid var(--border-glow);
  background: var(--bg-card);
  box-shadow: var(--shadow-ambient);
  backdrop-filter: blur(12px);
}

@media (max-width: 768px) {
  .home {
    padding: 14px;
  }

  .hero-section {
    grid-template-columns: 1fr;
    padding: 24px;
  }

  .features-grid,
  .stats-grid {
    grid-template-columns: 1fr;
  }

  .header {
    height: auto;
    padding: 14px;
  }

  .header-content {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }

  .hero-actions {
    flex-direction: column;
  }
}
</style>
