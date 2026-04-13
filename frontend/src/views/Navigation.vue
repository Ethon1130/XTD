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
<!--          <button class="plain-button" @click="toggleTraffic">-->
<!--            {{ showTraffic ? '隐藏拥堵点' : '显示拥堵点' }}-->
<!--          </button>-->
<!--          <button class="plain-button edit-button" :class="{ active: editMode }" @click="toggleEditMode">-->
<!--            {{ editMode ? '关闭微调' : '手动微调' }}-->
<!--          </button>-->
<!--          <button class="plain-button" @click="copyCurrentRoute">-->
<!--            复制坐标-->
<!--          </button>-->
        </div>

        <div class="schematic-map">
          <div ref="mapContainer" class="real-map"></div>
          <div v-if="mapError" class="map-error">
            地图瓦片暂时不可用，请检查网络；路线规划图层仍可用于演示。
          </div>
          <div v-if="editMode" class="edit-tip">
            拖动蓝色编号点调整路线，复制坐标后发给我即可固定。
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
          <button class="copy-button" @click="copyCurrentRoute">复制当前路线坐标</button>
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
        origin: '艺术学院',
        destination: '一号体育场'
      },
      isPlanning: false,
      showTraffic: true,
      map: null,
      mapReady: false,
      mapError: false,
      mapMarkers: [],
      routeControlMarkers: [],
      editMode: true,
      trafficPoints: {
        danger: [104.0018, 30.5579],
        warning: [103.9968, 30.5627]
      },
      preference: '顺时针过桥',
      selectedRouteKey: 'clockwiseBridge',
      preferences: ['顺时针过桥', '顺时针沿河', '逆时针路线'],
      routeOptions: [
        {
          key: 'clockwiseBridge',
          name: '顺时针过桥路线',
          time: '17 分钟',
          distance: '3.4 km',
          saving: '6 分钟',
          reason: '沿南侧道路绕行，通过白石桥过河',
          detail: '从西侧入口出发后沿校内道路向南绕行，在白石桥位置过河，再接入图书馆方向，不直接跨越江安河。',
          coordinates: [
              [103.9896, 30.5607],
              [103.992274, 30.559834],
              [103.99245, 30.558908],
              [103.993642, 30.557392],
              [103.995949, 30.557939],
              [103.997689, 30.558343],
              [103.998764, 30.55852],
              [103.999018, 30.557695],
              [104.00285, 30.560102],
              [104.0037, 30.5595]
          ]
        },
        {
          key: 'clockwiseRiver',
          name: '顺时针沿河路线',
          time: '18 分钟',
          distance: '3.7 km',
          saving: '5 分钟',
          reason: '沿江安河北侧道路绕行',
          detail: '贴着不高山上方与江安河北侧道路行进，经过桥位后转入东侧道路，绕行更自然，展示沿河道路规划效果。',
          coordinates: [
            [103.9896, 30.5607],
            [103.990698, 30.560117],
            [103.992414, 30.55991],
            [103.993291, 30.56176],
            [103.995008, 30.562437],
            [103.997911, 30.562796],
            [103.999473, 30.562861],
            [104.00117, 30.561165],
            [104.0037, 30.5595]
          ]
        },
        {
          key: 'counterclockwise',
          name: '逆时针备选路线',
          time: '20 分钟',
          distance: '4.0 km',
          saving: '拥堵风险低',
          reason: '沿外圈道路绕行，避开拥堵点',
          detail: '从西侧入口向外圈绕行，再从东侧道路接近终点；路线更长，但通行冲突更少。',
          coordinates: [
              [103.9896, 30.5607],
              [103.98955, 30.559905],
              [103.990024, 30.558182],
              [103.990346, 30.558051],
              [103.990465, 30.557161],
              [103.991312, 30.556183],
              [103.993007, 30.557324],
              [103.993915, 30.557411],
              [103.994378, 30.556862],
              [103.996533, 30.556015],
              [103.998909, 30.557576],
              [103.999034, 30.557182],
              [103.999247, 30.557321],
              [103.999627, 30.557257],
              [104.003456, 30.55972]
          ]
        }
      ],
      reasons: [
        { title: '道路约束', desc: '候选线路沿校区道路折线连接，避开湖区、绿地和建筑区域。' },
        { title: '桥梁通行', desc: '顺时针路线在桥位过河，不直接跨越江安河水域。' },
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
    },
    editMode() {
      this.renderRouteControls()
    }
  },
  mounted() {
    this.initMap()
  },
  beforeUnmount() {
    this.clearMarkers()
    this.clearRouteControls()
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
        this.renderRouteControls()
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
            'line-color': route.key === 'counterclockwise' ? '#10b981' : route.key === 'clockwiseRiver' ? '#06b6d4' : '#64748b',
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
      const candidateSource = this.map.getSource(`candidate-${this.selectedRoute.key}`)
      if (candidateSource) candidateSource.setData(this.lineData(this.selectedRoute.coordinates))
      this.fitRouteBounds(this.selectedRoute.coordinates)
      this.renderMarkers()
      this.renderRouteControls()
    },
    refreshCurrentRouteSource() {
      if (!this.mapReady || !this.map) return
      const data = this.lineData(this.selectedRoute.coordinates)
      const source = this.map.getSource('selected-route')
      if (source) source.setData(data)
      const candidateSource = this.map.getSource(`candidate-${this.selectedRoute.key}`)
      if (candidateSource) candidateSource.setData(data)
      this.renderMarkers()
    },
    fitRouteBounds(coordinates) {
      const bounds = coordinates.reduce((box, coord) => box.extend(coord), new mapboxgl.LngLatBounds(coordinates[0], coordinates[0]))
      this.map.fitBounds(bounds, {
        padding: { top: 90, right: 120, bottom: 80, left: 90 },
        duration: 450
      })
    },
    createMarker(label, className, coordinates, options = {}) {
      const el = document.createElement('div')
      el.className = `map-marker ${className}`
      el.textContent = label
      return new mapboxgl.Marker({ element: el, draggable: !!options.draggable })
        .setLngLat(coordinates)
        .addTo(this.map)
    },
    clearMarkers() {
      this.mapMarkers.forEach((marker) => marker.remove())
      this.mapMarkers = []
    },
    clearRouteControls() {
      this.routeControlMarkers.forEach((marker) => marker.remove())
      this.routeControlMarkers = []
    },
    renderMarkers() {
      if (!this.mapReady || !this.map) return
      this.clearMarkers()
      const coords = this.selectedRoute.coordinates
      const startMarker = this.createMarker('起', 'start', coords[0], { draggable: this.editMode })
      startMarker.on('drag', () => this.updateEndpointFromMarker(startMarker, 'start'))
      startMarker.on('dragend', () => this.updateEndpointFromMarker(startMarker, 'start'))
      this.mapMarkers.push(startMarker)

      const endMarker = this.createMarker('终', 'end', coords[coords.length - 1], { draggable: this.editMode })
      endMarker.on('drag', () => this.updateEndpointFromMarker(endMarker, 'end'))
      endMarker.on('dragend', () => this.updateEndpointFromMarker(endMarker, 'end'))
      this.mapMarkers.push(endMarker)

      if (this.showTraffic) {
        const dangerMarker = this.createMarker('堵', 'danger', this.trafficPoints.danger, { draggable: this.editMode })
        dangerMarker.on('drag', () => this.updateTrafficPointFromMarker(dangerMarker, 'danger'))
        dangerMarker.on('dragend', () => this.updateTrafficPointFromMarker(dangerMarker, 'danger'))
        this.mapMarkers.push(dangerMarker)

        const warningMarker = this.createMarker('慢', 'warning', this.trafficPoints.warning, { draggable: this.editMode })
        warningMarker.on('drag', () => this.updateTrafficPointFromMarker(warningMarker, 'warning'))
        warningMarker.on('dragend', () => this.updateTrafficPointFromMarker(warningMarker, 'warning'))
        this.mapMarkers.push(warningMarker)
      }
    },
    updateEndpointFromMarker(marker, type) {
      const lngLat = marker.getLngLat()
      const coordinate = [Number(lngLat.lng.toFixed(6)), Number(lngLat.lat.toFixed(6))]
      const coords = this.selectedRoute.coordinates
      if (type === 'start') {
        coords.splice(0, 1, coordinate)
      } else {
        coords.splice(coords.length - 1, 1, coordinate)
      }
      this.refreshCurrentRouteSource()
      this.renderRouteControls()
    },
    updateTrafficPointFromMarker(marker, key) {
      const lngLat = marker.getLngLat()
      this.trafficPoints[key] = [Number(lngLat.lng.toFixed(6)), Number(lngLat.lat.toFixed(6))]
    },
    renderRouteControls() {
      if (!this.mapReady || !this.map) return
      this.clearRouteControls()
      if (!this.editMode) return

      this.selectedRoute.coordinates.forEach((coord, index) => {
        const el = document.createElement('div')
        el.className = 'route-control-marker'
        el.textContent = String(index + 1)

        const marker = new mapboxgl.Marker({ element: el, draggable: true })
          .setLngLat(coord)
          .addTo(this.map)

        marker.on('drag', () => {
          const lngLat = marker.getLngLat()
          this.selectedRoute.coordinates.splice(index, 1, [
            Number(lngLat.lng.toFixed(6)),
            Number(lngLat.lat.toFixed(6))
          ])
          this.refreshCurrentRouteSource()
        })

        marker.on('dragend', () => {
          const lngLat = marker.getLngLat()
          this.selectedRoute.coordinates.splice(index, 1, [
            Number(lngLat.lng.toFixed(6)),
            Number(lngLat.lat.toFixed(6))
          ])
          this.refreshCurrentRouteSource()
        })

        this.routeControlMarkers.push(marker)
      })
    },
    planRoute() {
      if (!this.routeForm.origin || !this.routeForm.destination) {
        this.$message.warning('请输入起点和终点')
        return
      }

      this.isPlanning = true
      window.setTimeout(() => {
        if (this.preference === '逆时针路线') {
          this.selectedRouteKey = 'counterclockwise'
        } else if (this.preference === '顺时针沿河') {
          this.selectedRouteKey = 'clockwiseRiver'
        } else {
          this.selectedRouteKey = 'clockwiseBridge'
        }
        this.isPlanning = false
        this.$message.success('路线规划完成')
      }, 600)
    },
    toggleTraffic() {
      this.showTraffic = !this.showTraffic
    },
    toggleEditMode() {
      this.editMode = !this.editMode
    },
    async copyCurrentRoute() {
      const payload = {
        key: this.selectedRoute.key,
        name: this.selectedRoute.name,
        coordinates: this.selectedRoute.coordinates,
        trafficPoints: this.trafficPoints
      }
      const text = JSON.stringify(payload, null, 2)

      try {
        await navigator.clipboard.writeText(text)
        this.$message.success('当前路线坐标已复制')
      } catch (error) {
        console.log(text)
        this.$message.warning('浏览器限制复制，坐标已输出到控制台')
      }
    }
  }
}
</script>

<style scoped lang="scss">
.route-page {
  min-height: 100vh;
  color: var(--text-primary);
  background: transparent;
  padding: 20px;
}

.page-header {
  height: 78px;
  display: grid;
  grid-template-columns: 180px 1fr 180px;
  align-items: center;
  gap: 18px;
  padding: 0 28px;
  background: var(--bg-card);
  border: 1px solid var(--border-glow);
  border-radius: var(--radius-xl);
  margin-bottom: 16px;
  box-shadow: var(--shadow-ambient);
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
  color: var(--text-secondary);
  background: rgba(129, 153, 255, 0.11);
  border: 1px solid var(--border-glow);
}

.edit-button.active {
  color: #ffffff;
  background: #2563eb;
  border-color: #2563eb;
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
    color: var(--brand-cyan);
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
  color: #031c18;
  background: var(--brand-success);
  border: 0;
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
  min-height: calc(100vh - 120px);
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
  border: 1px solid var(--border-glow);
  border-radius: var(--radius-lg);
  background: var(--bg-card);
  box-shadow: var(--shadow-ambient);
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
  border-radius: var(--radius-md);
  border: 1px solid var(--border-glow);
  background:
    linear-gradient(rgba(8, 13, 32, 0.26), rgba(8, 13, 32, 0.26)),
    #081028;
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

.edit-tip {
  position: absolute;
  left: 24px;
  top: 24px;
  z-index: 3;
  max-width: 360px;
  padding: 12px 14px;
  border-radius: 8px;
  color: #1d4ed8;
  background: rgba(239, 246, 255, 0.94);
  border: 1px solid #93c5fd;
  font-weight: 800;
  line-height: 1.6;
}

.recommend-card {
  position: absolute;
  z-index: 2;
  right: 20px;
  top: 88px;
  width: min(280px, calc(100% - 40px));
  padding: 14px;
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
    margin: 6px 0 6px;
    font-size: 18px;
  }

  p {
    margin: 0;
    color: #64748b;
    font-size: 13px;
    line-height: 1.55;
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

:deep(.route-control-marker) {
  width: 28px;
  height: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 3px solid #ffffff;
  border-radius: 999px;
  color: #ffffff;
  background: #2563eb;
  font-size: 13px;
  font-weight: 900;
  cursor: grab;
  box-shadow: 0 10px 22px rgba(37, 99, 235, 0.34);
}

:deep(.route-control-marker:active) {
  cursor: grabbing;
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

.copy-button {
  width: 100%;
  height: 42px;
  margin-top: 14px;
  border: 0;
  border-radius: 8px;
  color: #ffffff;
  background: #0f172a;
  font: inherit;
  font-weight: 900;
  cursor: pointer;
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
