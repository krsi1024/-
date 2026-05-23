<script setup>
import { ref, onMounted } from 'vue'
import * as routeApi from '@/api/route'
import AMapRoute from '@/components/AMapRoute.vue'

const routes = ref([])
const filterType = ref('')
const selectedRoute = ref(null)
const dialogVisible = ref(false)
const loading = ref(true)

const routeTypes = [
  { name: '全部', icon: 'M4 6a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6zM14 6a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2a2 2 0 0 1-2 2h-2a2 2 0 0 1-2-2V6zM4 16a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-2zM14 16a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2a2 2 0 0 1-2 2h-2a2 2 0 0 1-2-2v-2z' },
  { name: '海岛亲子游', icon: 'M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2 M9 7a4 4 0 1 0 0-8 4 4 0 0 0 0 8z M23 21v-2a4 4 0 0 0-3-3.87 M16 3.13a4 4 0 0 1 0 7.75' },
  { name: '祈福游', icon: 'M12 2v20 M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6' },
  { name: '海鲜美食游', icon: 'M18 8h1a4 4 0 0 1 0 8h-1 M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z M6 1v3 M10 1v3 M14 1v3' },
  { name: '环岛骑行', icon: 'M5.5 16a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z M18.5 16a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z M15 6a1 1 0 1 0 0-2 1 1 0 0 0 0 2z M12 12.5L15 6 M12 12.5L9 6 M12 12.5L12 17.5 M5.5 12.5L9 6 M18.5 12.5L15 6' },
  { name: '海岛探险', icon: 'M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z' },
  { name: '摄影打卡', icon: 'M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z M12 17a4 4 0 1 0 0-8 4 4 0 0 0 0 8z' },
  { name: '休闲度假', icon: 'M12 2v2 M12 20v2 M4.93 4.93l1.41 1.41 M17.66 17.66l1.41 1.41 M2 12h2 M20 12h2 M4.93 19.07l1.41-1.41 M17.66 6.34l1.41-1.41' }
]

async function fetchRoutes() {
  loading.value = true
  try {
    const params = {}
    if (filterType.value && filterType.value !== '全部') {
      params.route_type = filterType.value
    }
    const res = await routeApi.getRoutes({ ...params, page_size: 100 })
    routes.value = res.items
  } finally {
    loading.value = false
  }
}

function selectType(type) {
  filterType.value = type
  fetchRoutes()
}

function openDetail(route) {
  selectedRoute.value = route
  dialogVisible.value = true
}

onMounted(fetchRoutes)
</script>

<template>
  <div class="routes-page">
    <div class="page-header">
      <div class="header-decoration"></div>
      <div class="header-content">
        <h2 class="page-title">精选旅游路线</h2>
        <p class="page-desc">精心规划的舟山海岛旅游路线，带您领略不一样的海岛风情</p>
      </div>
      <div class="header-icon">
        <img src="../../assets/a32.png" alt="">
      </div>
    </div>

    <div class="main-container">
      <div class="filter-section">
        <div class="type-filter">
          <button
            v-for="t in routeTypes" :key="t.name"
            class="type-btn"
            :class="{ active: filterType === t.name || (t.name === '全部' && !filterType) }"
            @click="selectType(t.name === '全部' ? '' : t.name)"
          >
            <svg viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
              <path :d="t.icon"></path>
            </svg>
            {{ t.name }}
          </button>
        </div>
      </div>

      <div class="route-list" v-if="loading">
        <div v-for="i in 4" :key="i" class="route-card skeleton">
          <div class="skeleton-header"></div>
          <div class="skeleton-title"></div>
          <div class="skeleton-desc"></div>
          <div class="skeleton-spots"></div>
        </div>
      </div>

      <div class="route-list" v-else-if="routes.length">
        <div v-for="r in routes" :key="r.id" class="route-card" @click="openDetail(r)">
          <div class="card-bg"></div>
          <div class="route-card-header">
            <div class="route-type-badge">{{ r.route_type }}</div>
            <div class="spot-count">
              <svg viewBox="0 0 24 24" width="14" height="14" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
                <circle cx="12" cy="10" r="3"></circle>
              </svg>
              {{ r.spots?.length || 0 }} 个景点
            </div>
          </div>
          
          <div class="route-content">
            <h3>{{ r.name }}</h3>
            <p class="route-desc">{{ r.description || '探索舟山海岛的精彩路线，体验独特的海洋文化' }}</p>
            
            <div class="route-timeline">
              <div class="timeline-line"></div>
              <div class="route-spots">
                <div v-for="(s, i) in (r.spots || []).slice(0, 4)" :key="i" class="spot-node">
                  <div class="node-dot"></div>
                  <span class="node-name">{{ s.name }}</span>
                </div>
                <div v-if="(r.spots || []).length > 4" class="spot-node">
                  <div class="node-dot more"></div>
                  <span class="node-name more-text">等 {{ r.spots.length }} 个景点</span>
                </div>
              </div>
            </div>
          </div>
          
          <div class="card-footer">
            <span class="view-detail">
              查看详情
              <svg viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                <line x1="5" y1="12" x2="19" y2="12"></line>
                <polyline points="12 5 19 12 12 19"></polyline>
              </svg>
            </span>
          </div>
        </div>
      </div>

      <div v-else class="empty-state">
        <div class="empty-icon">
          <svg viewBox="0 0 24 24" width="64" height="64" stroke="currentColor" stroke-width="1" fill="none" stroke-linecap="round" stroke-linejoin="round">
            <polygon points="3 6 9 3 15 6 21 3 21 18 15 21 9 18 3 21"></polygon>
            <line x1="9" y1="3" x2="9" y2="18"></line>
            <line x1="15" y1="6" x2="15" y2="21"></line>
            <line x1="3" y1="3" x2="21" y2="21"></line>
          </svg>
        </div>
        <h3>暂无相关路线</h3>
        <p>没有找到符合条件的旅游路线，请尝试其他分类</p>
        <button class="reset-btn" @click="selectType('全部')">查看全部路线</button>
      </div>
    </div>

    <el-dialog 
      v-model="dialogVisible" 
      :title="selectedRoute?.name" 
      width="900px" 
      destroy-on-close
      class="custom-dialog"
      :show-close="false"
      top="1vh"
    >
      <template #header="{ close }">
        <div class="dialog-header">
          <div class="dialog-title-wrap">
            <div class="route-type-badge large">{{ selectedRoute?.route_type }}</div>
            <h3 class="dialog-title">{{ selectedRoute?.name }}</h3>
          </div>
          <button class="close-btn" @click="close">
            <svg viewBox="0 0 24 24" width="20" height="20" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
              <line x1="18" y1="6" x2="6" y2="18"></line>
              <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
          </button>
        </div>
      </template>
      
      <div class="dialog-content" v-if="selectedRoute">
        <p class="dialog-desc">{{ selectedRoute.description }}</p>
        
        <div class="map-wrapper">
          <AMapRoute :spots="selectedRoute.spots || []" height="500px" />
          <div class="detail-spots-flow">
            <div class="flow-container">
              <template v-for="(s, i) in (selectedRoute.spots || [])" :key="i">
                <div class="flow-item">
                  <div class="flow-number">{{ i + 1 }}</div>
                  <div class="flow-name">{{ s.name }}</div>
                </div>
                <div v-if="i < (selectedRoute.spots || []).length - 1" class="flow-connector">
                  <svg viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                    <line x1="5" y1="12" x2="19" y2="12"></line>
                    <polyline points="12 5 19 12 12 19"></polyline>
                  </svg>
                </div>
              </template>
            </div>
          </div>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<style>
.amap-marker-label {
  border: none !important;
  background: transparent !important;
  padding: 0 !important;
}
</style>

<style scoped>
.routes-page {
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
}

.filter-section {
  margin-bottom: 32px;
}

.type-filter {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}

.type-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 24px;
  border-radius: 100px;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
  background: #fff;
  color: #64748b;
  border: 1px solid #e2e8f0;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.02);
}

.type-btn:hover {
  border-color: #a7f3d0;
  color: #10b981;
  transform: translateY(-2px);
  box-shadow: 0 8px 12px rgba(16, 185, 129, 0.1);
}

.type-btn.active {
  background: linear-gradient(135deg, #10b981, #059669);
  color: #fff;
  border-color: transparent;
  box-shadow: 0 8px 16px rgba(16, 185, 129, 0.3);
  transform: translateY(-2px);
}

.route-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 32px;
}

.route-card {
  position: relative;
  background: #fff;
  border-radius: 24px;
  padding: 32px;
  cursor: pointer;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05), 0 4px 6px -2px rgba(0, 0, 0, 0.025);
  border: 1px solid rgba(226, 232, 240, 0.8);
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.route-card:hover {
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


.route-card-header {
  position: relative;
  z-index: 1;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.route-type-badge {
  padding: 6px 16px;
  background: linear-gradient(135deg, #ecfdf5, #d1fae5);
  color: #047857;
  border-radius: 100px;
  font-size: 13px;
  font-weight: 700;
  box-shadow: 0 2px 4px rgba(16, 185, 129, 0.1);
}

.route-type-badge.large {
  font-size: 14px;
  padding: 6px 16px;
}

.spot-count {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: #64748b;
  font-weight: 500;
}

.route-content {
  position: relative;
  z-index: 1;
  flex: 1;
}

.route-content h3 {
  margin: 0 0 12px;
  font-size: 20px;
  font-weight: 700;
  color: #0f172a;
}

.route-desc {
  margin: 0 0 24px;
  font-size: 14px;
  color: #64748b;
  line-height: 1.6;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.route-timeline {
  position: relative;
  padding-left: 12px;
  margin-bottom: 24px;
}

.timeline-line {
  position: absolute;
  left: 16px;
  top: 12px;
  bottom: 12px;
  width: 2px;
  background: linear-gradient(to bottom, #a7f3d0, #f1f5f9);
  z-index: 0;
}

.route-spots {
  display: flex;
  flex-direction: column;
  gap: 16px;
  position: relative;
  z-index: 1;
}

.spot-node {
  display: flex;
  align-items: center;
  gap: 16px;
  transition: transform 0.2s ease;
}

.node-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #fff;
  border: 2px solid #10b981;
  box-shadow: 0 0 0 4px #ecfdf5;
  transition: all 0.3s ease;
}

.route-card:hover .node-dot {
  background: #10b981;
  box-shadow: 0 0 0 4px #d1fae5;
}

.node-dot.more {
  border-color: #cbd5e1;
  background: #f1f5f9;
  box-shadow: 0 0 0 4px #f8fafc;
}

.node-name {
  font-size: 14px;
  color: #334155;
  font-weight: 500;
}

.node-name.more-text {
  color: #94a3b8;
  font-size: 13px;
}

.card-footer {
  position: relative;
  z-index: 1;
  margin-top: auto;
  padding-top: 20px;
  border-top: 1px dashed #e2e8f0;
  display: flex;
  justify-content: flex-end;
}

.view-detail {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 15px;
  font-weight: 600;
  color: #10b981;
  transition: all 0.3s ease;
  background: #ecfdf5;
  padding: 8px 16px;
  border-radius: 100px;
}

.route-card:hover .view-detail {
  background: #10b981;
  color: #fff;
  transform: translateX(4px);
}

/* Skeleton Loading */
.skeleton {
  pointer-events: none;
}

.skeleton-header {
  height: 28px;
  width: 100px;
  background: #e2e8f0;
  border-radius: 100px;
  margin-bottom: 20px;
  animation: pulse 1.5s infinite;
}

.skeleton-title {
  height: 24px;
  width: 70%;
  background: #e2e8f0;
  border-radius: 6px;
  margin-bottom: 12px;
  animation: pulse 1.5s infinite;
}

.skeleton-desc {
  height: 40px;
  width: 100%;
  background: #e2e8f0;
  border-radius: 6px;
  margin-bottom: 24px;
  animation: pulse 1.5s infinite;
}

.skeleton-spots {
  height: 100px;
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
  margin: 0 0 24px;
  color: #64748b;
}

.reset-btn {
  padding: 10px 24px;
  background: #f1f5f9;
  color: #475569;
  border: none;
  border-radius: 100px;
  font-size: 15px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s ease;
}

.reset-btn:hover {
  background: #e2e8f0;
  color: #0f172a;
}

/* Dialog Styles */
:deep(.custom-dialog) {
  border-radius: 24px;
  overflow: hidden;
  padding: 0;
}

:deep(.el-dialog__header) {
  padding: 0;
  margin: 0;
}

:deep(.el-dialog__body) {
  padding: 0;
}

.dialog-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding: 32px 32px 20px;
  background: #fff;
}

.dialog-title-wrap {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 12px;
}

.dialog-title {
  margin: 0;
  font-size: 24px;
  font-weight: 700;
  color: #0f172a;
}

.close-btn {
  background: #f1f5f9;
  border: none;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #64748b;
  cursor: pointer;
  transition: all 0.2s ease;
}

.close-btn:hover {
  background: #e2e8f0;
  color: #0f172a;
  transform: rotate(90deg);
}

.dialog-content {
  padding: 0 32px 32px;
}

.dialog-desc {
  margin: 0 0 24px;
  font-size: 15px;
  color: #64748b;
  line-height: 1.6;
}

.detail-spots-flow {
  position: absolute;
  bottom: 24px;
  left: 24px;
  right: 24px;
  padding: 20px;
  background: rgba(255, 255, 255, 0.315);
  backdrop-filter: blur(12px);
  border-radius: 16px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.5);
  z-index: 10;
}

.flow-container {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 12px;
}

.flow-item {
  display: flex;
  align-items: center;
  gap: 8px;
  background: #ffffff5e;
  padding: 6px 16px 6px 6px;
  border-radius: 100px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.02);
  border: 1px solid #e2e8f0;
}

.flow-number {
  width: 24px;
  height: 24px;
  background: #10b981;
  color: #fff;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: 700;
}

.flow-name {
  font-size: 14px;
  font-weight: 500;
  color: #334155;
}

.flow-connector {
  color: #000000;
  display: flex;
  align-items: center;
}

.map-wrapper {
  position: relative;
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid #e2e8f0;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    text-align: center;
    gap: 24px;
    padding: 24px;
  }
  
  .route-list {
    grid-template-columns: 1fr;
  }
  
  .dialog-header {
    padding: 24px 24px 16px;
  }
  
  .dialog-content {
    padding: 0 24px 24px;
  }
}
</style>