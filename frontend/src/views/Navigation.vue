<template>
  <div class="navigation">
    <el-header class="header">
      <div class="header-content">
        <div class="logo">
          <el-button @click="goHome" text>
            <el-icon><ArrowLeft /></el-icon>
            返回首页
          </el-button>
        </div>
        <h2>智能导航</h2>
      </div>
    </el-header>

    <div class="navigation-layout">
      <aside class="navigation-panel">
        <el-card class="route-card">
          <template #header>
            <div class="card-header">
              <el-icon><Location /></el-icon>
              <span>路径规划</span>
            </div>
          </template>

          <el-form :model="routeForm" label-width="80px">
            <el-form-item label="起点">
              <el-input
                v-model="routeForm.origin"
                placeholder="请输入起点地址"
                :prefix-icon="Location"
                @focus="onLocationInput('origin')"
              />
            </el-form-item>

            <el-form-item label="终点">
              <el-input
                v-model="routeForm.destination"
                placeholder="请输入终点地址"
                :prefix-icon="Location"
                @focus="onLocationInput('destination')"
              />
            </el-form-item>

            <el-form-item>
              <el-button
                type="primary"
                @click="handleCalculateRoute"
                :loading="loading"
                style="width: 100%"
              >
                计算路径
              </el-button>
            </el-form-item>
          </el-form>
        </el-card>

        <el-card v-if="currentRoute" class="route-info-card">
          <template #header>
            <div class="card-header">
              <el-icon><Guide /></el-icon>
              <span>路径信息</span>
            </div>
          </template>

          <div class="route-info">
            <div class="info-item">
              <span class="label">距离:</span>
              <span class="value">{{ currentRoute.distance }} km</span>
            </div>
            <div class="info-item">
              <span class="label">预计时间:</span>
              <span class="value">{{ currentRoute.estimated_time }} 分钟</span>
            </div>
            <div class="info-item">
              <span class="label">路况:</span>
              <el-tag :type="getTrafficType(currentRoute.traffic_conditions)">
                {{ currentRoute.traffic_conditions }}
              </el-tag>
            </div>
            <div class="info-item">
              <span class="label">策略来源:</span>
              <el-tag :type="currentRoute.strategy_source === 'ai_model' ? 'success' : 'warning'">
                {{ currentRoute.strategy_source === 'ai_model' ? 'AI模型' : '降级策略' }}
              </el-tag>
            </div>
            <div
              v-if="currentRoute.model_confidence !== null && currentRoute.model_confidence !== undefined"
              class="info-item"
            >
              <span class="label">模型置信度:</span>
              <span class="value">{{ formatConfidence(currentRoute.model_confidence) }}</span>
            </div>
            <div v-if="currentRoute.fallback_reason" class="info-item fallback-item">
              <span class="label">降级原因:</span>
              <span class="value">{{ currentRoute.fallback_reason }}</span>
            </div>
          </div>
        </el-card>

        <el-card class="history-card">
          <template #header>
            <div class="card-header">
              <el-icon><Clock /></el-icon>
              <span>历史记录</span>
            </div>
          </template>

          <div class="history-list">
            <div
              v-for="item in navigationHistory.slice(0, 5)"
              :key="item.route_id"
              class="history-item"
              @click="selectHistoryRoute(item)"
            >
              <div class="history-route">
                <div class="route-point">起点: {{ formatAddress(item.origin) }}</div>
                <div class="route-point">终点: {{ formatAddress(item.destination) }}</div>
              </div>
              <div class="history-time">
                {{ formatTime(item.created_at) }}
              </div>
            </div>
          </div>
        </el-card>
      </aside>

      <main class="map-section">
        <div class="map-container">
          <div id="map" class="map"></div>

          <div class="map-controls">
            <el-button-group>
              <el-button @click="centerMap">
                <el-icon><Aim /></el-icon>
              </el-button>
              <el-button @click="toggleTraffic">
                <el-icon><View /></el-icon>
                路况
              </el-button>
            </el-button-group>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script>
import { ArrowLeft, Location, Guide, Clock, Aim, View } from '@element-plus/icons-vue'
import mapboxgl from 'mapbox-gl'
import { mapActions, mapState } from 'vuex'

export default {
  name: 'Navigation',
  components: {
    ArrowLeft,
    Location,
    Guide,
    Clock,
    Aim,
    View
  },
  data() {
    return {
      routeForm: {
        origin: '',
        destination: ''
      },
      map: null,
      mapReady: false,
      markers: [],
      showTraffic: false
    }
  },
  computed: {
    ...mapState(['currentRoute', 'navigationHistory', 'loading', 'roadNetwork', 'trafficData'])
  },
  mounted() {
    this.initMap()
    this.fetchInitialData()
  },
  beforeUnmount() {
    if (this.map) {
      this.map.remove()
    }
  },
  methods: {
    ...mapActions({
      fetchRoadNetworkAction: 'fetchRoadNetwork',
      fetchTrafficDataAction: 'fetchTrafficData',
      calculateRouteAction: 'calculateRoute',
      fetchNavigationHistoryAction: 'fetchNavigationHistory',
      fetchModelStatusAction: 'fetchModelStatus'
    }),
    goHome() {
      this.$router.push('/')
    },
    initMap() {
      mapboxgl.accessToken = process.env.VUE_APP_MAPBOX_TOKEN || ''
      this.map = new mapboxgl.Map({
        container: 'map',
        style: 'mapbox://styles/mapbox/streets-v11',
        center: [116.3974, 39.9093],
        zoom: 12
      })

      this.map.addControl(new mapboxgl.NavigationControl())
      this.map.addControl(new mapboxgl.ScaleControl())
      this.map.on('load', () => {
        this.mapReady = true
        this.updateMapData()
      })
    },
    async fetchInitialData() {
      try {
        await Promise.all([
          this.fetchRoadNetworkAction(),
          this.fetchTrafficDataAction(),
          this.fetchNavigationHistoryAction(),
          this.fetchModelStatusAction()
        ])
        this.updateMapData()
      } catch (error) {
        console.error('获取初始数据失败:', error)
        this.$message.error('获取地图数据失败')
      }
    },
    updateMapData() {
      if (!this.map || !this.mapReady) return
      if (this.roadNetwork.length > 0) this.addRoadNetworkLayer()
      if (this.trafficData.length > 0) this.addTrafficLayer()
    },
    addRoadNetworkLayer() {
      const roadFeatures = this.roadNetwork.map((road) => ({
        type: 'Feature',
        properties: {
          road_type: road.road_type,
          speed_limit: road.speed_limit
        },
        geometry: road.coordinates
      }))

      const geoJsonData = {
        type: 'FeatureCollection',
        features: roadFeatures
      }

      if (this.map.getSource('road-network')) {
        this.map.getSource('road-network').setData(geoJsonData)
      } else {
        this.map.addSource('road-network', {
          type: 'geojson',
          data: geoJsonData
        })
      }

      if (!this.map.getLayer('road-network-layer')) {
        this.map.addLayer({
          id: 'road-network-layer',
          type: 'line',
          source: 'road-network',
          paint: {
            'line-color': '#409EFF',
            'line-width': 2,
            'line-opacity': 0.8
          }
        })
      }
    },
    addTrafficLayer() {
      const trafficFeatures = this.trafficData.map((traffic) => ({
        type: 'Feature',
        properties: {
          traffic_density: traffic.traffic_density,
          average_speed: traffic.average_speed
        },
        geometry: traffic.location
      }))

      const geoJsonData = {
        type: 'FeatureCollection',
        features: trafficFeatures
      }

      if (this.map.getSource('traffic-data')) {
        this.map.getSource('traffic-data').setData(geoJsonData)
      } else {
        this.map.addSource('traffic-data', {
          type: 'geojson',
          data: geoJsonData
        })
      }

      if (!this.map.getLayer('traffic-layer')) {
        this.map.addLayer({
          id: 'traffic-layer',
          type: 'circle',
          source: 'traffic-data',
          paint: {
            'circle-radius': 8,
            'circle-color': [
              'interpolate',
              ['linear'],
              ['get', 'traffic_density'],
              0, '#67C23A',
              0.5, '#E6A23C',
              1, '#F56C6C'
            ],
            'circle-opacity': 0.7
          }
        })
      }
    },
    onLocationInput(type) {
      console.log('输入位置:', type)
    },
    async handleCalculateRoute() {
      if (!this.routeForm.origin || !this.routeForm.destination) {
        this.$message.warning('请输入起点和终点')
        return
      }

      try {
        const routeData = {
          origin: { lat: 39.9093, lng: 116.3974, address: this.routeForm.origin },
          destination: { lat: 39.9193, lng: 116.4074, address: this.routeForm.destination },
          use_ai: true
        }

        await this.calculateRouteAction(routeData)
        this.displayRoute()
        this.$message.success('路径计算完成')
      } catch (error) {
        console.error('路径计算失败:', error)
        this.$message.error('路径计算失败')
      }
    },
    displayRoute() {
      if (!this.currentRoute || !this.map) return

      if (this.map.getLayer('route-layer')) {
        this.map.removeLayer('route-layer')
      }
      if (this.map.getSource('route-source')) {
        this.map.removeSource('route-source')
      }

      this.clearMarkers()
      const originMarker = new mapboxgl.Marker({ color: '#67C23A' })
        .setLngLat([this.currentRoute.origin.lng, this.currentRoute.origin.lat])
        .addTo(this.map)

      const destinationMarker = new mapboxgl.Marker({ color: '#F56C6C' })
        .setLngLat([this.currentRoute.destination.lng, this.currentRoute.destination.lat])
        .addTo(this.map)

      this.markers = [originMarker, destinationMarker]
      const routeCoordinates = this.currentRoute.waypoints.map((point) => [point.lng, point.lat])

      this.map.addSource('route-source', {
        type: 'geojson',
        data: {
          type: 'Feature',
          properties: {},
          geometry: {
            type: 'LineString',
            coordinates: routeCoordinates
          }
        }
      })

      this.map.addLayer({
        id: 'route-layer',
        type: 'line',
        source: 'route-source',
        layout: {
          'line-join': 'round',
          'line-cap': 'round'
        },
        paint: {
          'line-color': '#409EFF',
          'line-width': 6,
          'line-opacity': 0.8
        }
      })

      const bounds = new mapboxgl.LngLatBounds()
      routeCoordinates.forEach((coord) => bounds.extend(coord))
      this.map.fitBounds(bounds, { padding: 100 })
    },
    clearMarkers() {
      this.markers.forEach((marker) => marker.remove())
      this.markers = []
    },
    centerMap() {
      if (this.map) {
        this.map.flyTo({
          center: [116.3974, 39.9093],
          zoom: 12
        })
      }
    },
    toggleTraffic() {
      this.showTraffic = !this.showTraffic
      if (!this.map) return
      const visibility = this.showTraffic ? 'visible' : 'none'
      if (this.map.getLayer('traffic-layer')) {
        this.map.setLayoutProperty('traffic-layer', 'visibility', visibility)
      }
    },
    selectHistoryRoute(route) {
      this.routeForm.origin = this.formatAddress(route.origin)
      this.routeForm.destination = this.formatAddress(route.destination)
      this.$store.commit('SET_CURRENT_ROUTE', route)
      this.displayRoute()
    },
    getTrafficType(condition) {
      const types = {
        smooth: 'success',
        moderate: 'warning',
        congested: 'danger'
      }
      return types[condition] || 'info'
    },
    formatAddress(location) {
      if (!location) return '--'
      if (location.address) return location.address
      return `${Number(location.lat).toFixed(4)}, ${Number(location.lng).toFixed(4)}`
    },
    formatConfidence(confidence) {
      const value = Number(confidence)
      if (Number.isNaN(value)) return '--'
      return `${(value * 100).toFixed(1)}%`
    },
    formatTime(timestamp) {
      return new Date(timestamp).toLocaleString('zh-CN')
    }
  }
}
</script>

<style scoped lang="scss">
.navigation {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.header {
  background: white;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  padding: 0;
  height: 64px;
}

.header-content {
  max-width: 100%;
  margin: 0 auto;
  display: flex;
  align-items: center;
  height: 100%;
  padding: 0 20px;

  h2 {
    margin: 0 0 0 auto;
    font-size: 20px;
    color: var(--text-primary);
  }
}

.navigation-layout {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.navigation-panel {
  width: 380px;
  background: var(--background-light);
  padding: 20px;
  overflow-y: auto;
  border-right: 1px solid var(--border-light);
}

.route-card,
.route-info-card,
.history-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  align-items: center;
  font-weight: bold;

  .el-icon {
    margin-right: 8px;
    color: var(--primary-color);
  }
}

.route-info {
  .info-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;

    .label {
      color: var(--text-regular);
    }

    .value {
      font-weight: bold;
      color: var(--text-primary);
    }
  }

  .fallback-item {
    align-items: flex-start;
    gap: 8px;

    .value {
      font-size: 12px;
      color: var(--warning-color, #e6a23c);
      line-height: 1.4;
      text-align: right;
      max-width: 220px;
      word-break: break-word;
    }
  }
}

.history-list {
  max-height: 300px;
  overflow-y: auto;
}

.history-item {
  padding: 12px;
  border: 1px solid var(--border-lighter);
  border-radius: 8px;
  margin-bottom: 8px;
  cursor: pointer;
  transition: background-color 0.3s ease;

  &:hover {
    background-color: var(--background-base);
  }

  .history-route {
    margin-bottom: 8px;

    .route-point {
      font-size: 14px;
      color: var(--text-regular);
      margin-bottom: 4px;
    }
  }

  .history-time {
    font-size: 12px;
    color: var(--text-secondary);
  }
}

.map-section {
  flex: 1;
  position: relative;
}

.map-container {
  height: 100%;
  position: relative;
}

.map {
  width: 100%;
  height: 100%;
}

.map-controls {
  position: absolute;
  top: 20px;
  right: 20px;
  z-index: 1000;

  .el-button-group {
    background: white;
    border-radius: 8px;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  }
}

@media (max-width: 768px) {
  .navigation-layout {
    flex-direction: column;
  }

  .navigation-panel {
    width: 100%;
    height: 40vh;
    border-right: none;
    border-bottom: 1px solid var(--border-light);
  }

  .map-section {
    height: 60vh;
  }
}
</style>
