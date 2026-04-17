<template>
  <div class="home">
    <el-header class="header shell-panel">
      <div class="header-content">
        <div class="logo" role="banner">
          <span class="display-font" aria-hidden="true">XDT</span>
          <h1 class="display-font">信达通轨迹中枢</h1>
        </div>
        <nav role="navigation" aria-label="主导航">
          <el-menu mode="horizontal" :default-active="activeIndex" class="nav-menu" @select="handleMenuSelect">
            <el-menu-item index="1" role="menuitem">总览</el-menu-item>
            <el-menu-item index="2" role="menuitem">导航控制台</el-menu-item>
            <el-menu-item index="3" role="menuitem">运维后台</el-menu-item>
          </el-menu>
        </nav>
      </div>
    </el-header>

    <main class="main-content" role="main">
      <section class="hero-section shell-panel" aria-labelledby="hero-title">
        <div class="hero-left">
          <span class="eyebrow display-font" aria-label="系统版本">CITY MOBILITY OS · v3.2</span>
          <h1 id="hero-title" class="hero-title display-font">把城市路网变成<br />可编排的实时系统</h1>
          <p class="hero-subtitle">
            通过强化学习调度与流量孪生建模，在拥堵前完成路线重分配，提供可解释的智能路径决策。
          </p>
          <div class="hero-actions" role="group" aria-label="主要操作">
            <el-button type="primary" class="cta-button" @click="startNavigation" aria-label="启动导航推演功能">启动导航推演</el-button>
            <button class="ghost-btn" @click="handleMenuSelect('3')" aria-label="查看后台状态">查看后台状态</button>
          </div>
        </div>
        <div class="hero-right">
          <article class="signal-card" aria-label="网络通行指数">
            <span>网络通行指数</span>
            <strong class="display-font" aria-label="当前指数 98.6">98.6</strong>
            <p>较昨日 +2.4%，高峰缓行时长下降 18%</p>
          </article>
          <div class="signal-grid" role="list" aria-label="路段状态列表">
            <article role="listitem">
              <em class="display-font" aria-hidden="true">A1</em>
              <strong>快速收敛</strong>
            </article>
            <article role="listitem">
              <em class="display-font" aria-hidden="true">B4</em>
              <strong>异常绕行</strong>
            </article>
            <article role="listitem">
              <em class="display-font" aria-hidden="true">C2</em>
              <strong>高可用路段</strong>
            </article>
          </div>
        </div>
      </section>

      <section class="features-section" aria-labelledby="features-title">
        <h2 id="features-title" class="section-title display-font">核心能力矩阵</h2>
        <div class="features-grid" role="list">
          <div class="feature-card shell-panel" role="listitem">
            <div class="feature-icon" aria-hidden="true"><el-icon><Check /></el-icon></div>
            <h3>鲁棒路径验证</h3>
            <p>多源约束与拓扑校验同步执行，复杂路况下仍保持高可靠推荐。</p>
          </div>
          <div class="feature-card shell-panel" role="listitem">
            <div class="feature-icon" aria-hidden="true"><el-icon><Cpu /></el-icon></div>
            <h3>强化学习调优</h3>
            <p>Actor-Critic 策略持续在线更新，分钟级响应真实交通波动。</p>
          </div>
          <div class="feature-card shell-panel" role="listitem">
            <div class="feature-icon" aria-hidden="true"><el-icon><TrendCharts /></el-icon></div>
            <h3>实时推演决策</h3>
            <p>结合流量预测与拥堵热力，自动评估备选路径并生成解释报告。</p>
          </div>
        </div>
      </section>

      <section class="stats-section shell-panel" aria-labelledby="stats-title">
        <h2 id="stats-title" class="section-title display-font">运行遥测</h2>
        <dl class="stats-grid">
          <div class="stat-item">
            <dt class="stat-number display-font">{{ formatNumber(stats.totalUsers) }}</dt>
            <dd class="stat-label">活跃节点</dd>
          </div>
          <div class="stat-item">
            <dt class="stat-number display-font">{{ formatNumber(stats.dailyRequests) }}</dt>
            <dd class="stat-label">今日路由请求</dd>
          </div>
          <div class="stat-item">
            <dt class="stat-number display-font">{{ stats.successRate }}%</dt>
            <dd class="stat-label">规划成功率</dd>
          </div>
          <div class="stat-item">
            <dt class="stat-number display-font">{{ stats.avgResponseTime }}ms</dt>
            <dd class="stat-label">平均推理时延</dd>
          </div>
        </dl>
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
  animation: fadeSlideUp var(--duration-slow) var(--ease-out-quart);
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
    border-radius: 10px;
    color: #ffffff;
    background: var(--brand-primary);
    font-weight: 800;
    transition: all var(--duration-normal) var(--ease-out-quart);

    &:hover {
      transform: rotate(6deg) scale(1.05);
      filter: brightness(1.15);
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
  background: rgba(59, 130, 246, 0.1);
  transform: translateY(-1px);
}

.nav-menu :deep(.el-menu-item:focus-visible) {
  outline: 2px solid var(--brand-primary);
  outline-offset: -2px;
}

.nav-menu :deep(.is-active) {
  color: var(--brand-primary) !important;
  border-bottom: none !important;
  background: rgba(59, 130, 246, 0.12);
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
  animation: fadeSlideUp var(--duration-slow) var(--ease-out-quart) 0.1s both;
}

.eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: var(--brand-primary);
  font-size: 12px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.1em;

  &::before {
    content: '';
    width: 24px;
    height: 2px;
    background: var(--brand-primary);
    border-radius: 1px;
  }
}

.hero-title {
  margin: 18px 0;
  font-size: clamp(2.2rem, 4.5vw, 3.8rem);
  line-height: 1.08;
  font-weight: 800;
  color: var(--text-primary);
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
  border-radius: 10px;
  border: none;
  font-weight: 700;
  font-size: 15px;
  background: var(--brand-primary);
  color: #ffffff;
  transition: all var(--duration-normal) var(--ease-out-quart);

  &:hover {
    transform: translateY(-3px);
    filter: brightness(1.1);
    box-shadow: 0 8px 24px rgba(59, 130, 246, 0.35);
  }

  &:active {
    transform: translateY(-1px) scale(0.98);
  }
}

.ghost-btn {
  height: 50px;
  border-radius: 10px;
  border: 1.5px solid var(--border-accent);
  color: var(--text-primary);
  background: transparent;
  padding: 0 28px;
  font: inherit;
  font-weight: 600;
  font-size: 15px;
  cursor: pointer;
  transition: all var(--duration-normal) var(--ease-smooth);

  &:hover {
    background: rgba(59, 130, 246, 0.08);
    border-color: var(--brand-primary);
    transform: translateY(-2px);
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
  animation: fadeSlideUp var(--duration-slow) var(--ease-out-quart) 0.2s both;
}

.signal-card {
  padding: 28px;
  border-radius: var(--radius-xl);
  border: 1px solid var(--border-accent);
  background: rgba(10, 15, 26, 0.9);
  backdrop-filter: blur(16px);
  position: relative;
  overflow: hidden;

  span {
    display: block;
    color: var(--text-secondary);
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }

  strong {
    display: block;
    margin: 12px 0 10px;
    font-size: 52px;
    font-weight: 800;
    color: var(--brand-primary);
  }

  p {
    margin: 0;
    color: var(--text-secondary);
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
  border: 1px solid var(--border-subtle);
  background: rgba(10, 15, 26, 0.6);
  backdrop-filter: blur(12px);
  transition: all var(--duration-normal) var(--ease-out-quart);

  &:hover {
    transform: translateY(-4px);
    border-color: rgba(59, 130, 246, 0.3);
    box-shadow: var(--shadow-hover);
  }

  em {
    color: var(--brand-secondary);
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
  animation: fadeSlideUp var(--duration-slow) var(--ease-out-quart) 0.3s both;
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
  animation: fadeSlideUp var(--duration-slow) var(--ease-out-quart) calc(0.35s + 0.1s * var(--i, 0)) both;

  &:hover {
    transform: translateY(-6px);
    border-color: var(--border-accent);
  }
}

.feature-icon {
  width: 56px;
  height: 56px;
  margin-bottom: 20px;
  border-radius: 14px;
  background: var(--brand-primary);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all var(--duration-normal) var(--ease-out-quart);
}

.feature-card:hover .feature-icon {
  transform: scale(1.08);
  filter: brightness(1.1);
}

.feature-icon .el-icon {
  font-size: 28px;
  color: #ffffff;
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
  transition: all var(--duration-normal) var(--ease-out-quart);
  animation: fadeSlideUp var(--duration-slow) var(--ease-out-quart) calc(0.5s + 0.1s * var(--i, 0)) both;

  &:hover {
    transform: translateY(-4px);
    border-color: var(--brand-cyan);
    box-shadow: 0 8px 32px rgba(0, 229, 255, 0.1);
  }
}

.stat-number {
  font-size: clamp(1.8rem, 2.5vw, 2.4rem);
  font-weight: 800;
  color: var(--brand-primary);
}

.stat-label {
  margin: 6px 0 0;
  color: var(--text-secondary);
  font-size: 13px;
  font-weight: 500;
}

dt.stat-number,
dd.stat-label {
  display: block;
}

/* ========== 玻璃面板基础样式 ========== */
.shell-panel {
  border-radius: var(--radius-xl);
  border: 1px solid var(--border-subtle);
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
