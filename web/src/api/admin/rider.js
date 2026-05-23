import request from '@/utils/request'

export function getRiderPage(params) {
  return request({
    url: '/users/admin/rider/page/',
    method: 'get',
    params
  })
}
