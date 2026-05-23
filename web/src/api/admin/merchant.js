import request from '@/utils/request'

export function getMerchantPage(params) {
  return request({
    url: '/users/admin/merchant/page/',
    method: 'get',
    params
  })
}

export function verifyMerchant(data) {
  return request({
    url: '/users/admin/merchant/verify/',
    method: 'post',
    data
  })
}

export function toggleOpen(data) {
  return request({
    url: '/users/admin/merchant/toggle-open/',
    method: 'post',
    data
  })
}
