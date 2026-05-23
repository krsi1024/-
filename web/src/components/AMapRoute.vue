<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue'
import { loadAMap } from '@/utils/amap'
import meishiIcon from '@/assets/meishi.png'

const props = defineProps({
  spots: { type: Array, default: () => [] },
  foods: { type: Array, default: () => [] },
  height: { type: String, default: '500px' },
  showWalking: { type: Boolean, default: true }
})

const mapContainer = ref(null)
let map = null
let overlays = []

function getPos(item) {
  return [item.longitude || item.lng, item.latitude || item.lat]
}

async function initMap() {
  const AMap = await loadAMap()

  if (map) {
    map.destroy()
    map = null
  }

  map = new AMap.Map(mapContainer.value, {
    zoom: 13,
    center: [122.1, 30.0],
  })

  clearAll()
  if (props.spots.length === 0) return

  props.spots.forEach((spot, index) => {
    const isStart = index === 0
    const isEnd = index === props.spots.length - 1
    let tagBg = '#0ea5e9'
    let prefix = `${index + 1}.`
    if (isStart) { tagBg = '#22c55e'; prefix = '起 ' }
    if (isEnd) { tagBg = '#ef4444'; prefix = '终 ' }

    const statusDot = spot.is_open !== undefined
      ? `<span style="display:inline-block;width:6px;height:6px;border-radius:50%;background:${spot.is_open ? '#22c55e' : '#94a3b8'};margin-right:4px;"></span>`
      : ''
    const statusText = spot.is_open !== undefined
      ? `<span style="font-size:10px;color:${spot.is_open ? '#22c55e' : '#94a3b8'};margin-left:4px;">${spot.is_open ? '开放' : '关闭'}</span>`
      : ''

    const m = new AMap.Marker({
      position: getPos(spot),
      label: {
        content: `<div style="background:${tagBg};color:#fff;padding:2px 8px;border-radius:4px;font-size:12px;white-space:nowrap;display:flex;align-items:center;">${statusDot}${prefix} ${spot.name}${statusText}</div>`,
        direction: 'top',
        offset: new AMap.Pixel(0, -5)
      }
    })
    map.add(m)
    overlays.push(m)
  })

  props.foods.forEach((food) => {
    const m = new AMap.Marker({
      position: getPos(food),
      icon: new AMap.Icon({
        image: meishiIcon,
        imageSize: new AMap.Size(32, 32)
      }),
      offset: new AMap.Pixel(-16, -32),
      label: {
        content: `<div style="background:#f97316;color:#fff;padding:2px 8px;border-radius:4px;font-size:12px;white-space:nowrap;">${food.name}</div>`,
        direction: 'top',
        offset: new AMap.Pixel(0, 0)
      }
    })
    map.add(m)
    overlays.push(m)
  })

  if (props.showWalking && props.spots.length >= 2) {
    await drawRoutes(AMap)
  }

  map.setFitView(null, false, [60, 60, 60, 60])
}

async function drawRoutes(AMap) {
  for (let i = 0; i < props.spots.length - 1; i++) {
    const start = getPos(props.spots[i])
    const end = getPos(props.spots[i + 1])

    const walked = await tryWalking(AMap, start, end)
    if (!walked) {
      drawStraightLine(AMap, start, end)
    }
  }
}

function tryWalking(AMap, start, end) {
  return new Promise((resolve) => {
    const walking = new AMap.Walking({ autoFitView: false })

    walking.search(start, end, (status, result) => {
      if (status === 'complete' && result.routes && result.routes.length) {
        const path = []
        result.routes[0].steps.forEach(step => {
          path.push(...step.path)
        })
        const polyline = new AMap.Polyline({
          path,
          strokeColor: '#0ea5e9',
          strokeWeight: 5,
          strokeOpacity: 0.8,
          lineJoin: 'round',
          showDir: true,
        })
        map.add(polyline)
        overlays.push(polyline)
        resolve(true)
      } else {
        resolve(false)
      }
    })
  })
}

function drawStraightLine(AMap, start, end) {
  const polyline = new AMap.Polyline({
    path: [start, end],
    strokeColor: '#0ea5e9',
    strokeWeight: 4,
    strokeOpacity: 0.6,
    strokeStyle: 'dashed',
    lineJoin: 'round',
    showDir: true,
  })
  map.add(polyline)
  overlays.push(polyline)
}

function clearAll() {
  overlays.forEach(o => map?.remove(o))
  overlays = []
}

watch(() => [props.spots, props.foods], () => {
  if (mapContainer.value) {
    initMap()
  }
}, { deep: true })

onMounted(() => {
  initMap()
})

onUnmounted(() => {
  map?.destroy()
  map = null
})
</script>

<template>
  <div ref="mapContainer" :style="{ width: '100%', height }"></div>
</template>

<style>
.amap-marker-label {
  border: none !important;
  background: transparent !important;
  padding: 0 !important;
}
</style>
