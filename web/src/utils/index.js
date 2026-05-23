/**
 * 通用工具函数集合
 */
import defaultAvatar from '@/assets/images/default-avatar.png'
import emptyNovel from '@/assets/images/empty-novel.png'

/**
 * 获取小说封面图片
 * 如果 URL 为空，则返回默认封面
 * @param {string} url - 图片链接
 * @returns {string} 处理后的图片链接
 */
export function getCoverUrl(url) {
  return url || emptyNovel
}

/**
 * 获取用户头像
 * 如果 URL 为空，则返回默认头像
 * @param {string} url - 头像链接
 * @returns {string} 处理后的头像链接
 */
export function getAvatarUrl(url) {
  return url || defaultAvatar
}

/**
 * 格式化字数显示
 * 大于1万字显示为 "x.x万字"，否则显示 "x字"
 * @param {number} words - 字数
 * @returns {string} 格式化后的字符串
 */
export function formatWords(words) {
  if (!words) return '0字'
  if (words >= 10000) {
    return (words / 10000).toFixed(1) + '万字'
  }
  return words + '字'
}

/**
 * 格式化数值显示 (中文单位)
 * 大于1万显示为 "x.x万"，否则原样显示
 * @param {number} num - 数值
 * @returns {string} 格式化后的字符串
 */
export function formatNumber(num) {
  if (!num) return '0'
  if (num >= 10000) {
    return (num / 10000).toFixed(1) + '万'
  }
  return num.toString()
}

/**
 * 格式化更新时间 (相对时间 - 详细版)
 * 显示规则：分钟前 -> 小时前 -> 天前 -> 具体日期(yyyy-mm-dd)
 * @param {string|Date} time - 时间字符串或对象
 * @returns {string} 格式化后的时间描述
 */
export function formatUpdateTime(time) {
  if (!time) return '未知时间'

  const now = new Date()
  const updateTime = new Date(time)
  const diff = now - updateTime

  const minutes = Math.floor(diff / (1000 * 60))
  const hours = Math.floor(diff / (1000 * 60 * 60))
  const days = Math.floor(diff / (1000 * 60 * 60 * 24))

  if (minutes < 60) {
    return `${minutes}分钟前`
  } else if (hours < 24) {
    return `${hours}小时前`
  } else if (days < 7) {
    return `${days}天前`
  } else {
    return time.split(' ')[0] // 返回日期部分
  }
}

/**
 * 格式化时间 (相对时间 - 简略版)
 * 显示规则：刚刚 -> 分钟前 -> 小时前 -> 本地日期格式
 * @param {string|Date} t - 时间
 * @returns {string} 格式化后的时间描述
 */
export function formatTime(t) {
  if (!t) return ''
  const d = new Date(t),
    n = new Date()
  const diff = (n - d) / 1000
  if (diff < 60) return '刚刚'
  if (diff < 3600) return Math.floor(diff / 60) + '分钟前'
  if (diff < 86400) return Math.floor(diff / 3600) + '小时前'
  return d.toLocaleDateString()
}

/**
 * 手机号脱敏处理
 * 保留前3后4，中间用 * 代替
 * @param {string} phone - 手机号
 * @returns {string} 脱敏后的手机号
 */
export function maskPhone(phone) {
  return phone?.replace(/(\d{3})\d{4}(\d{4})/, '$1****$2') || ''
}

/**
 * 格式化数值 (英文单位 'w')
 * 大于1万显示为 "x.xw"，否则显示千分位分隔
 * @param {number} num - 数值
 * @returns {string|number} 格式化后的结果
 */
export function formatNum(num) {
  if (!num) return 0
  return num >= 10000 ? (num / 10000).toFixed(1) + 'w' : num.toLocaleString()
}