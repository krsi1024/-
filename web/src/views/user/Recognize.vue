<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import * as recognitionApi from '@/api/recognition'
import AMapRoute from '@/components/AMapRoute.vue'

const uploading = ref(false)
const previewUrl = ref('')
const result = ref(null)

function handleFileChange(uploadFile) {
  if (!uploadFile.raw) return
  previewUrl.value = URL.createObjectURL(uploadFile.raw)
  doRecognize(uploadFile.raw)
}

async function doRecognize(file) {
  uploading.value = true
  result.value = null
  try {
    const res = await recognitionApi.recognizeImage(file)
    result.value = res
    if (res.recognized_spot) {
      ElMessage.success(`识别成功：${res.recognized_spot.name}`)
    } else {
      ElMessage.warning('未能识别出景点，请更换图片重试')
    }
  } catch (e) {
    ElMessage.error('识别失败，请重试')
  } finally {
    uploading.value = false
  }
}
</script>

<template>
  <div class="recognize-page">
    <div class="page-header">
      <div class="header-decoration"></div>
      <div class="header-content">
        <h2 class="page-title">AI 智能识别</h2>
        <p class="page-desc">上传一张风景照，帮你发现舟山的宝藏角落</p>
      </div>
      <div class="header-icon">
        <img src="../../assets/a31.png" alt="">
      </div>
    </div>

    <div class="main-container">
      <div class="upload-section" :class="{ 'has-result': result }">
        <el-upload
          class="upload-area"
          drag
          :auto-upload="false"
          :show-file-list="false"
          accept="image/*"
          @change="handleFileChange"
        >
          <div v-if="previewUrl" class="preview-box">
            <img :src="previewUrl" class="preview-img" />
            <div class="overlay" :class="{ 'is-uploading': uploading }">
              <div v-if="uploading" class="scanning-content">
                <div class="loading-spinner"></div>
                <span>正在识别中...</span>
              </div>
              <div v-else class="re-upload-btn">
                <span>重新上传</span>
              </div>
            </div>
          </div>
          <div v-else class="upload-placeholder">
            <div class="upload-icon">
              <svg viewBox="0 0 24 24" width="48" height="48" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round">
                <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                <circle cx="8.5" cy="8.5" r="1.5"></circle>
                <polyline points="21 15 16 10 5 21"></polyline>
              </svg>
            </div>
            <h3>点击或拖拽图片到此处</h3>
            <p class="hint">支持 JPG / PNG 格式</p>
          </div>
        </el-upload>
      </div>

      <div class="result-section" v-if="result">
        <div v-if="result.recognized_spot" class="result-content">
          <div class="result-card">
            <div class="card-bg"></div>
            <div class="card-header">
              <div class="type-badge">识别成功</div>
              <div class="confidence" v-if="result.confidence">
                相似度 {{ (result.confidence * 100).toFixed(0) }}%
              </div>
            </div>
            <div class="spot-info">
              <h3>{{ result.recognized_spot.name }}</h3>
              <div class="tags" v-if="result.recognized_spot.category">
                <span class="category-tag">{{ result.recognized_spot.category }}</span>
              </div>
              <p class="desc">{{ result.recognized_spot.description || '暂无描述' }}</p>
            </div>
          </div>

          <div v-if="result.matched_routes?.length" class="matched-routes">
            <h3 class="section-title">推荐路线</h3>
            <div class="route-list">
              <div v-for="r in result.matched_routes" :key="r.id" class="route-card">
                <div class="card-bg"></div>
                <div class="route-card-header">
                  <div class="route-type-badge">{{ r.route_type }}</div>
                </div>
                <div class="route-content">
                  <h3>{{ r.name }}</h3>
                  <p class="route-desc">{{ r.description }}</p>
                  
                  <div class="route-timeline">
                    <div class="timeline-line"></div>
                    <div class="route-spots">
                      <div v-for="(s, i) in (r.spots || [])" :key="i" class="spot-node">
                        <div class="node-dot" :class="{ 'active': s.id === result.recognized_spot.id }"></div>
                        <span class="node-name" :class="{ 'active': s.id === result.recognized_spot.id }">
                          {{ s.name }}
                          <span v-if="s.id === result.recognized_spot.id" class="current-tag">当前位置</span>
                        </span>
                      </div>
                    </div>
                  </div>
                  
                  <div class="map-container">
                    <AMapRoute :spots="r.spots || []" :foods="result.nearby_foods || []" height="300px" />
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div v-if="result.nearby_foods?.length" class="nearby-foods">
            <h3 class="section-title">附近美食</h3>
            <div class="food-list">
              <div v-for="f in result.nearby_foods" :key="f.id" class="food-card">
                <div class="food-img">
                  <img v-if="f.images?.length" :src="f.images[0]" />
                  <div v-else class="food-placeholder">
                    <svg viewBox="0 0 24 24" width="24" height="24" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"></path>
                      <path d="M7 2v20"></path>
                      <path d="M21 15V2v0a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"></path>
                    </svg>
                  </div>
                </div>
                <div class="food-info">
                  <div class="food-header">
                    <strong>{{ f.name }}</strong>
                    <span v-if="f.price_range" class="price">{{ f.price_range }}</span>
                  </div>
                  <div class="food-tags">
                    <span class="food-tag" v-if="f.category">{{ f.category }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div v-else class="empty-state">
          <div class="empty-icon">
            <svg viewBox="0 0 24 24" width="64" height="64" stroke="currentColor" stroke-width="1" fill="none" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="10"></circle>
              <line x1="12" y1="8" x2="12" y2="12"></line>
              <line x1="12" y1="16" x2="12.01" y2="16"></line>
            </svg>
          </div>
          <h3>未能识别该图片</h3>
          <p>请尝试上传更清晰的风景照片</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.recognize-page {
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
  gap: 32px;
}

.upload-section {
  transition: all 0.5s ease;
}

.upload-section.has-result {
  max-width: 600px;
  margin: 0 auto;
}

:deep(.el-upload) {
  width: 100%;
}

:deep(.el-upload-dragger) {
  background: #fff;
  border-radius: 24px;
  border: 1px dashed #cbd5e1;
  padding: 0;
  min-height: 280px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  overflow: hidden;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

:deep(.el-upload-dragger:hover) {
  border-color: #10b981;
  background: #f8fafc;
}

.upload-placeholder {
  text-align: center;
  padding: 40px;
}

.upload-icon {
  color: #94a3b8;
  margin-bottom: 16px;
  transition: all 0.3s ease;
}

:deep(.el-upload-dragger:hover) .upload-icon {
  color: #10b981;
  transform: translateY(-4px);
}

.upload-placeholder h3 {
  margin: 0 0 8px;
  font-size: 18px;
  font-weight: 600;
  color: #334155;
}

.upload-placeholder .hint {
  margin: 0;
  font-size: 14px;
  color: #94a3b8;
}

.preview-box {
  position: relative;
  width: 100%;
  height: 100%;
  min-height: 280px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f1f5f9;
}

.preview-img {
  width: 100%;
  height: 100%;
  max-height: 400px;
  object-fit: cover;
}

.overlay {
  position: absolute;
  inset: 0;
  background: rgba(255, 255, 255, 0.9);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s ease;
  backdrop-filter: blur(4px);
}

.preview-box:hover .overlay,
.overlay.is-uploading {
  opacity: 1;
}

.re-upload-btn {
  background: #fff;
  color: #10b981;
  padding: 10px 24px;
  border-radius: 100px;
  font-size: 15px;
  font-weight: 600;
  border: 1px solid #10b981;
  cursor: pointer;
  transition: all 0.3s ease;
}

.re-upload-btn:hover {
  background: #10b981;
  color: #fff;
}

.scanning-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  color: #10b981;
  font-size: 16px;
  font-weight: 600;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 3px solid #ecfdf5;
  border-top-color: #10b981;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.result-content {
  display: flex;
  flex-direction: column;
  gap: 32px;
}

.result-card, .route-card, .food-card {
  position: relative;
  background: #fff;
  border-radius: 24px;
  padding: 32px;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05), 0 4px 6px -2px rgba(0, 0, 0, 0.025);
  border: 1px solid rgba(226, 232, 240, 0.8);
  overflow: hidden;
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
}

.card-header, .route-card-header {
  position: relative;
  z-index: 1;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.type-badge, .route-type-badge {
  padding: 6px 16px;
  background: linear-gradient(135deg, #ecfdf5, #d1fae5);
  color: #047857;
  border-radius: 100px;
  font-size: 13px;
  font-weight: 700;
}

.confidence {
  font-size: 13px;
  color: #64748b;
  font-weight: 500;
}

.spot-info, .route-content {
  position: relative;
  z-index: 1;
}

.spot-info h3, .route-content h3 {
  margin: 0 0 16px;
  font-size: 24px;
  font-weight: 700;
  color: #0f172a;
}

.tags {
  margin-bottom: 20px;
}

.category-tag {
  font-size: 13px;
  font-weight: 600;
  color: #10b981;
  background: #ecfdf5;
  padding: 6px 16px;
  border-radius: 100px;
}

.desc, .route-desc {
  margin: 0;
  color: #64748b;
  font-size: 15px;
  line-height: 1.6;
}

.route-desc {
  margin-bottom: 24px;
}

.section-title {
  margin: 0 0 24px;
  font-size: 20px;
  font-weight: 700;
  color: #0f172a;
}

.route-list {
  display: flex;
  flex-direction: column;
  gap: 24px;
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
}

.node-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #fff;
  border: 2px solid #cbd5e1;
  box-shadow: 0 0 0 4px #f8fafc;
  transition: all 0.3s ease;
}

.node-dot.active {
  border-color: #10b981;
  box-shadow: 0 0 0 4px #ecfdf5;
  background: #10b981;
}

.node-name {
  font-size: 14px;
  color: #64748b;
  font-weight: 500;
  display: flex;
  align-items: center;
  gap: 8px;
}

.node-name.active {
  color: #0f172a;
  font-weight: 600;
}

.current-tag {
  font-size: 12px;
  background: #ecfdf5;
  color: #10b981;
  padding: 2px 8px;
  border-radius: 100px;
}

.map-container {
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid #e2e8f0;
}

.food-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
}

.food-card {
  padding: 20px;
  display: flex;
  gap: 16px;
  transition: all 0.3s ease;
}

.food-card:hover {
  transform: translateY(-4px);
  border-color: #a7f3d0;
  box-shadow: 0 15px 20px -5px rgba(16, 185, 129, 0.1);
}

.food-img {
  width: 80px;
  height: 80px;
  border-radius: 12px;
  overflow: hidden;
  flex-shrink: 0;
  background: #f1f5f9;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #94a3b8;
}

.food-img img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.food-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 8px;
}

.food-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
}

.food-header strong {
  font-size: 16px;
  font-weight: 600;
  color: #0f172a;
}

.price {
  font-size: 14px;
  font-weight: 600;
  color: #10b981;
}

.food-tag {
  font-size: 12px;
  color: #64748b;
  background: #f1f5f9;
  padding: 4px 10px;
  border-radius: 100px;
}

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
  }
  
  .result-card, .route-card {
    padding: 20px;
  }
}
</style>