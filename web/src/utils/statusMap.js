/**
 * 统一的状态映射配置
 * 用于统一管理系统中所有状态的中文显示文本
 */

// 小说状态映射
export const novelStatusMap = {
  'serial': '连载中',
  'finished': '已完结',
  'reviewing': '审核中',
  'draft': '草稿',
  'rejected': '审核失败',
  'blocked': '已屏蔽'
}

// 章节状态映射
export const chapterStatusMap = {
  'published': '已发布',
  'scheduled': '定时发布',
  'rejected': '已违规',
  'draft': '草稿'
}

// 章节检测状态映射
export const chapterDetectionMap = {
  0: '未检测',
  1: '已检测'
}

// 用户状态映射
export const userStatusMap = {
  'active': '正常',
  'banned': '已封禁'
}

// 审核操作类型映射
export const auditActionMap = {
  'approve': '审核通过',
  'reject': '审核驳回',
  'detect_pass': '检测通过',
  'detect_reject': '检测违规'
}

// 风险等级映射
export const riskLevelMap = {
  'high': '高风险',
  'warning': '中风险',
  'safe': '低风险'
}

// 统一获取状态文本的函数
export const getNovelStatusText = (status) => {
  return novelStatusMap[status] || status
}

export const getChapterStatusText = (status) => {
  return chapterStatusMap[status] || status
}

export const getUserStatusText = (status) => {
  return userStatusMap[status] || status
}

export const getAuditActionText = (action) => {
  return auditActionMap[action] || action
}

export const getRiskLevelText = (level) => {
  return riskLevelMap[level] || level
}

export const getChapterDetectionText = (detection) => {
  return chapterDetectionMap[detection] || detection
}

