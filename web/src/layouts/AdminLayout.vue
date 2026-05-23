<script setup>
import { ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  House, ArrowDown, Expand, Fold, Location, Guide, Food, Picture
} from '@element-plus/icons-vue'
import { useUserStore } from '@/stores/modules/user'
import defaultAvatar from '@/assets/images/default-avatar.png'

const userStore = useUserStore()
const adminInfo = computed(() => userStore.userInfo)
const route = useRoute()
const router = useRouter()
const isCollapsed = ref(false)

const menuItems = [
  { title: '工作台', index: '/admin/dashboard', icon: House },
  { title: '景点管理', index: '/admin/spots', icon: Location },
  { title: '路线管理', index: '/admin/routes', icon: Guide },
  { title: '美食管理', index: '/admin/foods', icon: Food },
]

const activeMenu = computed(() => route.path)
const toggleSidebar = () => { isCollapsed.value = !isCollapsed.value }

function handleDropdownSelect(command) {
  if (command === 'logout') {
    userStore.logout()
  }
}
</script>

<template>
  <div class="admin-layout">
    <aside class="sidebar" :class="{ collapsed: isCollapsed }">
      <div class="logo-box">
        <span class="logo-icon">🏝️</span>
        <transition name="fade-fast">
          <span class="logo-text" v-show="!isCollapsed">舟山旅游 · 管理端</span>
        </transition>
      </div>

      <el-menu :default-active="activeMenu" class="el-menu-vertical-custom" :collapse="isCollapsed"
        :unique-opened="true" :collapse-transition="false" router>
        <el-menu-item v-for="item in menuItems" :key="item.index" :index="item.index">
          <el-icon><component :is="item.icon" /></el-icon>
          <template #title>{{ item.title }}</template>
        </el-menu-item>
      </el-menu>
    </aside>

    <div class="main-wrapper" :class="{ collapsed: isCollapsed }">
      <header class="topbar">
        <div class="bar-left">
          <div class="icon-btn-wrapper" @click="toggleSidebar">
            <el-icon :size="20" v-if="isCollapsed"><Expand /></el-icon>
            <el-icon :size="20" v-else><Fold /></el-icon>
          </div>
        </div>
        <div class="bar-right">
          <el-dropdown class="user-dropdown" @command="handleDropdownSelect">
            <span class="el-dropdown-link">
              <el-avatar :size="32" :src="adminInfo?.avatarUrl || defaultAvatar" class="avatar" />
              <span class="username" v-show="!isCollapsed">{{ adminInfo?.nickname }}</span>
              <el-icon class="el-icon--right"><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="logout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </header>

      <main class="content-area" :class="route.meta.pageClass">
        <router-view v-slot="{ Component }">
          <transition name="fade-slide" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </main>
    </div>
  </div>
</template>

<style lang="scss" scoped>
.admin-layout { display: flex; height: 100vh; }

.sidebar {
  width: 220px; position: fixed; top: 0; left: 0; height: 100vh; z-index: 100;
  transition: width 0.3s cubic-bezier(0.2, 0, 0, 1);
  display: flex; flex-direction: column; overflow: hidden;
  background: #1d2939;
  &.collapsed { width: 64px; }

  .logo-box {
    height: 60px; display: flex; align-items: center; padding: 0 20px;
    flex-shrink: 0; overflow: hidden; gap: 12px;
    .logo-icon { font-size: 24px; }
    .logo-text { font-size: 16px; font-weight: 700; color: #fff; white-space: nowrap; }
  }

  .el-menu-vertical-custom {
    flex: 1; overflow-y: auto; overflow-x: hidden; border-right: none !important;
    background: transparent;
    :deep(.el-menu-item) {
      color: #cbd5e1;
      &:hover { background: rgba(255,255,255,0.08); }
      &.is-active { background: #0ea5e9; color: #fff; }
    }
  }
}

.main-wrapper {
  flex: 1; margin-left: 220px; display: flex; flex-direction: column;
  transition: margin-left 0.3s cubic-bezier(0.2, 0, 0, 1);
  min-width: 0; height: 100vh;
  &.collapsed { margin-left: 64px; }
}

.topbar {
  height: 60px; background: #fff; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 20px; position: sticky; top: 0; z-index: 90; flex-shrink: 0;

  .bar-left { display: flex; align-items: center; gap: 16px; }
  .bar-right { display: flex; align-items: center; gap: 20px; }

  .icon-btn-wrapper {
    display: flex; align-items: center; justify-content: center;
    width: 36px; height: 36px; border-radius: 50%; color: #3f3f3f; cursor: pointer;
    transition: background-color 0.2s;
    &:hover { background-color: #f5f7fa; }
  }

  .user-dropdown .el-dropdown-link {
    display: flex; align-items: center; gap: 8px; cursor: pointer;
    padding: 4px 10px; border-radius: 20px; transition: background-color 0.2s;
    &:hover { background-color: #f5f7fa; }
    .username { font-size: 14px; font-weight: 500; }
  }
}

.content-area {
  padding: 24px; flex: 1; overflow-y: auto; overflow-x: hidden;
  background-color: #f0f5ff;
}

.fade-fast-enter-active, .fade-fast-leave-active { transition: opacity 0.2s ease; }
.fade-fast-enter-from, .fade-fast-leave-to { opacity: 0; }
.fade-slide-enter-active, .fade-slide-leave-active { transition: all 0.3s ease; }
.fade-slide-enter-from, .fade-slide-leave-to { opacity: 0; transform: translateY(10px); }
</style>
