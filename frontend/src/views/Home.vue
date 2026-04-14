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
  padding: 24px;
}

/* ========== 头部导航 ========== */
.header {
  position: sticky;
  top: 24px;
  z-index: 9;
  height: 76px;
  padding: 0 28px;
  margin-bottom: 24px;
  animation: fadeSlideUp var(--duration-slow) var(--ease-spring);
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
  gap: 14px;

  span {
    display: inline-grid;
    place-items: center;
    width: 44px;
    height: 44px;
    border-radius: 12px;
    color: #040510;
    background: linear-gradient(135deg, var(--brand-cyan), var(--brand-violet));
    font-weight: 800;
    box-shadow: var(--glow-cyan);
    transition: all var(--duration-normal) var(--ease-spring);

    &:hover {
      transform: rotate(8deg) scale(1.05);
      box-shadow: 0 0 36px rgba(0, 229, 255, 0.4);
    }
  }
}

.logo h1 {
  margin: 0;
  font-size: 22px;
  color: var(--text-primary);
  font-weight: 700;
}

.nav-menu {
  border-bottom: none;
  background: transparent;
}

.nav-menu :deep(.el-menu-item) {
  color: var(--text-secondary);
  border-radius: var(--radius-md);
  margin: 0 6px;
  font-weight: 600;
  transition: all var(--duration-fast);
}

.nav-menu :deep(.el-menu-item:hover) {
  color: var(--text-primary);
  background: rgba(124, 92, 255, 0.15);
  transform: translateY(-1px);
}

.nav-menu :deep(.is-active) {
  color: var(--brand-cyan) !important;
  border-bottom: none !important;
  background: rgba(0, 229, 255, 0.12);
  text-shadow: 0 0 20px rgba(0, 229, 255, 0.5);
}

/* ========== 主内容区 ========== */
.main-content {
  display: grid;
  gap: 28px;
}

/* ========== Hero 区域 ========== */
.hero-section {
  min-height: 560px;
  padding: 52px;
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 36px;
  position: relative;
  overflow: hidden;

  &::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -20%;
    width: 60%;
    height: 200%;
    background: radial-gradient(ellipse, rgba(124, 92, 255, 0.08), transparent 60%);
    pointer-events: none;
  }
}

.hero-left {
  display: flex;
  flex-direction: column;
  justify-content: center;
  animation: fadeSlideUp var(--duration-slow) var(--ease-spring) 0.1s both;
}

.eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: var(--brand-cyan);
  font-size: 13px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.12em;

  &::before {
    content: '';
    width: 32px;
    height: 2px;
    background: linear-gradient(90deg, var(--brand-cyan), transparent);
    border-radius: 1px;
  }
}

.hero-title {
  margin: 18px 0;
  font-size: clamp(2.2rem, 4.5vw, 3.8rem);
  line-height: 1.08;
  font-weight: 800;
  background: linear-gradient(135deg, var(--text-primary) 0%, var(--brand-cyan) 50%, var(--brand-violet) 100%);
  background-clip: text;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.hero-subtitle {
  max-width: 620px;
  font-size: 17px;
  color: var(--text-secondary);
  line-height: 1.7;
  letter-spacing: 0.01em;
}

.hero-actions {
  margin-top: 32px;
  display: flex;
  gap: 16px;
}

.cta-button {
  height: 50px;
  padding: 0 32px;
  border-radius: 14px;
  border: 0;
  font-weight: 700;
  font-size: 15px;
  background: linear-gradient(135deg, var(--brand-cyan), var(--brand-violet));
  box-shadow: 0 8px 32px rgba(0, 229, 255, 0.25);
  transition: all var(--duration-normal) var(--ease-spring);

  &:hover {
    transform: translateY(-3px);
    box-shadow: 0 16px 48px rgba(0, 229, 255, 0.35);
  }
}

.ghost-btn {
  height: 50px;
  border-radius: 14px;
  border: 1.5px solid var(--border-glow);
  color: var(--text-primary);
  background: rgba(124, 92, 255, 0.08);
  padding: 0 28px;
  font: inherit;
  font-weight: 600;
  font-size: 15px;
  cursor: pointer;
  transition: all var(--duration-normal) var(--ease-smooth);

  &:hover {
    background: rgba(124, 92, 255, 0.18);
    border-color: var(--brand-violet);
    transform: translateY(-2px);
    box-shadow: var(--glow-violet);
  }

  &:active {
    transform: translateY(0);
  }
}

.hero-right {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 18px;
  animation: fadeSlideUp var(--duration-slow) var(--ease-spring) 0.2s both;
}

.signal-card {
  padding: 24px;
  border-radius: var(--radius-xl);
  border: 1px solid var(--border-glow);
  background: linear-gradient(145deg, rgba(0, 229, 255, 0.08), rgba(124, 92, 255, 0.1));
  backdrop-filter: blur(16px);
  position: relative;
  overflow: hidden;

  &::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--brand-cyan), transparent);
    opacity: 0.6;
  }

  span {
    display: block;
    color: var(--text-secondary);
    font-size: 13px;
    font-weight: 500;
    letter-spacing: 0.08em;
  }

  strong {
    display: block;
    margin: 10px 0 8px;
    font-size: 56px;
    font-weight: 800;
    background: linear-gradient(135deg, var(--brand-cyan), var(--brand-violet));
    background-clip: text;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 0 60px rgba(0, 229, 255, 0.3);
  }

  p {
    margin: 0;
    color: var(--text-primary);
    font-size: 14px;
    font-weight: 500;
  }
}

.signal-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
}

.signal-grid article {
  padding: 16px;
  border-radius: var(--radius-lg);
  border: 1px solid var(--border-soft);
  background: rgba(8, 12, 32, 0.6);
  backdrop-filter: blur(12px);
  transition: all var(--duration-normal) var(--ease-spring);

  &:hover {
    transform: translateY(-4px);
    border-color: rgba(124, 92, 255, 0.3);
    box-shadow: var(--shadow-hover);
  }

  em {
    color: var(--brand-pink);
    font-style: normal;
    font-size: 22px;
    font-weight: 800;
    display: block;
    margin-bottom: 8px;
  }

  strong {
    display: block;
    font-size: 13px;
    color: var(--text-secondary);
    font-weight: 500;
  }
}

/* ========== 功能卡片区域 ========== */
.features-section {
  padding: 10px 8px;
}

.section-title {
  margin: 8px 0 28px;
  font-size: clamp(1.6rem, 3vw, 2.4rem);
  font-weight: 700;
  animation: fadeSlideUp var(--duration-slow) var(--ease-spring) 0.3s both;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 22px;
}

.feature-card {
  padding: 28px;
  position: relative;
  overflow: hidden;
  animation: fadeSlideUp var(--duration-slow) var(--ease-spring) calc(0.35s + 0.1s * var(--i, 0)) both;

  &::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: linear-gradient(90deg, var(--brand-cyan), var(--brand-violet));
    opacity: 0;
    transition: opacity var(--duration-normal);
  }

  &:hover {
    transform: translateY(-6px);

    &::before {
      opacity: 1;
    }
  }
}

.feature-icon {
  width: 60px;
  height: 60px;
  margin-bottom: 18px;
  border-radius: 16px;
  background: linear-gradient(145deg, var(--brand-violet), var(--brand-pink));
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8px 24px rgba(124, 92, 255, 0.3);
  transition: all var(--duration-normal) var(--ease-spring);

  .feature-card:hover & {
    transform: rotate(6deg) scale(1.08);
    box-shadow: 0 12px 36px rgba(124, 92, 255, 0.4);
  }
}

.feature-icon .el-icon {
  font-size: 30px;
  color: #fff;
}

.feature-card h3 {
  margin: 0 0 10px;
  font-size: 19px;
  font-weight: 700;
  color: var(--text-primary);
}

.feature-card p {
  margin: 0;
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.65;
}

/* ========== 统计数据区域 ========== */
.stats-section {
  padding: 28px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
}

.stat-item {
  padding: 20px;
  border-radius: var(--radius-lg);
  background: rgba(8, 12, 32, 0.7);
  border: 1px solid var(--border-soft);
  text-align: center;
  transition: all var(--duration-normal) var(--ease-spring);
  animation: fadeSlideUp var(--duration-slow) var(--ease-spring) calc(0.5s + 0.1s * var(--i, 0)) both;

  &:hover {
    transform: translateY(-4px);
    border-color: var(--brand-cyan);
    box-shadow: 0 8px 32px rgba(0, 229, 255, 0.1);
  }
}

.stat-number {
  font-size: clamp(1.8rem, 2.5vw, 2.4rem);
  font-weight: 800;
  color: var(--brand-cyan);
  text-shadow: 0 0 30px rgba(0, 229, 255, 0.4);
}

.stat-label {
  margin: 6px 0 0;
  color: var(--text-secondary);
  font-size: 13px;
  font-weight: 500;
}

/* ========== 玻璃面板基础样式 ========== */
.shell-panel {
  border-radius: var(--radius-xl);
  border: 1px solid var(--border-glow);
  background: var(--bg-card);
  box-shadow: var(--shadow-ambient);
  backdrop-filter: blur(16px);
  position: relative;
}

/* ========== 响应式 ========== */
@media (max-width: 1024px) {
  .hero-section {
    grid-template-columns: 1fr;
    padding: 36px;
  }

  .hero-right {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
  }

  .signal-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 768px) {
  .home {
    padding: 16px;
  }

  .hero-section {
    padding: 28px;
    min-height: auto;
  }

  .hero-right {
    grid-template-columns: 1fr;
  }

  .signal-grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;

    article {
      padding: 12px;
    }
  }

  .features-grid,
  .stats-grid {
    grid-template-columns: 1fr;
  }

  .header {
    height: auto;
    padding: 16px;
  }

  .header-content {
    flex-direction: column;
    align-items: flex-start;
    gap: 14px;
  }

  .hero-actions {
    flex-direction: column;
  }

  .cta-button,
  .ghost-btn {
    width: 100%;
    justify-content: center;
  }
}
</style>
