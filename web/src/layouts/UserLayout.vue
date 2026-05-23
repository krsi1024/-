<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/stores/modules/user'
import defaultAvatar from '@/assets/images/default-avatar.png'

const userStore = useUserStore()
const userInfo = computed(() => userStore.userInfo)
const route = useRoute()
const router = useRouter()

const navItems = [
  { title: '首页', path: '/user/home' },
  { title: '景点识别', path: '/user/recognize' },
  { title: '旅游路线', path: '/user/routes' },
  { title: '美食地图', path: '/user/foods' },
]

function handleLogout() {
  userStore.logout()
}
</script>

<template>
  <div class="user-layout">
    <header class="user-header">
      <div class="header-inner">
        <!-- Logo Area -->
        <div class="logo" @click="router.push('/user/home')">
          <span class="logo-icon">🏝️</span>
          <span class="logo-text">舟山<span>旅游</span></span>
        </div>
        
        <!-- Center Navigation -->
        <nav class="nav-menu">
          <router-link
            v-for="item in navItems"
            :key="item.path"
            :to="item.path"
            class="nav-item"
            :class="{ active: route.path === item.path }"
          >
            {{ item.title }}
          </router-link>
        </nav>

        <!-- Right User Area -->
        <div class="header-right">
          <template v-if="userInfo">
            <el-dropdown @command="handleLogout" placement="bottom-end">
              <div class="user-profile">
                <el-avatar :size="36" :src="userInfo.avatarUrl || defaultAvatar" class="avatar" />
                <span class="nick">{{ userInfo.nickname }}</span>
                <svg viewBox="0 0 24 24" width="16" height="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" class="dropdown-icon">
                  <polyline points="6 9 12 15 18 9"></polyline>
                </svg>
              </div>
              <template #dropdown>
                <el-dropdown-menu class="custom-dropdown">
                  <el-dropdown-item class="logout-item">退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
          <template v-else>
            <button class="login-btn" @click="router.push('/login')">登录 / 注册</button>
          </template>
        </div>
      </div>
    </header>

    <main class="user-main">
      <router-view v-slot="{ Component }">
        <transition name="fade-slide" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>
  </div>
</template>

<style lang="scss" scoped>
.user-layout {
  min-height: 100vh;
  background: #f8fafc;
  display: flex;
  flex-direction: column;
}

.user-header {
  position: sticky;
  top: 0;
  z-index: 100;
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(16px) saturate(120%);
  border-bottom: 1px solid rgba(0, 0, 0, 0.04);
  transition: all 0.3s ease;

  .header-inner {
    max-width: 1280px;
    margin: 0 auto;
    height: 76px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 40px;
  }
}

/* Logo */
.logo {
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  user-select: none;

  .logo-icon { 
    font-size: 28px; 
    transform: translateY(-2px);
  }
  
  .logo-text { 
    font-size: 22px; 
    font-weight: 800; 
    color: #0f172a;
    letter-spacing: 0.5px;
    
    span {
      color: #10b981;
    }
  }
}

/* Navigation */
.nav-menu {
  display: flex;
  align-items: center;
  gap: 48px;
  
  .nav-item {
    position: relative;
    font-size: 16px;
    font-weight: 500;
    color: #64748b;
    text-decoration: none;
    padding: 8px 0;
    transition: color 0.3s ease;
    
    &:hover { 
      color: #10b981; 
    }
    
    &.active { 
      color: #10b981;
      font-weight: 600;
    }

    /* Animated Underline */
    &::after {
      content: '';
      position: absolute;
      bottom: 0;
      left: 50%;
      transform: translateX(-50%);
      width: 0;
      height: 3px;
      background: #10b981;
      border-radius: 3px;
      transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }

    &:hover::after,
    &.active::after {
      width: 100%;
    }
  }
}

/* Right Area */
.header-right {
  display: flex;
  align-items: center;
  min-width: 140px;
  justify-content: flex-end;
}

.user-profile {
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  padding: 6px 12px 6px 6px;
  border-radius: 100px;
  transition: background-color 0.2s ease;

  &:hover {
    background-color: rgba(0, 0, 0, 0.03);
  }

  .avatar {
    border: 1px solid rgba(0, 0, 0, 0.08);
  }

  .nick { 
    font-size: 15px; 
    font-weight: 600; 
    color: #1e293b; 
  }

  .dropdown-icon {
    color: #94a3b8;
    transition: transform 0.2s ease;
  }

  &:hover .dropdown-icon {
    color: #1e293b;
  }
}

.login-btn {
  background: #10b981;
  color: #fff;
  border: none;
  padding: 10px 24px;
  font-size: 15px;
  font-weight: 600;
  border-radius: 12px;
  cursor: pointer;
  box-shadow: 0 4px 12px -2px rgba(16, 185, 129, 0.3);
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);

  &:hover {
    background: #059669;
    transform: translateY(-2px);
    box-shadow: 0 8px 16px -4px rgba(16, 185, 129, 0.4);
  }
  
  &:active {
    transform: translateY(0);
  }
}

/* Dropdown Customization */
:deep(.custom-dropdown) {
  border-radius: 12px;
  padding: 8px;
  border: 1px solid rgba(0, 0, 0, 0.04);
  box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);

  .el-dropdown-menu__item {
    border-radius: 8px;
    padding: 8px 20px;
    font-size: 14px;
    font-weight: 500;
    color: #475569;
    transition: all 0.2s ease;

    &:hover {
      background-color: #f1f5f9;
      color: #0f172a;
    }

    &.logout-item:hover {
      background-color: #fef2f2;
      color: #ef4444;
    }
  }
}

/* Main Content Area */
.user-main {
  flex: 1;
  display: flex;
  flex-direction: column;
}

/* Page Transitions */
.fade-slide-enter-active, 
.fade-slide-leave-active { 
  transition: opacity 0.3s ease, transform 0.3s ease; 
}
.fade-slide-enter-from, 
.fade-slide-leave-to { 
  opacity: 0; 
  transform: translateY(10px); 
}
</style>