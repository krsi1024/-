import request from '@/utils/request'

export function getOrderPage(params) {
  return request({
    url: '/users/admin/order/page/',
    method: 'get',
    params
  })
}

export function cancelOrder(data) {
  return request({
    url: '/users/admin/order/cancel/',
    method: 'post',
    data
  })
}

export function deleteOrder(data) {
  return request({
    url: '/users/admin/order/delete/',
    method: 'post',
    data
  })
}