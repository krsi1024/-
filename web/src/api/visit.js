import request from '@/utils/request'

export function recordVisit(path) {
  return request({ url: '/visit/record', method: 'post', data: { path } })
}

export function getVisitStats() {
  return request({ url: '/visit/stats', method: 'get' })
}
