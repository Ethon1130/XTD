<template>
  <div class="home">
    <!-- 导航栏 -->
    <el-header class="header">
      <div class="header-content">
        <div class="logo">
          <h1>信大通</h1>
          <span>智能导航系统</span>
        </div>
        <el-menu 
          mode="horizontal" 
          :default-active="activeIndex"
          class="nav-menu"
          @select="handleMenuSelect"
        >
          <el-menu-item index="1">首页</el-menu-item>
          <el-menu-item index="2">智能导航</el-menu-item>
          <el-menu-item index="3">管理后台</el-menu-item>
        </el-menu>
      </div>
    </el-header>

    <!-- 主要内容 -->
    <main class="main-content">
      <!-- 英雄区域 -->
      <section class="hero-section">
        <div class="hero-background">
          <div class="hero-overlay"></div>
        </div>
        <div class="hero-content">
          <h1 class="hero-title">定义新一代高可靠性智能导航</h1>
          <p class="hero-subtitle">
            基于深度学习的智能路径规划，实时交通数据分析，为您提供最优出行方案
          </p>
          <el-button 
            type="primary" 
            size="large" 
            class="cta-button"
            @click="startNavigation"
          >
            开始体验
          </el-button>
        </div>
      </section>

      <!-- 特性展示 -->
      <section class="features-section">
        <div class="container">
          <h2 class="section-title">核心特性</h2>
          <div class="features-grid">
            <div class="feature-card">
              <div class="feature-icon">
                <el-icon><Check /></el-icon>
              </div>
              <h3>高可靠性</h3>
              <p>基于多源数据融合的路径规划算法，确保导航结果的准确性和稳定性</p>
            </div>
            
            <div class="feature-card">
              <div class="feature-icon">
                <el-icon><Cpu /></el-icon>
              </div>
              <h3>全智能化</h3>
              <p>集成Actor-Critic深度学习模型，实时分析交通状况，动态调整最优路径</p>
            </div>
            
            <div class="feature-card">
              <div class="feature-icon">
                <el-icon><TrendCharts /></el-icon>
              </div>
              <h3>高效决策</h3>
              <p>毫秒级路径计算响应，支持大规模并发用户同时使用</p>
            </div>
          </div>
        </div>
      </section>

      <!-- 数据统计 -->
      <section class="stats-section">
        <div class="container">
          <h2 class="section-title">实时数据</h2>
          <div class="stats-grid">
            <div class="stat-item">
              <div class="stat-number">{{ formatNumber(stats.totalUsers) }}</div>
              <div class="stat-label">活跃用户</div>
            </div>
            <div class="stat-item">
              <div class="stat-number">{{ formatNumber(stats.dailyRequests) }}</div>
              <div class="stat-label">日请求量</div>
            </div>
            <div class="stat-item">
              <div class="stat-number">{{ stats.successRate }}%</div>
              <div class="stat-label">成功率</div>
            </div>
            <div class="stat-item">
              <div class="stat-number">{{ stats.avgResponseTime }}ms</div>
              <div class="stat-label">平均响应时间</div>
            </div>
          </div>
        </div>
      </section>
    </main>

    <!-- 页脚 -->
    <el-footer class="footer">
      <div class="footer-content">
        <p>&copy; 2024 信大通智能导航系统. 保留所有权利.</p>
      </div>
    </el-footer>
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
  display: flex;
  flex-direction: column;
}

.header {
  background: white;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  padding: 0;
  height: 64px;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
}

.header-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 100%;
  padding: 0 20px;
}

.logo {
  display: flex;
  align-items: center;
  
  h1 {
    margin: 0;
    font-size: 24px;
    color: var(--primary-color);
    margin-right: 8px;
  }
  
  span {
    font-size: 14px;
    color: var(--text-secondary);
  }
}

.nav-menu {
  border-bottom: none;
}

.main-content {
  flex: 1;
  margin-top: 64px;
}

.hero-section {
  position: relative;
  height: 600px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.hero-background {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  background-image: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600"><defs><linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:rgb(102,126,234);stop-opacity:1" /><stop offset="100%" style="stop-color:rgb(118,75,162);stop-opacity:1" /></linearGradient></defs><rect width="1200" height="600" fill="url(%23grad)"/><path d="M0,300 Q300,200 600,300 T1200,300 L1200,600 L0,600 Z" fill="rgba(255,255,255,0.1)"/><path d="M0,400 Q300,300 600,400 T1200,400 L1200,600 L0,600 Z" fill="rgba(255,255,255,0.05)"/></svg>');
  background-size: cover;
  background-position: center;
}

.hero-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.3);
}

.hero-content {
  position: relative;
  text-align: center;
  color: white;
  z-index: 2;
  max-width: 800px;
  padding: 0 20px;
}

.hero-title {
  font-size: 48px;
  font-weight: bold;
  margin-bottom: 20px;
  line-height: 1.2;
}

.hero-subtitle {
  font-size: 18px;
  margin-bottom: 40px;
  opacity: 0.9;
  line-height: 1.6;
}

.cta-button {
  font-size: 18px;
  padding: 16px 40px;
  height: auto;
}

.features-section, .stats-section {
  padding: 80px 20px;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
}

.section-title {
  text-align: center;
  font-size: 36px;
  margin-bottom: 60px;
  color: var(--text-primary);
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 40px;
}

.feature-card {
  background: white;
  padding: 40px 30px;
  border-radius: 12px;
  text-align: center;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  
  &:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15);
  }
}

.feature-icon {
  width: 80px;
  height: 80px;
  margin: 0 auto 20px;
  background: linear-gradient(135deg, var(--primary-color), #667eea);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  
  .el-icon {
    font-size: 36px;
    color: white;
  }
}

.feature-card h3 {
  font-size: 24px;
  margin-bottom: 16px;
  color: var(--text-primary);
}

.feature-card p {
  font-size: 16px;
  line-height: 1.6;
  color: var(--text-regular);
}

.stats-section {
  background: var(--background-base);
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 40px;
}

.stat-item {
  text-align: center;
}

.stat-number {
  font-size: 48px;
  font-weight: bold;
  color: var(--primary-color);
  margin-bottom: 8px;
}

.stat-label {
  font-size: 16px;
  color: var(--text-secondary);
}

.footer {
  background: var(--text-primary);
  color: white;
  text-align: center;
  padding: 20px;
}

.footer-content p {
  margin: 0;
  opacity: 0.8;
}

@media (max-width: 768px) {
  .hero-title {
    font-size: 32px;
  }
  
  .hero-subtitle {
    font-size: 16px;
  }
  
  .section-title {
    font-size: 28px;
  }
  
  .features-grid {
    grid-template-columns: 1fr;
    gap: 30px;
  }
  
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 30px;
  }
  
  .stat-number {
    font-size: 36px;
  }
}
</style>
