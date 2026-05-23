import request from '@/utils/request'

export function getDashboardStats() {
  return request({
    url: '/users/admin/dashboard/stats/',
    method: 'get'
  })
}
