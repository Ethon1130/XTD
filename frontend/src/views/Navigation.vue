<template>
  <main class="route-page">
    <header class="page-header">
      <button class="plain-button back-button" @click="goHome">
        <el-icon><ArrowLeft /></el-icon>
        返回首页
      </button>

      <div class="brand-title">
        <span>智能导航系统</span>
        <strong>信达通</strong>
      </div>

      <div class="status-badge">
        <i></i>
        路线规划演示
      </div>
    </header>

    <section class="route-layout">
      <aside class="query-panel">
        <section class="panel-card">
          <div class="section-title">
            <span>01</span>
            <strong>规划条件</strong>
          </div>

          <label>起点</label>
          <el-input v-model="routeForm.origin" size="large" placeholder="请输入起点" />

          <label>终点</label>
          <el-input v-model="routeForm.destination" size="large" placeholder="请输入终点" />

          <div class="preference-grid">
            <button
              v-for="item in preferences"
              :key="item"
              :class="{ active: preference === item }"
              @click="preference = item"
            >
              {{ item }}
            </button>
          </div>

          <button class="primary-button" @click="planRoute">
            {{ isPlanning ? '正在规划...' : '计算推荐路线' }}
          </button>
        </section>

        <section class="panel-card">
          <div class="section-title">
            <span>02</span>
            <strong>候选路线</strong>
          </div>

          <button
            v-for="route in routeOptions"
            :key="route.key"
            :class="['route-option', { active: selectedRouteKey === route.key }]"
            @click="selectedRouteKey = route.key"
          >
            <span>{{ route.name }}</span>
            <strong>{{ route.time }} · {{ route.distance }}</strong>
            <em>{{ route.reason }}</em>
          </button>
        </section>
      </aside>

      <section class="map-board">
        <div class="board-heading">
          <div>
            <span>Route Planning View</span>
            <strong>真实地图路线规划</strong>
          </div>
          <button class="plain-button" @click="toggleTraffic">
            {{ showTraffic ? '隐藏拥堵点' : '显示拥堵点' }}
          </button>
        </div>

        <div class="schematic-map">
          <div ref="mapContainer" class="real-map"></div>
          <div v-if="mapError" class="map-error">
            地图瓦片暂时不可用，请检查网络；路线规划图层仍可用于演示。
          </div>

          <div class="recommend-card">
            <span>AI 推荐</span>
            <strong>{{ selectedRoute.name }}</strong>
            <p>{{ selectedRoute.detail }}</p>
          </div>
        </div>
      </section>

      <aside class="result-panel">
        <section class="result-card highlight">
          <span>推荐方案</span>
          <strong>{{ selectedRoute.name }}</strong>
          <p>{{ selectedRoute.detail }}</p>
        </section>

        <section class="result-card metrics-card">
          <span>规划结果</span>
          <div class="metric-row">
            <strong>{{ selectedRoute.time }}</strong>
            <em>预计时间</em>
          </div>
          <div class="metric-row">
            <strong>{{ selectedRoute.distance }}</strong>
            <em>路线距离</em>
          </div>
          <div class="metric-row">
            <strong>{{ selectedRoute.saving }}</strong>
            <em>预计节省</em>
          </div>
        </section>

        <section class="result-card">
          <span>规划依据</span>
          <div class="reason-list">
            <div v-for="item in reasons" :key="item.title">
              <strong>{{ item.title }}</strong>
              <p>{{ item.desc }}</p>
            </div>
          </div>
        </section>
      </aside>
    </section>
  </main>
</template>

<script>
import { ArrowLeft } from '@element-plus/icons-vue'
import mapboxgl from 'mapbox-gl'
import 'mapbox-gl/dist/mapbox-gl.css'

export default {
  name: 'Navigation',
  components: {
    ArrowLeft
  },
  data() {
    return {
      routeForm: {
        origin: '北门',
        destination: '图书馆'
      },
      isPlanning: false,
      showTraffic: true,
      map: null,
      mapReady: false,
      mapError: false,
      mapMarkers: [],
      preference: '避开拥堵',
      selectedRouteKey: 'safe',
      preferences: ['避开拥堵', '时间最短', '步行友好'],
      routeOptions: [
        {
          key: 'safe',
          name: '推荐路线',
          time: '18 分钟',
          distance: '3.6 km',
          saving: '7 分钟',
          reason: '避开拥堵，稳定到达',
          detail: '绕开中段拥堵点，优先走主干道和低冲突路口，适合演示智能规划能力。',
          coordinates: [
            [103.9908, 30.5601],
            [103.9931, 30.5597],
            [103.9954, 30.5592],
            [103.9977, 30.5579],
            [104.0005, 30.5581],
            [104.0027, 30.5592]
          ]
        },
        {
          key: 'fast',
          name: '最快路线',
          time: '15 分钟',
          distance: '3.1 km',
          saving: '4 分钟',
          reason: '距离更短，拥堵风险较高',
          detail: '路线更直接，但经过慢行路段，适合说明系统会在速度和风险之间权衡。',
          coordinates: [
            [103.9908, 30.5601],
            [103.9944, 30.5598],
            [103.9976, 30.5594],
            [104.0005, 30.5584],
            [104.0027, 30.5592]
          ]
        },
        {
          key: 'smooth',
          name: '平稳路线',
          time: '21 分钟',
          distance: '4.2 km',
          saving: '拥堵风险低',
          reason: '绕行更远，路况更稳',
          detail: '避开拥堵区域和复杂路口，适合低风险通行场景。',
          coordinates: [
            [103.9908, 30.5601],
            [103.9918, 30.5578],
            [103.9944, 30.5568],
            [103.9982, 30.5571],
            [104.0012, 30.558],
            [104.0027, 30.5592]
          ]
        }
      ],
      reasons: [
        { title: '实时路况', desc: '识别拥堵点和慢行路段，动态调整推荐权重。' },
        { title: '多路线对比', desc: '同时生成推荐、最快、平稳三类候选方案。' },
        { title: '可解释结果', desc: '展示预计时间、距离、节省时间和选择理由。' }
      ]
    }
  },
  computed: {
    selectedRoute() {
      return this.routeOptions.find((item) => item.key === this.selectedRouteKey) || this.routeOptions[0]
    }
  },
  watch: {
    selectedRouteKey() {
      this.updateSelectedRoute()
    },
    showTraffic() {
      this.renderMarkers()
    }
  },
  mounted() {
    this.initMap()
  },
  beforeUnmount() {
    this.clearMarkers()
    if (this.map) {
      this.map.remove()
      this.map = null
    }
  },
  methods: {
    goHome() {
      this.$router.push('/')
    },
    initMap() {
      mapboxgl.accessToken = process.env.VUE_APP_MAPBOX_TOKEN || ''
      this.map = new mapboxgl.Map({
        container: this.$refs.mapContainer,
        style: {
          version: 8,
          sources: {
            osm: {
              type: 'raster',
              tiles: ['https://tile.openstreetmap.org/{z}/{x}/{y}.png'],
              tileSize: 256,
              attribution: '© OpenStreetMap contributors'
            }
          },
          layers: [
            {
              id: 'osm-tiles',
              type: 'raster',
              source: 'osm'
            }
          ]
        },
        center: [103.9973, 30.5587],
        zoom: 15.1,
        minZoom: 12,
        maxZoom: 18
      })

      this.map.addControl(new mapboxgl.NavigationControl({ showCompass: false }), 'top-right')
      this.map.on('load', () => {
        this.mapReady = true
        this.addRouteLayers()
        this.updateSelectedRoute()
        this.renderMarkers()
      })
      this.map.on('error', () => {
        this.mapError = true
      })
    },
    lineData(coordinates) {
      return {
        type: 'Feature',
        properties: {},
        geometry: {
          type: 'LineString',
          coordinates
        }
      }
    },
    addRouteLayers() {
      if (!this.mapReady || !this.map) return

      this.routeOptions.forEach((route) => {
        this.map.addSource(`candidate-${route.key}`, {
          type: 'geojson',
          data: this.lineData(route.coordinates)
        })

        this.map.addLayer({
          id: `candidate-${route.key}`,
          type: 'line',
          source: `candidate-${route.key}`,
          paint: {
            'line-color': route.key === 'fast' ? '#f59e0b' : route.key === 'smooth' ? '#10b981' : '#64748b',
            'line-width': 5,
            'line-opacity': 0.45,
            'line-dasharray': [2, 2]
          },
          layout: {
            'line-cap': 'round',
            'line-join': 'round'
          }
        })
      })

      this.map.addSource('selected-route', {
        type: 'geojson',
        data: this.lineData(this.selectedRoute.coordinates)
      })
      this.map.addLayer({
        id: 'selected-route-glow',
        type: 'line',
        source: 'selected-route',
        paint: {
          'line-color': '#2563eb',
          'line-width': 14,
          'line-opacity': 0.24
        },
        layout: {
          'line-cap': 'round',
          'line-join': 'round'
        }
      })
      this.map.addLayer({
        id: 'selected-route',
        type: 'line',
        source: 'selected-route',
        paint: {
          'line-color': '#2563eb',
          'line-width': 6,
          'line-opacity': 0.95
        },
        layout: {
          'line-cap': 'round',
          'line-join': 'round'
        }
      })
    },
    updateSelectedRoute() {
      if (!this.mapReady || !this.map) return
      const source = this.map.getSource('selected-route')
      if (source) source.setData(this.lineData(this.selectedRoute.coordinates))
      this.fitRouteBounds(this.selectedRoute.coordinates)
      this.renderMarkers()
    },
    fitRouteBounds(coordinates) {
      const bounds = coordinates.reduce((box, coord) => box.extend(coord), new mapboxgl.LngLatBounds(coordinates[0], coordinates[0]))
      this.map.fitBounds(bounds, {
        padding: { top: 90, right: 120, bottom: 80, left: 90 },
        duration: 450
      })
    },
    createMarker(label, className, coordinates) {
      const el = document.createElement('div')
      el.className = `map-marker ${className}`
      el.textContent = label
      return new mapboxgl.Marker({ element: el }).setLngLat(coordinates).addTo(this.map)
    },
    clearMarkers() {
      this.mapMarkers.forEach((marker) => marker.remove())
      this.mapMarkers = []
    },
    renderMarkers() {
      if (!this.mapReady || !this.map) return
      this.clearMarkers()
      const coords = this.selectedRoute.coordinates
      this.mapMarkers.push(this.createMarker('起', 'start', coords[0]))
      this.mapMarkers.push(this.createMarker('终', 'end', coords[coords.length - 1]))

      if (this.showTraffic) {
        this.mapMarkers.push(this.createMarker('堵', 'danger', [104.0005, 30.5584]))
        this.mapMarkers.push(this.createMarker('慢', 'warning', [103.9976, 30.5594]))
      }
    },
    planRoute() {
      if (!this.routeForm.origin || !this.routeForm.destination) {
        this.$message.warning('请输入起点和终点')
        return
      }

      this.isPlanning = true
      window.setTimeout(() => {
        this.selectedRouteKey = this.preference === '时间最短' ? 'fast' : this.preference === '步行友好' ? 'smooth' : 'safe'
        this.isPlanning = false
        this.$message.success('路线规划完成')
      }, 600)
    },
    toggleTraffic() {
      this.showTraffic = !this.showTraffic
    }
  }
}
</script>

<style scoped lang="scss">
.route-page {
  min-height: 100vh;
  color: #0f172a;
  background: #f8fafc;
}

.page-header {
  height: 72px;
  display: grid;
  grid-template-columns: 180px 1fr 180px;
  align-items: center;
  gap: 18px;
  padding: 0 28px;
  background: #ffffff;
  border-bottom: 1px solid #e2e8f0;
}

.plain-button,
.primary-button,
.preference-grid button,
.route-option {
  border: 0;
  font: inherit;
  cursor: pointer;
}

.plain-button {
  height: 38px;
  padding: 0 14px;
  border-radius: 8px;
  color: #334155;
  background: #f8fafc;
  border: 1px solid #cbd5e1;
}

.back-button {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  justify-self: start;
  background: transparent;
  border-color: transparent;
  color: #475569;
}

.brand-title {
  text-align: center;

  span {
    display: block;
    color: #2563eb;
    font-size: 13px;
    font-weight: 800;
  }

  strong {
    display: block;
    margin-top: 4px;
    font-size: 26px;
    letter-spacing: 0;
  }
}

.status-badge {
  justify-self: end;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 9px 12px;
  color: #047857;
  background: #ecfdf5;
  border: 1px solid #bbf7d0;
  border-radius: 999px;
  font-weight: 800;

  i {
    width: 8px;
    height: 8px;
    border-radius: 999px;
    background: #10b981;
  }
}

.route-layout {
  min-height: calc(100vh - 72px);
  display: grid;
  grid-template-columns: 340px minmax(560px, 1fr) 320px;
  gap: 18px;
  padding: 18px;
}

.query-panel,
.result-panel {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.panel-card,
.map-board,
.result-card {
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  background: #ffffff;
  box-shadow: 0 16px 36px rgba(15, 23, 42, 0.08);
}

.panel-card,
.result-card {
  padding: 20px;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 18px;

  span {
    width: 30px;
    height: 30px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 8px;
    color: #ffffff;
    background: #2563eb;
    font-size: 12px;
    font-weight: 900;
  }

  strong {
    font-size: 20px;
  }
}

.panel-card label {
  display: block;
  margin: 16px 0 8px;
  color: #475569;
  font-weight: 800;
}

.preference-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
  margin-top: 18px;

  button {
    min-height: 40px;
    border-radius: 8px;
    color: #475569;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    font-weight: 700;
  }

  .active {
    color: #ffffff;
    background: #2563eb;
    border-color: #2563eb;
  }
}

.primary-button {
  width: 100%;
  height: 48px;
  margin-top: 18px;
  border-radius: 8px;
  color: #ffffff;
  background: #2563eb;
  font-weight: 900;
  box-shadow: 0 14px 26px rgba(37, 99, 235, 0.22);
}

.route-option {
  width: 100%;
  display: block;
  margin-bottom: 10px;
  padding: 14px;
  border-radius: 8px;
  text-align: left;
  background: #f8fafc;
  border: 1px solid #e2e8f0;

  span,
  strong,
  em {
    display: block;
  }

  span {
    color: #0f172a;
    font-weight: 900;
  }

  strong {
    margin-top: 6px;
    color: #2563eb;
  }

  em {
    margin-top: 6px;
    color: #64748b;
    font-style: normal;
  }
}

.route-option.active {
  background: #eff6ff;
  border-color: #93c5fd;
}

.map-board {
  padding: 16px;
}

.board-heading {
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: space-between;

  span {
    display: block;
    color: #64748b;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 0.12em;
    text-transform: uppercase;
  }

  strong {
    display: block;
    margin-top: 4px;
    font-size: 22px;
  }
}

.schematic-map {
  position: relative;
  min-height: calc(100vh - 168px);
  overflow: hidden;
  border-radius: 8px;
  border: 1px solid #dbeafe;
  background:
    linear-gradient(rgba(248, 250, 252, 0.18), rgba(248, 250, 252, 0.18)),
    #eef6ff;
}

.real-map {
  position: absolute;
  inset: 0;
}

.map-error {
  position: absolute;
  left: 24px;
  bottom: 24px;
  z-index: 3;
  max-width: 360px;
  padding: 12px 14px;
  border-radius: 8px;
  color: #92400e;
  background: rgba(255, 251, 235, 0.94);
  border: 1px solid #fcd34d;
  line-height: 1.6;
}

.recommend-card {
  position: absolute;
  z-index: 2;
  right: 34px;
  top: 116px;
  width: min(360px, calc(100% - 68px));
  padding: 20px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.94);
  border: 1px solid #bfdbfe;
  box-shadow: 0 18px 34px rgba(15, 23, 42, 0.12);

  span {
    color: #2563eb;
    font-weight: 900;
  }

  strong {
    display: block;
    margin: 10px 0 8px;
    font-size: 24px;
  }

  p {
    margin: 0;
    color: #64748b;
    line-height: 1.7;
  }
}

:deep(.map-marker) {
  width: 38px;
  height: 38px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 3px solid #ffffff;
  border-radius: 999px;
  color: #ffffff;
  font-weight: 900;
  box-shadow: 0 14px 28px rgba(15, 23, 42, 0.28);
}

:deep(.map-marker.start) {
  background: #10b981;
}

:deep(.map-marker.end) {
  background: #f59e0b;
}

:deep(.map-marker.danger) {
  background: #ef4444;
}

:deep(.map-marker.warning) {
  background: #f97316;
}

:deep(.mapboxgl-ctrl-bottom-left),
:deep(.mapboxgl-ctrl-bottom-right) {
  font-size: 11px;
}

.result-card {
  span {
    display: block;
    color: #2563eb;
    font-weight: 900;
  }

  strong {
    display: block;
    margin: 10px 0 8px;
    font-size: 22px;
    line-height: 1.35;
  }

  p {
    margin: 0;
    color: #64748b;
    line-height: 1.7;
  }
}

.result-card.highlight {
  background: #eff6ff;
  border-color: #bfdbfe;
}

.metric-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid #e2e8f0;

  strong {
    margin: 0;
    color: #0f172a;
  }

  em {
    color: #64748b;
    font-style: normal;
  }
}

.metric-row:last-child {
  border-bottom: 0;
}

.reason-list {
  display: grid;
  gap: 12px;
  margin-top: 12px;

  div {
    padding: 12px;
    border-radius: 8px;
    background: #f8fafc;
  }

  strong {
    margin: 0 0 6px;
    font-size: 16px;
  }
}

@media (max-width: 1180px) {
  .route-layout {
    grid-template-columns: 320px 1fr;
  }

  .result-panel {
    grid-column: 1 / -1;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 860px) {
  .page-header,
  .route-layout,
  .result-panel {
    grid-template-columns: 1fr;
  }

  .page-header {
    height: auto;
    padding: 16px 20px;
  }

  .brand-title {
    text-align: left;
  }

  .status-badge {
    justify-self: start;
  }
}
</style>
