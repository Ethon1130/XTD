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

          <label>城市预设</label>
          <div class="city-switch">
            <button
              v-for="city in cityOptions"
              :key="city.key"
              :class="{ active: selectedCityKey === city.key }"
              @click="selectCity(city.key)"
            >
              {{ city.name }}
            </button>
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

const routePreferences = ['穿城主干线', '南侧绕行', '北侧绕行']

const cityPresets = {
  chengdu: {
    routeForm: {
      origin: '金沙遗址博物馆',
      destination: '成都东站'
    },
    mapView: {
      center: [104.077, 30.657],
      zoom: 11.1,
      minZoom: 10
    },
    trafficPoints: {
      danger: [
        [104.0632, 30.6574],
        [104.0783, 30.6573],
        [104.0941, 30.6522],
        [104.0672, 30.6055],
        [104.1206, 30.6687]
      ],
      warning: [
        [104.0281, 30.6739],
        [104.0456, 30.6669],
        [104.0605, 30.6243],
        [104.0874, 30.5991],
        [104.1047, 30.6848],
        [104.1352, 30.6495]
      ]
    },
    routeOptions: [
      {
        key: 'clockwiseBridge',
        name: '穿城主干线',
        time: '42 分钟',
        distance: '17.6 km',
        saving: '8 分钟',
        reason: '经一环、天府广场与春熙路片区横向穿城',
        detail: '从金沙片区出发，经青羊宫、天府广场、春熙路和万年场片区，最后接入成都东站方向，覆盖主城区东西向核心走廊。',
        coordinates: [
          [104.0116, 30.6817],
          [104.0198, 30.6784],
          [104.0281, 30.6739],
          [104.0365, 30.6702],
          [104.0456, 30.6669],
          [104.0544, 30.6621],
          [104.0632, 30.6574],
          [104.0708, 30.6574],
          [104.0783, 30.6573],
          [104.0861, 30.655],
          [104.0941, 30.6522],
          [104.1027, 30.6485],
          [104.1114, 30.6446],
          [104.1203, 30.6412],
          [104.1286, 30.6379],
          [104.1352, 30.6345],
          [104.1417, 30.6312]
        ]
      },
      {
        key: 'clockwiseRiver',
        name: '南侧绕行路线',
        time: '48 分钟',
        distance: '21.8 km',
        saving: '避开中心拥堵',
        reason: '经武侯祠、成都南站和科华路向东接入',
        detail: '路线从金沙片区向南绕行，经杜甫草堂、武侯祠、桐梓林和成都南站，再沿科华路方向折向成都东站，适合展示避开市中心的方案。',
        coordinates: [
          [104.0116, 30.6817],
          [104.0194, 30.6712],
          [104.0285, 30.6602],
          [104.0389, 30.651],
          [104.0492, 30.6426],
          [104.0554, 30.6337],
          [104.0605, 30.6243],
          [104.0639, 30.6146],
          [104.0672, 30.6055],
          [104.0772, 30.6011],
          [104.0874, 30.5991],
          [104.0983, 30.6027],
          [104.1096, 30.6078],
          [104.1192, 30.6144],
          [104.1282, 30.6205],
          [104.136, 30.6257],
          [104.1417, 30.6312]
        ]
      },
      {
        key: 'counterclockwise',
        name: '北侧绕行路线',
        time: '51 分钟',
        distance: '22.4 km',
        saving: '拥堵风险低',
        reason: '经茶店子、驷马桥和建设路片区绕开中心',
        detail: '路线从金沙片区向北绕行，经茶店子、沙湾、驷马桥和建设路，再从东侧接近成都东站；路线更长，但能避开天府广场周边压力点。',
        coordinates: [
          [104.0116, 30.6817],
          [104.0183, 30.6878],
          [104.0258, 30.6945],
          [104.0356, 30.6996],
          [104.0457, 30.7046],
          [104.0558, 30.7054],
          [104.0661, 30.7053],
          [104.0771, 30.7014],
          [104.0876, 30.6962],
          [104.0965, 30.6912],
          [104.1047, 30.6848],
          [104.1129, 30.6764],
          [104.1206, 30.6687],
          [104.1287, 30.659],
          [104.1352, 30.6495],
          [104.1391, 30.6405],
          [104.1417, 30.6312]
        ]
      }
    ],
    reasons: [
      { title: '城区覆盖', desc: '候选线路横跨成都主城区东西向走廊，便于一屏查看整体路线形态。' },
      { title: '绕行策略', desc: '中心、南侧、北侧三条路线分别展示不同通行压力下的备选方案。' },
      { title: '可解释结果', desc: '展示预计时间、距离、节省时间和选择理由。' }
    ]
  },
  beijing: {
    routeForm: {
      origin: '颐和园',
      destination: '北京城市副中心站'
    },
    mapView: {
      center: [116.505, 39.938],
      zoom: 10,
      minZoom: 9
    },
    trafficPoints: {
      danger: [
        [116.3558, 39.9414],
        [116.3975, 39.9087],
        [116.4612, 39.9091],
        [116.4695, 39.9981],
        [116.6128, 39.9488]
      ],
      warning: [
        [116.3162, 39.9848],
        [116.3314, 39.895],
        [116.3854, 39.8682],
        [116.4976, 39.9084],
        [116.5448, 39.9761],
        [116.6722, 39.925]
      ]
    },
    routeOptions: [
      {
        key: 'clockwiseBridge',
        name: '穿城主干线',
        time: '68 分钟',
        distance: '42.8 km',
        saving: '12 分钟',
        reason: '经中关村、西直门、天安门、国贸横向穿城',
        detail: '从颐和园出发，经中关村、西直门、天安门、东单、国贸和四惠片区，最后接入通州副中心方向，展示北京东西向穿城主走廊。',
        coordinates: [
          [116.2755, 39.9998],
          [116.2966, 39.9928],
          [116.3162, 39.9848],
          [116.3365, 39.9632],
          [116.3558, 39.9414],
          [116.3565, 39.9236],
          [116.3975, 39.9087],
          [116.4186, 39.9135],
          [116.4612, 39.9091],
          [116.4976, 39.9084],
          [116.5445, 39.9117],
          [116.5898, 39.9142],
          [116.6377, 39.9154],
          [116.6722, 39.925],
          [116.7033, 39.9145],
          [116.7299, 39.9029]
        ]
      },
      {
        key: 'clockwiseRiver',
        name: '南侧绕行路线',
        time: '76 分钟',
        distance: '49.6 km',
        saving: '避开核心拥堵',
        reason: '经公主坟、北京西站、丽泽和南四环绕行',
        detail: '路线从颐和园向南绕行，经公主坟、北京西站、丽泽、分钟寺与南四环东段，再折向通州副中心，适合展示避开中心城区的方案。',
        coordinates: [
          [116.2755, 39.9998],
          [116.2862, 39.976],
          [116.2985, 39.9525],
          [116.3108, 39.927],
          [116.3161, 39.9074],
          [116.3314, 39.895],
          [116.3567, 39.8792],
          [116.3854, 39.8682],
          [116.4212, 39.8584],
          [116.4638, 39.8581],
          [116.5076, 39.8627],
          [116.5522, 39.8735],
          [116.5994, 39.8847],
          [116.6484, 39.8896],
          [116.6938, 39.8958],
          [116.7299, 39.9029]
        ]
      },
      {
        key: 'counterclockwise',
        name: '北侧绕行路线',
        time: '73 分钟',
        distance: '47.2 km',
        saving: '拥堵风险低',
        reason: '经奥体、望京、东坝和通州北侧绕行',
        detail: '路线从颐和园北侧出发，经中关村北、奥体、望京、东坝与通州北侧，再接入北京城市副中心站；路线更长，但能绕开天安门和国贸核心压力点。',
        coordinates: [
          [116.2755, 39.9998],
          [116.2944, 40.0078],
          [116.3152, 40.0142],
          [116.3438, 40.0137],
          [116.3724, 40.0068],
          [116.3971, 40.0032],
          [116.4318, 40.001],
          [116.4695, 39.9981],
          [116.5058, 39.9895],
          [116.5448, 39.9761],
          [116.5814, 39.9618],
          [116.6128, 39.9488],
          [116.6489, 39.9367],
          [116.6868, 39.9228],
          [116.7124, 39.9116],
          [116.7299, 39.9029]
        ]
      }
    ],
    reasons: [
      { title: '城区覆盖', desc: '候选线路从北京西北侧横跨到通州副中心方向，便于一屏查看整体穿城效果。' },
      { title: '绕行策略', desc: '中心、南侧、北侧三条路线分别覆盖核心城区、南四环和北部绕行走廊。' },
      { title: '可解释结果', desc: '展示预计时间、距离、节省时间和选择理由。' }
    ]
  }
}

export default {
  name: 'Navigation',
  components: {
    ArrowLeft
  },
  data() {
    const activePreset = JSON.parse(JSON.stringify(cityPresets.chengdu))

    return {
      selectedCityKey: 'chengdu',
      cityOptions: [
        { key: 'chengdu', name: '成都' },
        { key: 'beijing', name: '北京' }
      ],
      cityPresets,
      routeForm: activePreset.routeForm,
      isPlanning: false,
      showTraffic: true,
      map: null,
      mapReady: false,
      mapError: false,
      mapMarkers: [],
      routeControlMarkers: [],
      editMode: true,
      mapView: activePreset.mapView,
      trafficPoints: activePreset.trafficPoints,
      preference: routePreferences[0],
      selectedRouteKey: 'clockwiseBridge',
      preferences: routePreferences,
      routeOptions: activePreset.routeOptions,
      reasons: activePreset.reasons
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
        center: this.mapView.center,
        zoom: this.mapView.zoom,
        minZoom: this.mapView.minZoom,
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
    clonePreset(preset) {
      return JSON.parse(JSON.stringify(preset))
    },
    selectCity(cityKey) {
      if (cityKey === this.selectedCityKey) return
      const preset = this.clonePreset(this.cityPresets[cityKey])
      this.selectedCityKey = cityKey
      this.routeForm = preset.routeForm
      this.mapView = preset.mapView
      this.trafficPoints = preset.trafficPoints
      this.routeOptions = preset.routeOptions
      this.reasons = preset.reasons
      this.preference = routePreferences[0]
      this.selectedRouteKey = 'clockwiseBridge'

      if (!this.mapReady || !this.map) return
      this.map.setMinZoom(this.mapView.minZoom)
      this.map.jumpTo({
        center: this.mapView.center,
        zoom: this.mapView.zoom
      })
      this.syncCandidateRouteSources()
      this.updateSelectedRoute()
    },
    syncCandidateRouteSources() {
      if (!this.mapReady || !this.map) return
      this.routeOptions.forEach((route) => {
        const source = this.map.getSource(`candidate-${route.key}`)
        if (source) source.setData(this.lineData(route.coordinates))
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
        padding: { top: 150, right: 150, bottom: 90, left: 110 },
        maxZoom: 12,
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
        this.trafficPoints.danger.forEach((coord, index) => {
          const dangerMarker = this.createMarker('堵', 'danger', coord, { draggable: this.editMode })
          dangerMarker.on('drag', () => this.updateTrafficPointFromMarker(dangerMarker, 'danger', index))
          dangerMarker.on('dragend', () => this.updateTrafficPointFromMarker(dangerMarker, 'danger', index))
          this.mapMarkers.push(dangerMarker)
        })

        this.trafficPoints.warning.forEach((coord, index) => {
          const warningMarker = this.createMarker('慢', 'warning', coord, { draggable: this.editMode })
          warningMarker.on('drag', () => this.updateTrafficPointFromMarker(warningMarker, 'warning', index))
          warningMarker.on('dragend', () => this.updateTrafficPointFromMarker(warningMarker, 'warning', index))
          this.mapMarkers.push(warningMarker)
        })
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
    updateTrafficPointFromMarker(marker, key, index) {
      const lngLat = marker.getLngLat()
      this.trafficPoints[key].splice(index, 1, [Number(lngLat.lng.toFixed(6)), Number(lngLat.lat.toFixed(6))])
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
        if (this.preference === '北侧绕行') {
          this.selectedRouteKey = 'counterclockwise'
        } else if (this.preference === '南侧绕行') {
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
        city: this.selectedCityKey,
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
.city-switch button,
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

.city-switch {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 8px;

  button {
    min-height: 40px;
    border-radius: 8px;
    color: #475569;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    font-weight: 800;
  }

  .active {
    color: #ffffff;
    background: #0f172a;
    border-color: #0f172a;
  }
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
