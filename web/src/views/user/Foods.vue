<script setup>
import { ref, onMounted } from 'vue'
import * as foodApi from '@/api/food'
import { loadAMap } from '@/utils/amap'
import meishiIcon from '@/assets/meishi.png'

const foods = ref([])
const mapContainer = ref(null)
const loading = ref(true)
let map = null

onMounted(async () => {
  try {
    const res = await foodApi.getAllFoods()
    foods.value = res

    const AMap = await loadAMap()
    map = new AMap.Map(mapContainer.value, {
      zoom: 12,
      center: [122.1, 30.0]
    })

    foods.value.forEach(food => {
      const marker = new AMap.Marker({
        position: [food.longitude, food.latitude],
        icon: new AMap.Icon({
          image: meishiIcon,
          imageSize: new AMap.Size(32, 32)
        }),
        offset: new AMap.Pixel(-16, -32),
        label: {
          content: `
            <div style="
              background: #fff;
              border: 2px solid #10b981;
              color: #10b981;
              padding: 4px 12px;
              border-radius: 20px;
              font-size: 13px;
              font-weight: 600;
              white-space: nowrap;
              box-shadow: 0 4px 10px rgba(16, 185, 129, 0.2);
              display: flex;
              align-items: center;
              gap: 6px;
            ">
              ${food.name}
            </div>
          `,
          direction: 'top',
          offset: new AMap.Pixel(0, 0)
        }
      })

      const infoContent = `
        <div style="padding:16px;min-width:240px;border-radius:12px">
          <h4 style="margin:0 0 8px;font-size:16px;font-weight:700;color:#0f172a">${food.name}</h4>
          <div style="display:flex;gap:8px;margin-bottom:12px">
            ${food.category ? `<span style="background:#ecfdf5;color:#10b981;padding:2px 8px;border-radius:6px;font-size:12px;font-weight:600">${food.category}</span>` : ''}
            ${food.price_range ? `<span style="color:#10b981;font-size:13px;font-weight:600">${food.price_range}</span>` : ''}
          </div>
          ${food.description ? `<p style="margin:0 0 12px;font-size:13px;color:#64748b;line-height:1.5">${food.description}</p>` : ''}
          ${food.spot_name ? `
            <div style="display:flex;align-items:center;gap:6px;font-size:12px;color:#94a3b8;background:#f8fafc;padding:6px 10px;border-radius:6px">
              <svg viewBox="0 0 24 24" width="12" height="12" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
                <circle cx="12" cy="10" r="3"></circle>
              </svg>
              附近景点: <span style="color:#10b981">${food.spot_name}</span>
            </div>
          ` : ''}
        </div>
      `
      const infoWindow = new AMap.InfoWindow({
        content: infoContent,
        offset: new AMap.Pixel(0, -30),
        isCustom: false
      })

      marker.on('click', () => {
        infoWindow.open(map, marker.getPosition())
      })

      map.add(marker)
    })

    if (foods.value.length) {
      map.setFitView()
    }
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div class="foods-page">
    <div class="page-header">
      <div class="header-decoration"></div>
      <div class="header-content">
        <h2 class="page-title">海鲜美食地图</h2>
        <p class="page-desc">搜罗舟山地道海鲜与特色小吃，让您的味蕾也来一场旅行</p>
      </div>
      <div class="header-icon">
        <img src="../../assets/t4.png" alt="">
      </div>
    </div>

    <div class="main-container">
      <div class="map-section">
        <div class="section-title">
          <svg viewBox="0 0 24 24" width="20" height="20" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
            <polygon points="3 6 9 3 15 6 21 3 21 18 15 21 9 18 3 21"></polygon>
            <line x1="9" y1="3" x2="9" y2="18"></line>
            <line x1="15" y1="6" x2="15" y2="21"></line>
          </svg>
          <h3>美食分布图</h3>
        </div>
        <div class="map-wrapper">
          <div ref="mapContainer" class="food-map"></div>
          <div class="map-loading" v-if="loading">
            <svg class="spinner" viewBox="0 0 50 50">
              <circle class="path" cx="25" cy="25" r="20" fill="none" stroke-width="5"></circle>
            </svg>
            <span>地图加载中...</span>
          </div>
        </div>
      </div>

      <div class="list-section">
        <div class="section-title">
          <svg viewBox="0 0 24 24" width="20" height="20" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
            <line x1="8" y1="6" x2="21" y2="6"></line>
            <line x1="8" y1="12" x2="21" y2="12"></line>
            <line x1="8" y1="18" x2="21" y2="18"></line>
            <line x1="3" y1="6" x2="3.01" y2="6"></line>
            <line x1="3" y1="12" x2="3.01" y2="12"></line>
            <line x1="3" y1="18" x2="3.01" y2="18"></line>
          </svg>
          <h3>推荐美食列表</h3>
        </div>

        <div class="food-grid" v-if="loading">
          <div v-for="i in 6" :key="i" class="food-card skeleton">
            <div class="skeleton-img"></div>
            <div class="skeleton-content">
              <div class="skeleton-title"></div>
              <div class="skeleton-tags"></div>
              <div class="skeleton-desc"></div>
            </div>
          </div>
        </div>

        <div class="food-grid" v-else-if="foods.length">
          <div v-for="f in foods" :key="f.id" class="food-card">
            <div class="card-bg"></div>
            <div class="food-img">
              <img v-if="f.images?.length" :src="f.images[0]" />
              <div v-else class="food-placeholder">
                <svg viewBox="0 0 24 24" width="48" height="48" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M18 8h1a4 4 0 0 1 0 8h-1"></path>
                  <path d="M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z"></path>
                </svg>
              </div>
              <div class="price-badge" v-if="f.price_range">{{ f.price_range }}</div>
            </div>
            
            <div class="food-info">
              <div class="food-header">
                <h3>{{ f.name }}</h3>
                <span class="category-tag" v-if="f.category">{{ f.category }}</span>
              </div>
              
              <p class="food-desc">{{ f.description || '暂无描述' }}</p>
              
              <div class="food-footer" v-if="f.spot_name">
                <div class="spot-link">
                  <svg viewBox="0 0 24 24" width="14" height="14" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
                    <circle cx="12" cy="10" r="3"></circle>
                  </svg>
                  附近景点: <span>{{ f.spot_name }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div v-else class="empty-state">
          <div class="empty-icon">
            <svg viewBox="0 0 24 24" width="64" height="64" stroke="currentColor" stroke-width="1" fill="none" stroke-linecap="round" stroke-linejoin="round">
              <path d="M18 8h1a4 4 0 0 1 0 8h-1"></path>
              <path d="M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z"></path>
              <line x1="3" y1="3" x2="21" y2="21"></line>
            </svg>
          </div>
          <h3>暂无美食数据</h3>
          <p>系统正在努力收集中，敬请期待</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
:deep(.amap-marker-label) {
  border: none !important;
  background: transparent !important;
  padding: 0 !important;
}

.foods-page {
  background-color: #f8fafc;
  min-height: calc(100vh - 64px);
  padding: 40px 20px;
}

.page-header {
  max-width: 1200px;
  margin: 0 auto 40px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  position: relative;
  overflow: hidden;
}

.header-decoration {
  position: absolute;
  top: -50%;
  right: -10%;
  width: 400px;
  height: 400px;
  background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 60%);
  border-radius: 50%;
  pointer-events: none;
}

.header-content {
  flex: 1;
  position: relative;
  z-index: 1;
}

.page-title {
  margin: 0 0 12px;
  font-size: 32px;
  font-weight: 800;
  color: #202020;
  letter-spacing: 1px;
}

.page-desc {
  margin: 0;
  color: rgba(117, 117, 117, 0.9);
  font-size: 16px;
  line-height: 1.6;
}

.header-icon {
  height: 88px;
  img {
    height: 100%;
  }
}

.main-container {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 40px;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 20px;
  color: #0f172a;
}

.section-title h3 {
  margin: 0;
  font-size: 20px;
  font-weight: 700;
}

.section-title svg {
  color: #10b981;
}

.map-wrapper {
  position: relative;
  border-radius: 24px;
  overflow: hidden;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05), 0 4px 6px -2px rgba(0, 0, 0, 0.025);
  border: 1px solid rgba(226, 232, 240, 0.8);
  background: #fff;
}

.food-map {
  width: 100%;
  height: 500px;
}

.map-loading {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(4px);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 16px;
  color: #10b981;
  font-weight: 500;
  z-index: 10;
}

.spinner {
  animation: rotate 2s linear infinite;
  width: 40px;
  height: 40px;
}

.spinner .path {
  stroke: #10b981;
  stroke-linecap: round;
  animation: dash 1.5s ease-in-out infinite;
}

@keyframes rotate {
  100% { transform: rotate(360deg); }
}

@keyframes dash {
  0% { stroke-dasharray: 1, 150; stroke-dashoffset: 0; }
  50% { stroke-dasharray: 90, 150; stroke-dashoffset: -35; }
  100% { stroke-dasharray: 90, 150; stroke-dashoffset: -124; }
}

.food-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 32px;
}

.food-card {
  position: relative;
  background: #fff;
  border-radius: 24px;
  overflow: hidden;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05), 0 4px 6px -2px rgba(0, 0, 0, 0.025);
  border: 1px solid rgba(226, 232, 240, 0.8);
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  display: flex;
  flex-direction: column;
}

.food-card:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow: 0 25px 30px -5px rgba(16, 185, 129, 0.15);
  border-color: #a7f3d0;
}

.card-bg {
  position: absolute;
  top: 0;
  right: 0;
  width: 250px;
  height: 250px;
  background: radial-gradient(circle, rgba(16, 185, 129, 0.08) 0%, transparent 70%);
  border-radius: 50%;
  transform: translate(30%, -30%);
  z-index: 0;
  transition: transform 0.6s ease;
}

.food-img {
  height: 220px;
  position: relative;
  overflow: hidden;
  background: #f8fafc;
  z-index: 1;
}

.food-img img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.food-card:hover .food-img img {
  transform: scale(1.05);
}

.food-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #cbd5e1;
  background: #f1f5f9;
}

.price-badge {
  position: absolute;
  bottom: 16px;
  right: 16px;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(4px);
  color: #10b981;
  padding: 6px 12px;
  border-radius: 100px;
  font-size: 14px;
  font-weight: 700;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.food-info {
  padding: 24px;
  flex: 1;
  display: flex;
  flex-direction: column;
  position: relative;
  z-index: 1;
}

.food-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 12px;
  gap: 12px;
}

.food-header h3 {
  margin: 0;
  font-size: 20px;
  font-weight: 700;
  color: #0f172a;
  line-height: 1.3;
}

.category-tag {
  padding: 6px 16px;
  background: linear-gradient(135deg, #ecfdf5, #d1fae5);
  color: #047857;
  border-radius: 100px;
  font-size: 13px;
  font-weight: 700;
  white-space: nowrap;
  box-shadow: 0 2px 4px rgba(16, 185, 129, 0.1);
}

.food-desc {
  margin: 0 0 20px;
  font-size: 14px;
  color: #64748b;
  line-height: 1.6;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  flex: 1;
}

.food-footer {
  margin-top: auto;
  padding-top: 16px;
  border-top: 1px dashed #e2e8f0;
}

.spot-link {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: #94a3b8;
}

.spot-link span {
  color: #10b981;
  font-weight: 600;
}

/* Skeleton Loading */
.skeleton {
  pointer-events: none;
}

.skeleton-img {
  height: 220px;
  background: #e2e8f0;
  animation: pulse 1.5s infinite;
}

.skeleton-content {
  padding: 24px;
}

.skeleton-title {
  height: 24px;
  width: 60%;
  background: #e2e8f0;
  border-radius: 6px;
  margin-bottom: 16px;
  animation: pulse 1.5s infinite;
}

.skeleton-tags {
  height: 20px;
  width: 40%;
  background: #e2e8f0;
  border-radius: 6px;
  margin-bottom: 16px;
  animation: pulse 1.5s infinite;
}

.skeleton-desc {
  height: 40px;
  width: 100%;
  background: #e2e8f0;
  border-radius: 6px;
  animation: pulse 1.5s infinite;
}

@keyframes pulse {
  0% { opacity: 0.6; }
  50% { opacity: 0.3; }
  100% { opacity: 0.6; }
}

/* Empty State */
.empty-state {
  background: #fff;
  border-radius: 24px;
  padding: 80px 40px;
  text-align: center;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

.empty-icon {
  color: #cbd5e1;
  margin-bottom: 24px;
}

.empty-state h3 {
  margin: 0 0 12px;
  font-size: 20px;
  color: #0f172a;
}

.empty-state p {
  margin: 0;
  color: #64748b;
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    text-align: center;
    gap: 24px;
    padding: 24px;
  }
  
  .food-grid {
    grid-template-columns: 1fr;
  }
  
  .food-map {
    height: 400px;
  }
}
</style>