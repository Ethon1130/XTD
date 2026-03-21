import { createStore } from 'vuex'
import axios from 'axios'

// 创建axios实例
const api = axios.create({
  baseURL: process.env.VUE_APP_API_BASE_URL || '/api',
  timeout: 10000
})

const unwrapApiResponse = (response) => {
  const payload = response?.data || {}

  // 新协议: { code, message, data }
  if (Object.prototype.hasOwnProperty.call(payload, 'code')) {
    if (payload.code !== 0) {
      throw new Error(payload.message || 'API request failed')
    }
    return payload.data
  }

  // 旧协议兼容: { success, data }
  if (payload.success === false) {
    throw new Error(payload.error || payload.message || 'API request failed')
  }

  return payload.data
}

const normalizeListData = (data) => {
  if (Array.isArray(data)) {
    return data
  }
  if (data && Array.isArray(data.items)) {
    return data.items
  }
  return []
}

export default createStore({
  state: {
    // 用户信息
    user: null,
    isAuthenticated: false,
    
    // 导航相关
    currentRoute: null,
    navigationHistory: [],
    
    // 地图数据
    roadNetwork: [],
    trafficData: [],
    
    // 管理后台数据
    dashboardData: null,
    statistics: null,
    modelStatus: null,
    
    // UI状态
    loading: false,
    error: null
  },
  
  getters: {
    isAuthenticated: state => state.isAuthenticated,
    currentUser: state => state.user,
    currentRoute: state => state.currentRoute,
    navigationHistory: state => state.navigationHistory,
    roadNetwork: state => state.roadNetwork,
    trafficData: state => state.trafficData,
    dashboardData: state => state.dashboardData,
    statistics: state => state.statistics,
    modelStatus: state => state.modelStatus,
    isLoading: state => state.loading,
    error: state => state.error
  },
  
  mutations: {
    SET_USER(state, user) {
      state.user = user
      state.isAuthenticated = !!user
    },
    
    SET_CURRENT_ROUTE(state, route) {
      state.currentRoute = route
    },
    
    SET_NAVIGATION_HISTORY(state, history) {
      state.navigationHistory = history
    },
    
    ADD_NAVIGATION_HISTORY(state, route) {
      state.navigationHistory.unshift(route)
    },
    
    SET_ROAD_NETWORK(state, network) {
      state.roadNetwork = network
    },
    
    SET_TRAFFIC_DATA(state, data) {
      state.trafficData = data
    },
    
    SET_DASHBOARD_DATA(state, data) {
      state.dashboardData = data
    },
    
    SET_STATISTICS(state, statistics) {
      state.statistics = statistics
    },

    SET_MODEL_STATUS(state, modelStatus) {
      state.modelStatus = modelStatus
    },
    
    SET_LOADING(state, loading) {
      state.loading = loading
    },
    
    SET_ERROR(state, error) {
      state.error = error
    },
    
    CLEAR_ERROR(state) {
      state.error = null
    }
  },
  
  actions: {
    // 获取道路网络数据
    async fetchRoadNetwork({ commit }, params = {}) {
      commit('SET_LOADING', true)
      try {
        const response = await api.get('/map/road-network', { params })
        const data = unwrapApiResponse(response)
        commit('SET_ROAD_NETWORK', normalizeListData(data))
        return data
      } catch (error) {
        commit('SET_ERROR', error.message)
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },
    
    // 获取实时交通数据
    async fetchTrafficData({ commit }, params = {}) {
      commit('SET_LOADING', true)
      try {
        const response = await api.get('/map/traffic-realtime', { params })
        const data = unwrapApiResponse(response)
        commit('SET_TRAFFIC_DATA', normalizeListData(data))
        return data
      } catch (error) {
        commit('SET_ERROR', error.message)
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },
    
    // 计算路径
    async calculateRoute({ commit }, routeData) {
      commit('SET_LOADING', true)
      try {
        const response = await api.post('/navigation/route', routeData)
        const data = unwrapApiResponse(response)
        commit('SET_CURRENT_ROUTE', data)
        commit('ADD_NAVIGATION_HISTORY', data)
        return data
      } catch (error) {
        commit('SET_ERROR', error.message)
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },
    
    // 获取导航历史
    async fetchNavigationHistory({ commit }, params = {}) {
      try {
        const response = await api.get('/navigation/history', { params })
        const data = unwrapApiResponse(response)
        commit('SET_NAVIGATION_HISTORY', normalizeListData(data))
        return data
      } catch (error) {
        commit('SET_ERROR', error.message)
        throw error
      }
    },
    
    // 获取仪表板数据
    async fetchDashboardData({ commit }) {
      commit('SET_LOADING', true)
      try {
        const response = await api.get('/admin/dashboard')
        const data = unwrapApiResponse(response)
        commit('SET_DASHBOARD_DATA', data)
        return data
      } catch (error) {
        commit('SET_ERROR', error.message)
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },
    
    // 获取统计数据
    async fetchStatistics({ commit }, params = {}) {
      commit('SET_LOADING', true)
      try {
        const response = await api.get('/admin/statistics', { params })
        const data = unwrapApiResponse(response)
        commit('SET_STATISTICS', data)
        return data
      } catch (error) {
        commit('SET_ERROR', error.message)
        throw error
      } finally {
        commit('SET_LOADING', false)
      }
    },
    
    // 获取模型状态
    async fetchModelStatus({ commit }) {
      try {
        const response = await api.get('/navigation/model-status')
        const data = unwrapApiResponse(response)
        commit('SET_MODEL_STATUS', data)
        return data
      } catch (error) {
        commit('SET_ERROR', error.message)
        throw error
      }
    },

    // 清除错误
    clearError({ commit }) {
      commit('CLEAR_ERROR')
    }
  }
})
