<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import * as spotApi from '@/api/spot'
import * as routeApi from '@/api/route'
import * as weatherApi from '@/api/weather'

const router = useRouter()
const spots = ref([])
const routes = ref([])
const weatherData = ref([])

const today = computed(() => weatherData.value[0])

const weekdays = ['周日', '周一', '周二', '周三', '周四', '周五', '周六']
function formatWeekday(dateStr) {
  const d = new Date(dateStr)
  const now = new Date()
  if (d.toDateString() === now.toDateString()) return '今天'
  const tomorrow = new Date(now)
  tomorrow.setDate(now.getDate() + 1)
  if (d.toDateString() === tomorrow.toDateString()) return '明天'
  return weekdays[d.getDay()]
}

function formatDate(dateStr) {
  const d = new Date(dateStr)
  return `${d.getMonth() + 1}/${d.getDate()}`
}

function weatherIcon(weather) {
  if (weather.includes('晴')) return 'M12 2v2 M12 20v2 M4.93 4.93l1.41 1.41 M17.66 17.66l1.41 1.41 M2 12h2 M20 12h2 M4.93 19.07l1.41-1.41 M17.66 6.34l1.41-1.41 M12 6a6 6 0 1 0 0 12 6 6 0 0 0 0-12z'
  if (weather.includes('云')) return 'M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z'
  if (weather.includes('雨')) return 'M20 16.58A5 5 0 0 0 18 7h-1.26A8 8 0 1 0 4 15.25 M16 14v6 M8 14v6 M12 16v6'
  if (weather.includes('阴')) return 'M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z'
  return 'M12 2v2 M12 20v2 M4.93 4.93l1.41 1.41 M17.66 17.66l1.41 1.41 M2 12h2 M20 12h2 M4.93 19.07l1.41-1.41 M17.66 6.34l1.41-1.41 M12 6a6 6 0 1 0 0 12 6 6 0 0 0 0-12z'
}

onMounted(async () => {
  try {
    const [s, r, w] = await Promise.all([
      spotApi.getAllSpots(), 
      routeApi.getAllRoutes(),
      weatherApi.getWeatherTides()
    ])
    spots.value = s.slice(0, 8)
    routes.value = r.slice(0, 6)
    weatherData.value = w
  } catch (e) {}
})
</script>

<template>
  <div class="home-page">
    <section class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-text">
          <div class="badge">探索舟山群岛</div>
          <h1>
            <span class="highlight">千岛之城</span>
            <br />碧海蓝天的浪漫邂逅
          </h1>
          <p>AI智能识别景点，个性化路线推荐，开启您的专属海岛之旅。</p>
          <div class="hero-actions">
            <el-button type="primary" size="large" class="action-btn primary-btn" @click="router.push('/user/recognize')">

              拍照识景点
            </el-button>
            <el-button size="large" class="action-btn secondary-btn" @click="router.push('/user/routes')">

              探索路线
            </el-button>
          </div>
        </div>
        <div class="hero-visual">
          <img src="@/assets/banner.png" alt="banner" class="hero-banner" />
        </div>
      </div>
    </section>

    <div class="content-container">
      <!-- Weather & Tide Section -->
      <section class="weather-section" v-if="weatherData.length">
        <div class="section-header">
          <div class="header-text">
            <h2>舟山天气 & 潮汐</h2>
            <p class="section-desc">出行前查看天气和潮汐信息，合理规划行程</p>
          </div>
        </div>

        <div class="weather-grid">
          <!-- Today's Weather Card -->
          <div class="weather-today-card" v-if="today">
            <div class="weather-today-header">
              <div class="weather-today-icon">
                <svg viewBox="0 0 24 24" width="48" height="48" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round">
                  <path :d="weatherIcon(today.weather)"></path>
                </svg>
              </div>
              <div class="weather-today-temp">
                <span class="temp-num">{{ today.temp_high }}</span>
                <span class="temp-unit">°C</span>
              </div>
            </div>
            <div class="weather-today-info">
              <div class="weather-today-desc">{{ today.weather }}</div>
              <div class="weather-today-range">{{ today.temp_low }}° / {{ today.temp_high }}°</div>
            </div>
            <div class="weather-today-details">
              <div class="detail-item">
                <svg viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M9.59 4.59A2 2 0 1 1 11 8H2m10.59 11.41A2 2 0 1 0 14 16H2m15.73-8.27A2.5 2.5 0 1 1 19.5 12H2"></path>
                </svg>
                <span>{{ today.wind }}</span>
              </div>
              <div class="detail-item">
                <svg viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"></path>
                </svg>
                <span>湿度 {{ today.humidity }}%</span>
              </div>
            </div>

            <div class="tide-block">
              <div class="tide-title">今日潮汐</div>
              <div class="tide-items">
                <div class="tide-item up">
                  <svg viewBox="0 0 24 24" width="14" height="14" stroke="currentColor" stroke-width="2" fill="none"><polyline points="18 15 12 9 6 15"></polyline></svg>
                  涨潮 {{ today.high_tide_1 }}
                </div>
                <div class="tide-item down">
                  <svg viewBox="0 0 24 24" width="14" height="14" stroke="currentColor" stroke-width="2" fill="none"><polyline points="6 9 12 15 18 9"></polyline></svg>
                  退潮 {{ today.low_tide_1 }}
                </div>
                <div class="tide-item up">
                  <svg viewBox="0 0 24 24" width="14" height="14" stroke="currentColor" stroke-width="2" fill="none"><polyline points="18 15 12 9 6 15"></polyline></svg>
                  涨潮 {{ today.high_tide_2 }}
                </div>
                <div class="tide-item down">
                  <svg viewBox="0 0 24 24" width="14" height="14" stroke="currentColor" stroke-width="2" fill="none"><polyline points="6 9 12 15 18 9"></polyline></svg>
                  退潮 {{ today.low_tide_2 }}
                </div>
              </div>
              <div class="tide-height">
                潮高 {{ today.tide_height_high }}m / {{ today.tide_height_low }}m
              </div>
            </div>
          </div>

          <!-- 7-Day Forecast -->
          <div class="weather-forecast">
            <div class="forecast-list">
              <div v-for="(w, i) in weatherData" :key="w.date" class="forecast-item" :class="{ active: i === 0 }">
                <div class="forecast-day">{{ formatWeekday(w.date) }}</div>
                <div class="forecast-date">{{ formatDate(w.date) }}</div>
                <div class="forecast-icon">
                  <svg viewBox="0 0 24 24" width="24" height="24" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round">
                    <path :d="weatherIcon(w.weather)"></path>
                  </svg>
                </div>
                <div class="forecast-weather">{{ w.weather }}</div>
                <div class="forecast-temp">{{ w.temp_low }}° / {{ w.temp_high }}°</div>
                <div class="forecast-tide">
                  <span class="tide-tag up">{{ w.high_tide_1 }}</span>
                  <span class="tide-tag down">{{ w.low_tide_1 }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section class="feature-section">
        <div class="section-header center">
          <h2>智能旅游服务</h2>
          <p class="section-desc">为您提供全方位的海岛旅游体验</p>
        </div>
        <div class="feature-grid">
          <div class="feature-card" @click="router.push('/user/recognize')">
            <div class="feature-icon-wrapper blue">
              <svg viewBox="0 0 24 24" width="28" height="28" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                <path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"></path>
                <circle cx="12" cy="13" r="4"></circle>
              </svg>
            </div>
            <h3>AI景点识别</h3>
            <p>上传照片，AI自动识别舟山景点并推荐旅游路线，让探索更智能</p>
          </div>
          <div class="feature-card" @click="router.push('/user/routes')">
            <div class="feature-icon-wrapper purple">
              <svg viewBox="0 0 24 24" width="28" height="28" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                <polygon points="3 6 9 3 15 6 21 3 21 18 15 21 9 18 3 21"></polygon>
                <line x1="9" y1="3" x2="9" y2="18"></line>
                <line x1="15" y1="6" x2="15" y2="21"></line>
              </svg>
            </div>
            <h3>个性化路线</h3>
            <p>亲子游、祈福游、海鲜美食游，多种主题路线满足不同需求</p>
          </div>
          <div class="feature-card" @click="router.push('/user/foods')">
            <div class="feature-icon-wrapper orange">
              <svg viewBox="0 0 24 24" width="28" height="28" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                <path d="M18 8h1a4 4 0 0 1 0 8h-1"></path>
                <path d="M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z"></path>
                <line x1="6" y1="1" x2="6" y2="4"></line>
                <line x1="10" y1="1" x2="10" y2="4"></line>
                <line x1="14" y1="1" x2="14" y2="4"></line>
              </svg>
            </div>
            <h3>特色美食地图</h3>
            <p>地道舟山海鲜、特色小吃，美食地图标注一目了然</p>
          </div>
        </div>
      </section>

      <section class="section" v-if="spots.length">
        <div class="section-header">
          <div class="header-text">
            <h2>热门景点推荐</h2>
            <p class="section-desc">发现舟山最迷人的风景</p>
          </div>
          <el-button class="view-more-btn" link @click="router.push('/user/routes')">
            查看全部
          </el-button>
        </div>
        <div class="spot-grid">
          <div v-for="spot in spots" :key="spot.id" class="spot-card">
            <div class="spot-img">
              <img v-if="spot.images?.length" :src="spot.images[0]" :alt="spot.name" />
              <div v-else class="spot-img-placeholder">
                <svg viewBox="0 0 24 24" width="32" height="32" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round">
                  <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                  <circle cx="8.5" cy="8.5" r="1.5"></circle>
                  <polyline points="21 15 16 10 5 21"></polyline>
                </svg>
              </div>
              <div class="spot-category" v-if="spot.category">{{ spot.category }}</div>
              <div class="spot-status" :class="spot.is_open ? 'open' : 'closed'" v-if="spot.is_open !== undefined">
                {{ spot.is_open ? '开放中' : '已关闭' }}
              </div>
            </div>
            <div class="spot-info">
              <h3>{{ spot.name }}</h3>
              <p class="spot-desc">{{ spot.description || '暂无描述' }}</p>
            </div>
          </div>
        </div>
      </section>

      <section class="section" v-if="routes.length">
        <div class="section-header">
          <div class="header-text">
            <h2>精选旅游路线</h2>
            <p class="section-desc">为您量身定制的行程规划</p>
          </div>
          <el-button class="view-more-btn" link @click="router.push('/user/routes')">
            查看全部
          </el-button>
        </div>
        <div class="route-grid">
          <div v-for="r in routes" :key="r.id" class="route-card" @click="router.push('/user/routes')">
            <div class="route-header">
              <div class="route-type-badge">{{ r.route_type }}</div>
              <div class="route-arrow">
                <svg viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                  <line x1="5" y1="12" x2="19" y2="12"></line>
                  <polyline points="12 5 19 12 12 19"></polyline>
                </svg>
              </div>
            </div>
            <h3>{{ r.name }}</h3>
            <p class="route-desc">{{ r.description || '精心规划的旅游路线，带您领略不一样的海岛风情' }}</p>
            
            <div class="route-timeline">
              <div class="timeline-line"></div>
              <div class="route-spots">
                <div v-for="(s, i) in (r.spots || []).slice(0, 3)" :key="i" class="spot-node">
                  <div class="node-dot"></div>
                  <span class="node-name">{{ s.name }}</span>
                </div>
                <div v-if="(r.spots || []).length > 3" class="spot-node">
                  <div class="node-dot more"></div>
                  <span class="node-name more-text">+{{ r.spots.length - 3 }} 景点</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.home-page {
  background-color: #f8fafc;
  min-height: 100vh;
  padding-bottom: 60px;
}

.hero-section {
  position: relative;
  padding: 80px 40px;
  overflow: hidden;
  background: #fff;
  margin-bottom: 60px;
}

.hero-bg {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
  z-index: 0;
}

.hero-bg::after {
  content: '';
  position: absolute;
  top: -50%;
  right: -10%;
  width: 800px;
  height: 800px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(16, 185, 129, 0.1) 0%, rgba(255, 255, 255, 0) 70%);
}

.hero-content {
  position: relative;
  z-index: 1;
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 60px;
}

.hero-text {
  flex: 1;
  max-width: 600px;
}

.badge {
  display: inline-block;
  padding: 6px 16px;
  background: rgba(16, 185, 129, 0.1);
  color: #10b981;
  border-radius: 100px;
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 24px;
  letter-spacing: 1px;
}

.hero-text h1 {
  font-size: 56px;
  font-weight: 800;
  line-height: 1.2;
  color: #0f172a;
  margin: 0 0 24px;
}

.highlight {
  background: linear-gradient(135deg, #10b981, #059669);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.hero-text p {
  font-size: 18px;
  color: #64748b;
  line-height: 1.6;
  margin: 0 0 40px;
}

.hero-actions {
  display: flex;
  gap: 20px;
}

.action-btn {
  height: 54px;
  padding: 0 32px;
  font-size: 16px;
  font-weight: 600;
  border-radius: 14px;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  transition: all 0.3s ease;
}

.primary-btn {
  background: linear-gradient(135deg, #10b981, #059669);
  border: none;
  box-shadow: 0 10px 20px -10px rgba(16, 185, 129, 0.5);
}

.primary-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 15px 25px -10px rgba(16, 185, 129, 0.6);
}

.secondary-btn {
  background: #fff;
  border: 1px solid #e2e8f0;
  color: #334155;
}

.secondary-btn:hover {
  border-color: #cbd5e1;
  background: #f8fafc;
  color: #0f172a;
}

.hero-visual {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
}

.hero-banner {
  max-width: 100%;
  height: auto;
  animation: float 6s ease-in-out infinite;
}

@keyframes float {
  0% { transform: translateY(0px); }
  50% { transform: translateY(-20px); }
  100% { transform: translateY(0px); }
}

.content-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 40px;
}

.section {
  margin-bottom: 80px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 32px;
}

.section-header.center {
  flex-direction: column;
  align-items: center;
  text-align: center;
  margin-bottom: 48px;
}

.section-header h2 {
  margin: 0 0 8px;
  font-size: 32px;
  font-weight: 700;
  color: #0f172a;
}

.section-desc {
  margin: 0;
  font-size: 16px;
  color: #64748b;
}

.view-more-btn {
  font-size: 15px;
  font-weight: 600;
  color: #10b981;
  display: inline-flex;
  align-items: center;
}

.view-more-btn:hover {
  color: #059669;
}

/* Features */
.feature-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 30px;
  margin-bottom: 80px;
}

.feature-card {
  background: #fff;
  border-radius: 24px;
  padding: 40px 32px;
  cursor: pointer;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
  transition: all 0.3s ease;
  border: 1px solid #f1f5f9;
}

.feature-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
  border-color: #e2e8f0;
}

.feature-icon-wrapper {
  width: 64px;
  height: 64px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 24px;
}

.feature-icon-wrapper.blue { background: #ecfdf5; color: #10b981; }
.feature-icon-wrapper.purple { background: #ede9fe; color: #8b5cf6; }
.feature-icon-wrapper.orange { background: #ffedd5; color: #f97316; }

.feature-card h3 {
  margin: 0 0 12px;
  font-size: 20px;
  font-weight: 700;
  color: #0f172a;
}

.feature-card p {
  margin: 0;
  font-size: 15px;
  color: #64748b;
  line-height: 1.6;
}

/* Spots */
.spot-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
}

.spot-card {
  background: #fff;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
  border: 1px solid #f1f5f9;
}

.spot-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 15px 25px -5px rgba(0, 0, 0, 0.1);
}

.spot-img {
  height: 200px;
  position: relative;
  overflow: hidden;
  background: #f1f5f9;
}

.spot-img img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.spot-card:hover .spot-img img {
  transform: scale(1.05);
}

.spot-img-placeholder {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #94a3b8;
}

.spot-category {
  position: absolute;
  top: 16px;
  left: 16px;
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(4px);
  padding: 4px 12px;
  border-radius: 100px;
  font-size: 12px;
  font-weight: 600;
  color: #0f172a;
}

.spot-info {
  padding: 20px;
}

.spot-info h3 {
  margin: 0 0 8px;
  font-size: 18px;
  font-weight: 700;
  color: #0f172a;
}

.spot-desc {
  margin: 0;
  font-size: 14px;
  color: #64748b;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  line-height: 1.5;
}

/* Routes */
.route-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.route-card {
  background: #fff;
  border-radius: 20px;
  padding: 24px;
  cursor: pointer;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
  border: 1px solid #f1f5f9;
  display: flex;
  flex-direction: column;
}

.route-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 15px 25px -5px rgba(0, 0, 0, 0.1);
  border-color: #a7f3d0;
}

.route-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.route-type-badge {
  padding: 4px 12px;
  background: #ecfdf5;
  color: #10b981;
  border-radius: 100px;
  font-size: 13px;
  font-weight: 600;
}

.route-arrow {
  color: #cbd5e1;
  transition: transform 0.3s ease, color 0.3s ease;
}

.route-card:hover .route-arrow {
  transform: translateX(4px);
  color: #10b981;
}

.route-card h3 {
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
  flex: 1;
}

.route-timeline {
  position: relative;
  padding-left: 12px;
}

.timeline-line {
  position: absolute;
  left: 15px;
  top: 8px;
  bottom: 8px;
  width: 2px;
  background: #a7f3d0;
  z-index: 0;
}

.route-spots {
  display: flex;
  flex-direction: column;
  gap: 12px;
  position: relative;
  z-index: 1;
}

.spot-node {
  display: flex;
  align-items: center;
  gap: 12px;
}

.node-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #fff;
  border: 2px solid #10b981;
}

.node-dot.more {
  border-color: #94a3b8;
  background: #f1f5f9;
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

/* Weather & Tide */
.weather-section {
  margin-bottom: 80px;
}

.weather-grid {
  display: grid;
  grid-template-columns: 320px 1fr;
  gap: 24px;
}

.weather-today-card {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border-radius: 24px;
  padding: 32px;
  color: #fff;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.weather-today-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
}

.weather-today-icon {
  opacity: 0.9;
}

.weather-today-temp {
  display: flex;
  align-items: flex-start;
}

.temp-num {
  font-size: 56px;
  font-weight: 700;
  line-height: 1;
}

.temp-unit {
  font-size: 20px;
  font-weight: 600;
  margin-top: 8px;
}

.weather-today-desc {
  font-size: 20px;
  font-weight: 600;
}

.weather-today-range {
  font-size: 14px;
  opacity: 0.8;
  margin-top: 4px;
}

.weather-today-details {
  display: flex;
  gap: 24px;
}

.weather-today-details .detail-item {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  opacity: 0.9;
}

.tide-block {
  background: rgba(255, 255, 255, 0.15);
  border-radius: 16px;
  padding: 16px;
  backdrop-filter: blur(10px);
}

.tide-title {
  font-size: 13px;
  font-weight: 600;
  opacity: 0.8;
  margin-bottom: 12px;
}

.tide-items {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-bottom: 8px;
}

.tide-item {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  font-weight: 500;
}

.tide-item.up { color: #fff; }
.tide-item.down { color: rgba(255, 255, 255, 0.8); }

.tide-height {
  font-size: 12px;
  opacity: 0.7;
  text-align: center;
  margin-top: 4px;
}

.weather-forecast {
  background: #fff;
  border-radius: 24px;
  padding: 24px;
  border: 1px solid #f1f5f9;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

.forecast-list {
  display: grid;
  grid-template-columns: repeat(8, 1fr);
  gap: 0;
  height: 100%;
}

.forecast-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  padding: 16px 8px;
  border-radius: 16px;
  transition: all 0.2s ease;
}

.forecast-item.active {
  background: #ecfdf5;
}

.forecast-item:hover {
  background: #f8fafc;
}

.forecast-day {
  font-size: 14px;
  font-weight: 600;
  color: #0f172a;
}

.forecast-date {
  font-size: 12px;
  color: #94a3b8;
}

.forecast-icon {
  color: #10b981;
  padding: 8px 0;
}

.forecast-weather {
  font-size: 13px;
  color: #64748b;
  font-weight: 500;
}

.forecast-temp {
  font-size: 14px;
  font-weight: 600;
  color: #0f172a;
}

.forecast-tide {
  display: flex;
  flex-direction: column;
  gap: 4px;
  align-items: center;
}

.tide-tag {
  font-size: 11px;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 100px;
}

.tide-tag.up {
  background: #ecfdf5;
  color: #10b981;
}

.tide-tag.down {
  background: #f1f5f9;
  color: #64748b;
}

/* Spot Open Status Badge */
.spot-status {
  position: absolute;
  top: 16px;
  right: 16px;
  padding: 4px 10px;
  border-radius: 100px;
  font-size: 11px;
  font-weight: 600;
  backdrop-filter: blur(4px);
}

.spot-status.open {
  background: rgba(16, 185, 129, 0.9);
  color: #fff;
}

.spot-status.closed {
  background: rgba(100, 116, 139, 0.9);
  color: #fff;
}

/* Responsive */
@media (max-width: 1024px) {
  .hero-content {
    flex-direction: column;
    text-align: center;
  }
  .hero-text {
    max-width: 100%;
  }
  .hero-actions {
    justify-content: center;
  }
  .hero-visual {
    display: none;
  }
  .feature-grid, .route-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .spot-grid {
    grid-template-columns: repeat(3, 1fr);
  }
  .weather-grid {
    grid-template-columns: 1fr;
  }
  .forecast-list {
    grid-template-columns: repeat(4, 1fr);
  }
}

@media (max-width: 768px) {
  .hero-section {
    padding: 60px 20px;
  }
  .hero-text h1 {
    font-size: 40px;
  }
  .content-container {
    padding: 0 20px;
  }
  .feature-grid, .route-grid {
    grid-template-columns: 1fr;
  }
  .spot-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .section-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }
}

@media (max-width: 480px) {
  .hero-actions {
    flex-direction: column;
  }
  .spot-grid {
    grid-template-columns: 1fr;
  }
}
</style>