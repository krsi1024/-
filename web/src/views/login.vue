<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/modules/user'
import { ElMessage } from 'element-plus'
import * as authApi from '@/api/auth'
import logoImg from '@/assets/logo.png'

const router = useRouter()
const userStore = useUserStore()
const isRegister = ref(false)
const loading = ref(false)
const form = ref({ phone: '', password: '', nickname: '' })

async function handleSubmit() {
  if (!form.value.phone || !form.value.password) {
    return ElMessage.warning('请填写完整信息')
  }
  loading.value = true
  try {
    let res
    if (isRegister.value) {
      res = await authApi.register(form.value)
    } else {
      res = await authApi.login(form.value)
    }
    await userStore.login(res)
    const role = res.user?.role
    router.push(role === 'admin' ? '/admin/dashboard' : '/user/home')
  } catch (e) {
  } finally {
    loading.value = false
  }
}

function toggleMode() {
  isRegister.value = !isRegister.value
  form.value = { phone: '', password: '', nickname: '' }
}
</script>

<template>
  <div class="login-container">
    <div class="login-card-wrapper">
      <div class="login-left">
        <div class="left-content">
          <div class="brand">
            <div class="brand-icon">
              <img :src="logoImg" alt="logo" />
            </div>
            <h1>舟山旅游</h1>
            <p>千岛之城 · 碧海蓝天</p>
          </div>
          
          <div class="features">
            <div class="feature-item">
              <div class="feature-icon">
                <svg viewBox="0 0 24 24" width="20" height="20" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"></path>
                  <circle cx="12" cy="13" r="4"></circle>
                </svg>
              </div>
              <span>AI智能景点识别</span>
            </div>
            <div class="feature-item">
              <div class="feature-icon">
                <svg viewBox="0 0 24 24" width="20" height="20" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                  <polygon points="3 6 9 3 15 6 21 3 21 18 15 21 9 18 3 21"></polygon>
                  <line x1="9" y1="3" x2="9" y2="18"></line>
                  <line x1="15" y1="6" x2="15" y2="21"></line>
                </svg>
              </div>
              <span>个性化旅游路线</span>
            </div>
            <div class="feature-item">
              <div class="feature-icon">
                <svg viewBox="0 0 24 24" width="20" height="20" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M18 8h1a4 4 0 0 1 0 8h-1"></path>
                  <path d="M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z"></path>
                  <line x1="6" y1="1" x2="6" y2="4"></line>
                  <line x1="10" y1="1" x2="10" y2="4"></line>
                  <line x1="14" y1="1" x2="14" y2="4"></line>
                </svg>
              </div>
              <span>特色美食推荐</span>
            </div>
          </div>
        </div>
      </div>

      <div class="login-right">
        <div class="login-box">
          <div class="login-header">
            <h2>{{ isRegister ? '注册账号' : '欢迎回来' }}</h2>
            <p class="subtitle">{{ isRegister ? '创建您的舟山旅游专属账号' : '登录以体验完整的旅游服务' }}</p>
          </div>

          <el-form @submit.prevent="handleSubmit" class="login-form">
            <el-form-item>
              <el-input
                v-model="form.phone"
                placeholder="请输入手机号/账号"
                size="large"
              >
                <template #prefix>
                  <svg viewBox="0 0 24 24" width="18" height="18" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                    <circle cx="12" cy="7" r="4"></circle>
                  </svg>
                </template>
              </el-input>
            </el-form-item>
            
            <el-form-item v-if="isRegister">
              <el-input
                v-model="form.nickname"
                placeholder="请输入昵称"
                size="large"
              >
                <template #prefix>
                  <svg viewBox="0 0 24 24" width="18" height="18" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                    <circle cx="12" cy="7" r="4"></circle>
                  </svg>
                </template>
              </el-input>
            </el-form-item>
            
            <el-form-item>
              <el-input
                v-model="form.password"
                type="password"
                placeholder="请输入密码"
                size="large"
                show-password
                @keyup.enter="handleSubmit"
              >
                <template #prefix>
                  <svg viewBox="0 0 24 24" width="18" height="18" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
                    <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                    <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                  </svg>
                </template>
              </el-input>
            </el-form-item>

            <el-button
              type="primary"
              size="large"
              :loading="loading"
              class="submit-btn"
              @click="handleSubmit"
            >
              {{ isRegister ? '注 册' : '登 录' }}
            </el-button>
          </el-form>

          <div class="action-links">
            <span class="hint-text">{{ isRegister ? '已有账号？' : '还没有账号？' }}</span>
            <el-button link type="primary" @click="toggleMode" class="switch-btn">
              {{ isRegister ? '立即登录' : '立即注册' }}
            </el-button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.login-container {
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
  padding: 20px;
}

.login-card-wrapper {
  display: flex;
  width: 100%;
  max-width: 1000px;
  height: 640px;
  background: #fff;
  border-radius: 32px;
  box-shadow: 0 30px 60px -12px rgba(16, 185, 129, 0.15);
  overflow: hidden;
}

.login-left {
  flex: 1.2;
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  position: relative;
  overflow: hidden;
}

.login-left::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0) 60%);
  animation: rotate 20s linear infinite;
}

@keyframes rotate {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.left-content {
  position: relative;
  z-index: 1;
  color: #fff;
  padding: 60px;
  width: 100%;
  max-width: 420px;
}

.brand {
  text-align: center;
  margin-bottom: 60px;
}

.brand-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 150px;
  height: 150px;
  margin-bottom: 10px;
  transition: transform 0.3s ease;
}

.brand-icon img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

.brand h1 {
  font-size: 36px;
  font-weight: 800;
  margin: 0 0 12px;
  letter-spacing: 2px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.brand p {
  font-size: 16px;
  opacity: 0.9;
  letter-spacing: 4px;
  margin: 0;
  font-weight: 500;
}

.features {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.feature-item {
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 16px 24px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  font-size: 16px;
  font-weight: 600;
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  transition: all 0.3s ease;
}

.feature-item:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: rgba(255, 255, 255, 0.3);
}

.feature-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 12px;
}

.login-right {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 60px;
  background: #fff;
}

.login-box {
  width: 100%;
  max-width: 380px;
}

.login-header {
  margin-bottom: 40px;
}

.login-header h2 {
  margin: 0 0 12px;
  font-size: 32px;
  font-weight: 800;
  color: #0f172a;
}

.subtitle {
  margin: 0;
  font-size: 15px;
  color: #64748b;
  font-weight: 500;
}

.login-form {
  margin-bottom: 32px;
}

:deep(.el-input__wrapper) {
  padding: 8px 20px;
  border-radius: 16px;
  box-shadow: 0 0 0 1px #e2e8f0 inset;
  background-color: #f8fafc;
  transition: all 0.3s ease;
}

:deep(.el-input__wrapper:hover),
:deep(.el-input__wrapper.is-focus) {
  box-shadow: 0 0 0 2px #10b981 inset;
  background-color: #fff;
}

:deep(.el-input__prefix) {
  color: #94a3b8;
  margin-right: 12px;
}

:deep(.el-input__inner) {
  font-size: 16px;
  height: 40px;
}

.submit-btn {
  width: 100%;
  height: 56px;
  font-size: 18px;
  font-weight: 700;
  border-radius: 16px;
  margin-top: 16px;
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border: none;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 10px 20px -10px rgba(16, 185, 129, 0.5);
}

.submit-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 15px 25px -10px rgba(16, 185, 129, 0.6);
}

.submit-btn:active {
  transform: translateY(0);
}

.action-links {
  text-align: center;
  margin-bottom: 32px;
}

.hint-text {
  color: #64748b;
  font-size: 15px;
  margin-right: 8px;
}

.switch-btn {
  font-size: 15px;
  font-weight: 700;
  color: #10b981;
}

.switch-btn:hover {
  color: #059669;
}

.admin-hint {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 16px;
  background: #f8fafc;
  border-radius: 16px;
  color: #64748b;
  font-size: 14px;
  font-weight: 500;
  border: 1px dashed #cbd5e1;
}

@media (max-width: 768px) {
  .login-card-wrapper {
    flex-direction: column;
    height: auto;
    max-width: 480px;
  }
  .login-left {
    padding: 40px 20px;
  }
  .login-right {
    padding: 40px 24px;
  }
}
</style>