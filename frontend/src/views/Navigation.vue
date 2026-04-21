<template>
  <main class="route-page">
    <header class="page-header">
      <button class="plain-button back-button" @click="goHome">
        <el-icon><ArrowLeft /></el-icon>
        返回首页
      </button>

      <div class="brand-title">
        <span>信达通 vs 传统算法 · 候选路径对比</span>
        <strong class="mono">OD = 艺术学院 → 一号体育场 · 3 algorithms</strong>
      </div>

      <div class="status-badge mono">
        <i></i>
        XDT-Algo · LIVE
      </div>
    </header>

    <section class="route-layout">
      <aside class="query-panel">
        <section class="panel-card">
          <div class="section-title">
            <span class="mono">01</span>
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
            {{ isPlanning ? '正在规划...' : '执行信达通推理' }}
          </button>
        </section>

        <section class="panel-card">
          <div class="section-title">
            <span class="mono">02</span>
            <strong>候选路径 · 三算法对比</strong>
          </div>

          <button
            v-for="route in routeOptions"
            :key="route.key"
            :class="['route-option', { active: selectedRouteKey === route.key, ours: route.algo === 'XDT' }]"
            @click="selectedRouteKey = route.key"
          >
            <div class="opt-head">
              <span
                class="algo-chip"
                :style="chipStyle(route.algo)"
              >{{ algoMeta(route.algo).label }}</span>
              <span class="opt-name">{{ route.label }}</span>
            </div>
            <div class="opt-stats mono">
              <span>P=<strong>{{ route.sotaProb.toFixed(2) }}</strong></span>
              <span>{{ route.decisionMs }} ms</span>
              <span>{{ route.distanceKm }} km</span>
            </div>
            <em class="opt-reason">{{ route.reason }}</em>
          </button>
        </section>
      </aside>

      <section class="map-board">
        <div class="board-heading">
          <div>
            <span class="mono">Route Comparison View</span>
            <strong>三算法路径同图叠加 · 信达通绿 / CTD 青 / LET 灰</strong>
          </div>
          <div class="board-actions">
            <button class="plain-button" @click="toggleTraffic">
              {{ showTraffic ? '隐藏拥堵点' : '显示拥堵点' }}
            </button>
            <button class="plain-button edit-button" :class="{ active: editMode }" @click="toggleEditMode">
              {{ editMode ? '关闭微调' : '手动微调' }}
            </button>
            <button class="plain-button" @click="copyCurrentRoute">
              复制坐标
            </button>
          </div>
        </div>

        <div class="schematic-map">
          <div ref="mapContainer" class="real-map"></div>
          <div v-if="mapError" class="map-error">
            地图瓦片暂时不可用，请检查网络；路线规划图层仍可用于演示。
          </div>
          <div v-if="editMode" class="edit-tip">
            拖动蓝色编号点调整路线，复制坐标后粘回 routeOptions 即可固化。
          </div>

          <div class="recommend-card">
            <span class="mono">{{ algoMeta(selectedRoute.algo).label }} 推荐</span>
            <strong>{{ selectedRoute.label }}</strong>
            <p>{{ selectedRoute.detail }}</p>
          </div>
        </div>
      </section>

      <aside class="result-panel">
        <section class="result-card highlight">
          <span class="mono">算法对比</span>
          <strong>当前选中 vs 其他候选</strong>
          <div class="cmp-table">
            <div class="cmp-row cmp-head">
              <span>算法</span><span>P(SOTA)</span><span>ETA</span><span>决策</span>
            </div>
            <div
              v-for="route in routeOptions"
              :key="route.key"
              :class="['cmp-row mono', { 'is-ours': route.algo === 'XDT', 'is-active': route.key === selectedRouteKey }]"
            >
              <span class="cmp-algo">{{ algoMeta(route.algo).label }}</span>
              <span>{{ route.sotaProb.toFixed(2) }}</span>
              <span>{{ route.etaMin }} min</span>
              <span>{{ route.decisionMs }} ms</span>
            </div>
          </div>
        </section>

        <section class="result-card gain-card">
          <span class="mono">信达通收益 vs LET</span>
          <div class="gain-row">
            <div class="gain-item">
              <strong class="mono">+{{ gainProbPp }} pp</strong>
              <em>SOTA 概率提升</em>
            </div>
            <div class="gain-item">
              <strong class="mono">{{ gainTimeRatio }}</strong>
              <em>决策耗时倍率</em>
            </div>
          </div>
          <p class="gain-note">
            信达通算法在准时到达概率上较 LET 基线提升 {{ gainProbPp }} 个百分点，决策耗时维持在亚秒级。
          </p>
        </section>

        <section class="result-card">
          <span class="mono">算法说明</span>
          <strong>{{ algoMeta(selectedRoute.algo).label }} · {{ algoMeta(selectedRoute.algo).kind }}</strong>
          <p>{{ algoMeta(selectedRoute.algo).desc }}</p>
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
import { candidateRoutes, defaultTrafficPoints, algorithmByKey } from '@/data/algorithm'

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
      trafficPoints: { ...defaultTrafficPoints },
      preference: '信达通推荐',
      selectedRouteKey: 'clockwiseBridge',
      preferences: ['信达通推荐', 'CTD 沿河', 'LET 基线'],
      routeOptions: candidateRoutes.map((r) => ({ ...r, coordinates: r.coordinates.map((c) => [...c]) }))
    }
  },
  computed: {
    selectedRoute() {
      return this.routeOptions.find((item) => item.key === this.selectedRouteKey) || this.routeOptions[0]
    },
    letRoute() {
      return this.routeOptions.find((r) => r.algo === 'LET') || this.routeOptions[this.routeOptions.length - 1]
    },
    oursRoute() {
      return this.routeOptions.find((r) => r.algo === 'XDT') || this.routeOptions[0]
    },
    gainProbPp() {
      return Math.round((this.oursRoute.sotaProb - this.letRoute.sotaProb) * 100)
    },
    gainTimeRatio() {
      // 信达通 vs DOT 类（用 8300ms 作参照表达数量级）
      const ratio = Math.round(8300 / this.oursRoute.decisionMs)
      return `−${ratio}×`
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
    algoMeta(key) {
      return algorithmByKey[key] || { label: key, kind: '', desc: '' }
    },
    chipStyle(algoKey) {
      const meta = this.algoMeta(algoKey)
      return {
        background: meta.color,
        color: '#fff'
      }
    },
    routeColor(algoKey) {
      const meta = this.algoMeta(algoKey)
      return meta.color || '#64748b'
    },
    routeWidth(algoKey, isSelected) {
      const base = algoKey === 'XDT' ? 7 : 5
      return isSelected ? base + 2 : base
    },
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

        const isLet = route.algo === 'LET'
        this.map.addLayer({
          id: `candidate-${route.key}`,
          type: 'line',
          source: `candidate-${route.key}`,
          paint: {
            'line-color': this.routeColor(route.algo),
            'line-width': this.routeWidth(route.algo, false),
            'line-opacity': 0.5,
            ...(isLet ? { 'line-dasharray': [2, 2] } : {})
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
          'line-color': this.routeColor(this.selectedRoute.algo),
          'line-width': 16,
          'line-opacity': 0.22
        },
        layout: { 'line-cap': 'round', 'line-join': 'round' }
      })
      this.map.addLayer({
        id: 'selected-route',
        type: 'line',
        source: 'selected-route',
        paint: {
          'line-color': this.routeColor(this.selectedRoute.algo),
          'line-width': this.routeWidth(this.selectedRoute.algo, true),
          'line-opacity': 0.95
        },
        layout: { 'line-cap': 'round', 'line-join': 'round' }
      })
    },
    updateSelectedRoute() {
      if (!this.mapReady || !this.map) return
      const source = this.map.getSource('selected-route')
      if (source) source.setData(this.lineData(this.selectedRoute.coordinates))
      const candidateSource = this.map.getSource(`candidate-${this.selectedRoute.key}`)
      if (candidateSource) candidateSource.setData(this.lineData(this.selectedRoute.coordinates))

      // 重新设置选中路线颜色（与所选算法绑定）
      const color = this.routeColor(this.selectedRoute.algo)
      const width = this.routeWidth(this.selectedRoute.algo, true)
      if (this.map.getLayer('selected-route')) {
        this.map.setPaintProperty('selected-route', 'line-color', color)
        this.map.setPaintProperty('selected-route', 'line-width', width)
      }
      if (this.map.getLayer('selected-route-glow')) {
        this.map.setPaintProperty('selected-route-glow', 'line-color', color)
      }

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
      const bounds = coordinates.reduce(
        (box, coord) => box.extend(coord),
        new mapboxgl.LngLatBounds(coordinates[0], coordinates[0])
      )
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

        const onDrag = () => {
          const lngLat = marker.getLngLat()
          this.selectedRoute.coordinates.splice(index, 1, [
            Number(lngLat.lng.toFixed(6)),
            Number(lngLat.lat.toFixed(6))
          ])
          this.refreshCurrentRouteSource()
        }

        marker.on('drag', onDrag)
        marker.on('dragend', onDrag)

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
        if (this.preference === 'LET 基线') {
          this.selectedRouteKey = 'counterclockwise'
        } else if (this.preference === 'CTD 沿河') {
          this.selectedRouteKey = 'clockwiseRiver'
        } else {
          this.selectedRouteKey = 'clockwiseBridge'
        }
        this.isPlanning = false
        this.$message.success('信达通推理完成 · 已生成 3 条候选路径')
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
        algo: this.selectedRoute.algo,
        label: this.selectedRoute.label,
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
  color: var(--ink-900);
  background: var(--bg-soft);
}

/* —— 顶栏 —— */
.page-header {
  height: 72px;
  display: grid;
  grid-template-columns: 180px 1fr 220px;
  align-items: center;
  gap: 18px;
  padding: 0 28px;
  background: var(--bg-base);
  border-bottom: 1px solid var(--rule);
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
  height: 36px;
  padding: 0 14px;
  border-radius: var(--r-md);
  color: var(--ink-700);
  background: var(--bg-card);
  border: 1px solid var(--rule);
  transition: background 0.15s, border-color 0.15s;

  &:hover {
    background: var(--bg-soft);
    border-color: var(--rule-warm);
  }
}

.edit-button.active {
  color: #fff;
  background: var(--ours);
  border-color: var(--ours);
}

.back-button {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  justify-self: start;
  background: transparent;
  border-color: transparent;
  color: var(--ink-500);

  &:hover {
    color: var(--ink-900);
    background: var(--bg-soft);
  }
}

.brand-title {
  text-align: center;

  span {
    display: block;
    font-family: var(--font-display);
    font-style: italic;
    font-size: 18px;
    color: var(--ink-900);
    letter-spacing: -0.01em;
  }

  strong {
    display: block;
    margin-top: 4px;
    font-size: 11px;
    font-weight: 500;
    color: var(--ink-300);
    font-family: var(--font-mono);
    letter-spacing: 0.06em;
    text-transform: uppercase;
  }
}

.status-badge {
  justify-self: end;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 14px;
  color: var(--ours-deep);
  background: var(--ours-tint);
  border: 1px solid var(--ours-soft);
  border-radius: 999px;
  font-size: 12px;
  font-weight: 600;

  i {
    width: 8px;
    height: 8px;
    border-radius: 999px;
    background: var(--ours);
    box-shadow: 0 0 0 3px var(--ours-soft);
    animation: pulse 1.6s ease-in-out infinite;
  }
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

.route-layout {
  min-height: calc(100vh - 72px);
  display: grid;
  grid-template-columns: 360px minmax(560px, 1fr) 360px;
  gap: 16px;
  padding: 16px;
}

.query-panel,
.result-panel {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.panel-card,
.map-board,
.result-card {
  border: 1px solid var(--rule);
  border-radius: var(--r-md);
  background: var(--bg-card);
  box-shadow: var(--shadow-card);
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
    width: 28px;
    height: 28px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 6px;
    color: #fff;
    background: var(--ink-900);
    font-size: 11px;
    font-weight: 600;
  }

  strong {
    font-size: 16px;
    font-weight: 600;
  }
}

.panel-card label {
  display: block;
  margin: 14px 0 6px;
  color: var(--ink-500);
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.06em;
}

.preference-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
  margin-top: 16px;

  button {
    min-height: 38px;
    border-radius: var(--r-md);
    color: var(--ink-700);
    background: var(--bg-soft);
    border: 1px solid var(--rule);
    font-size: 12px;
    font-weight: 500;
    transition: all 0.15s;

    &:hover {
      border-color: var(--rule-strong);
    }
  }

  .active {
    color: #fff;
    background: var(--ink-900);
    border-color: var(--ink-900);
  }
}

.primary-button {
  width: 100%;
  height: 44px;
  margin-top: 18px;
  border-radius: var(--r-md);
  color: #fff;
  background: var(--ours);
  font-size: 14px;
  font-weight: 600;
  transition: background 0.15s;

  &:hover {
    background: var(--ours-deep);
  }
}

.route-option {
  width: 100%;
  display: block;
  margin-bottom: 8px;
  padding: 14px 14px 12px;
  border-radius: var(--r-md);
  text-align: left;
  background: var(--bg-card);
  border: 1px solid var(--rule);
  position: relative;
  transition: all 0.15s;

  &:hover {
    border-color: var(--rule-warm);
  }

  .opt-head {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
  }

  .opt-name {
    font-size: 14px;
    font-weight: 600;
    color: var(--ink-900);
  }

  .algo-chip {
    display: inline-flex;
    align-items: center;
    height: 22px;
    padding: 0 10px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 600;
    font-family: var(--font-mono);
    letter-spacing: 0.02em;
  }

  .opt-stats {
    display: flex;
    gap: 14px;
    margin-bottom: 8px;
    font-size: 12px;
    color: var(--ink-500);

    strong {
      color: var(--ink-900);
      font-weight: 600;
      font-family: var(--font-mono);
    }
  }

  .opt-reason {
    display: block;
    color: var(--ink-500);
    font-size: 12px;
    font-style: normal;
    line-height: 1.55;
  }
}

.route-option.active {
  background: var(--bg-soft);
  border-color: var(--rule-strong);
}

.route-option.active.ours {
  background: var(--ours-tint);
  border-color: var(--ours-soft);

  &::before {
    content: '';
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 4px;
    border-top-left-radius: var(--r-md);
    border-bottom-left-radius: var(--r-md);
    background: var(--ours);
  }
}

.map-board {
  padding: 16px;
}

.board-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;

  span {
    display: block;
    color: var(--ink-500);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
  }

  strong {
    display: block;
    margin-top: 4px;
    font-size: 16px;
    font-weight: 600;
  }

  .board-actions {
    display: flex;
    gap: 8px;
  }
}

.schematic-map {
  position: relative;
  min-height: calc(100vh - 168px);
  overflow: hidden;
  border-radius: var(--r-md);
  border: 1px solid var(--rule);
  background: var(--bg-soft);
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
  border-radius: var(--r-md);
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
  border-radius: var(--r-md);
  color: var(--ours-deep);
  background: rgba(236, 253, 245, 0.95);
  border: 1px solid var(--ours-soft);
  font-size: 12px;
  font-weight: 500;
  line-height: 1.6;
}

.recommend-card {
  position: absolute;
  z-index: 2;
  right: 20px;
  top: 20px;
  width: min(280px, calc(100% - 40px));
  padding: 16px;
  border-radius: var(--r-md);
  background: rgba(255, 255, 255, 0.96);
  border: 1px solid var(--ours-soft);
  border-left: 3px solid var(--ours);

  span {
    color: var(--ours-deep);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
  }

  strong {
    display: block;
    margin: 6px 0 6px;
    font-size: 16px;
    font-weight: 600;
  }

  p {
    margin: 0;
    color: var(--ink-500);
    font-size: 12px;
    line-height: 1.55;
  }
}

:deep(.map-marker) {
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 3px solid #fff;
  border-radius: 999px;
  color: #fff;
  font-weight: 700;
  font-size: 13px;
  box-shadow: 0 6px 18px rgba(15, 23, 42, 0.2);
}

:deep(.map-marker.start) { background: var(--ours); }
:deep(.map-marker.end) { background: var(--accent); }
:deep(.map-marker.danger) { background: var(--bad); }
:deep(.map-marker.warning) { background: var(--warn); }

:deep(.route-control-marker) {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 2px solid #fff;
  border-radius: 999px;
  color: #fff;
  background: var(--ink-900);
  font-size: 11px;
  font-weight: 600;
  font-family: var(--font-mono);
  cursor: grab;
  box-shadow: 0 4px 10px rgba(15, 23, 42, 0.3);
}

:deep(.route-control-marker:active) {
  cursor: grabbing;
}

:deep(.mapboxgl-ctrl-bottom-left),
:deep(.mapboxgl-ctrl-bottom-right) {
  font-size: 10px;
}

/* —— 右侧结果面板 —— */
.result-card {
  span {
    display: block;
    color: var(--ink-500);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
  }

  strong {
    display: block;
    margin: 8px 0 12px;
    font-size: 16px;
    font-weight: 600;
    line-height: 1.4;
  }

  p {
    margin: 0;
    color: var(--ink-500);
    font-size: 13px;
    line-height: 1.65;
  }
}

.result-card.highlight {
  background: var(--bg-soft);
  border-color: var(--rule-strong);
}

.cmp-table {
  margin-top: 10px;

  .cmp-row {
    display: grid;
    grid-template-columns: 1.4fr 1fr 0.9fr 0.9fr;
    gap: 6px;
    padding: 8px 0;
    font-size: 12px;
    color: var(--ink-700);
    border-bottom: 1px solid var(--rule);

    span:not(:first-child) {
      text-align: right;
    }
  }

  .cmp-row.cmp-head {
    color: var(--ink-300);
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-weight: 600;
    border-bottom: 1px solid var(--rule-strong);
  }

  .cmp-row.is-ours {
    color: var(--ours-deep);
    font-weight: 600;
  }

  .cmp-row.is-active {
    background: var(--bg-tint);
    margin: 0 -8px;
    padding: 8px;
    border-radius: var(--r-sm);
    border-bottom-color: transparent;
  }

  .cmp-row.is-ours.is-active {
    background: var(--ours-tint);
  }

  .cmp-row:last-child {
    border-bottom: 0;
  }

  .cmp-algo {
    text-align: left !important;
    font-family: var(--font-sans);
  }
}

.gain-card {
  background: var(--ours-tint);
  border-color: var(--ours-soft);

  span {
    color: var(--ours-deep);
  }
}

.gain-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin: 12px 0 14px;

  .gain-item {
    background: var(--bg-base);
    border: 1px solid var(--ours-soft);
    border-radius: var(--r-sm);
    padding: 12px;

    strong {
      display: block;
      margin: 0 0 4px;
      font-size: 28px;
      font-weight: 700;
      color: var(--ours-deep);
      line-height: 1;
    }

    em {
      font-style: normal;
      font-size: 11px;
      color: var(--ink-500);
    }
  }
}

.gain-note {
  font-size: 12px !important;
  color: var(--ours-deep) !important;
  margin: 0 !important;
}

.copy-button {
  width: 100%;
  height: 38px;
  margin-top: 14px;
  border: 1px solid var(--ink-900);
  border-radius: var(--r-md);
  color: var(--ink-900);
  background: transparent;
  font: inherit;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.15s;

  &:hover {
    background: var(--ink-900);
    color: #fff;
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
