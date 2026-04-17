import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import store from './store'
import './styles/theme.scss'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
import { handleResizeObserverError, createVueErrorHandler } from './utils/errorHandler'
import '../assets/styles/global.scss'

// 处理 ResizeObserver 错误
handleResizeObserverError()

const app = createApp(App)

// 注册 Element Plus icons
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}

// 配置 Vue 错误处理器
app.config.errorHandler = createVueErrorHandler()

app.use(store)
app.use(router)
app.use(ElementPlus)

app.mount('#app')
