<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue'
import { loadAMap } from '@/utils/amap'

const props = defineProps({
  modelValue: { type: Object, default: () => ({ lng: 122.1, lat: 30.0 }) },
  height: { type: String, default: '400px' }
})

const emit = defineEmits(['update:modelValue'])

const mapContainer = ref(null)
let map = null
let marker = null

onMounted(async () => {
  const AMap = await loadAMap()
  map = new AMap.Map(mapContainer.value, {
    zoom: 13,
    center: [props.modelValue.lng || 122.1, props.modelValue.lat || 30.0],
  })

  marker = new AMap.Marker({
    position: [props.modelValue.lng || 122.1, props.modelValue.lat || 30.0],
    draggable: true,
  })
  map.add(marker)

  map.on('click', (e) => {
    const lnglat = e.lnglat
    marker.setPosition([lnglat.lng, lnglat.lat])
    emit('update:modelValue', { lng: lnglat.lng, lat: lnglat.lat })
  })

  marker.on('dragend', (e) => {
    const pos = marker.getPosition()
    emit('update:modelValue', { lng: pos.lng, lat: pos.lat })
  })
})

watch(() => props.modelValue, (val) => {
  if (marker && val.lng && val.lat) {
    marker.setPosition([val.lng, val.lat])
    map?.setCenter([val.lng, val.lat])
  }
}, { deep: true })

onUnmounted(() => {
  map?.destroy()
})
</script>

<template>
  <div ref="mapContainer" :style="{ width: '100%', height }"></div>
</template>
