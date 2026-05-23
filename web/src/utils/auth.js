import { useUserStore } from '@/stores/modules/user'
import { ElMessage, ElMessageBox } from 'element-plus'
import router from '@/router'

/**
 * 检查用户是否已登录
 * @returns {boolean} 是否已登录
 */
export function isLoggedIn() {
  const userStore = useUserStore()
  return userStore.isLogin && userStore.userInfo
}

/**
 * 检查用户角色
 * @param {string} role - 需要的角色
 * @returns {boolean} 是否有该角色
 */
export function hasRole(role) {
  const userStore = useUserStore()
  if (!userStore.userInfo || !userStore.userInfo.role) return false
  
  const userRole = userStore.userInfo.role.toLowerCase()
  const targetRole = role.toLowerCase()
  
  // 管理员拥有所有权限
  if (userRole === 'admin') return true
  
  // 不区分大小写比较
  return userRole === targetRole
}

/**
 * 执行需要登录的操作
 * 如果未登录，显示确认框引导用户登录
 * @param {Function} action - 需要执行的操作
 * @param {string} message - 未登录时的提示信息
 * @returns {Promise<any>} 操作结果
 */
export async function withAuth(action, message = '此操作需要登录，是否前往登录？') {
  if (isLoggedIn()) {
    return await action()
  }
  
  try {
    await ElMessageBox.confirm(message, '提示', {
      confirmButtonText: '去登录',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    // 保存当前页面，登录后跳转回来
    sessionStorage.setItem('redirect', window.location.pathname + window.location.search)
    
    // 触发登录弹窗
    window.dispatchEvent(new CustomEvent('show-login'))
    
  } catch {
    // 用户取消
    return Promise.reject(new Error('用户取消'))
  }
}

/**
 * 创建需要登录的函数装饰器
 * 如果未登录，自动触发登录弹窗
 * @param {Function} action - 需要执行的操作
 * @returns {Function} 装饰后的函数
 */
export function requireLogin(action) {
  return async (...args) => {
    if (!isLoggedIn()) {
      // 触发登录弹窗
      window.dispatchEvent(new CustomEvent('show-login'))
      return
    }
    return await action(...args)
  }
}

/**
 * 执行需要特定角色的操作
 * @param {Function} action - 需要执行的操作
 * @param {string} requiredRole - 需要的角色
 * @param {string} message - 无权限时的提示信息
 * @returns {Promise<any>} 操作结果
 */
export async function withRole(action, requiredRole, message = '您没有权限执行此操作') {
  if (!isLoggedIn()) {
    return await withAuth(action, '此操作需要登录，是否前往登录？')
  }
  
  if (!hasRole(requiredRole)) {
    ElMessage.error(message)
    return Promise.reject(new Error(message))
  }
  
  return await action()
}

/**
 * 获取当前用户信息
 * @returns {Object|null} 用户信息
 */
export function getCurrentUser() {
  const userStore = useUserStore()
  return userStore.userInfo
}

/**
 * 获取当前用户ID
 * @returns {number|null} 用户ID
 */
export function getCurrentUserId() {
  const userStore = useUserStore()
  return userStore.userInfo?.id || null
}

/**
 * 获取当前用户角色
 * @returns {string|null} 用户角色
 */
export function getCurrentUserRole() {
  const userStore = useUserStore()
  return userStore.userInfo?.role || null
}

