import request from '@/utils/request'

export function getOrderPage(params) {
  return request({
    url: '/users/merchant/order/page/',
    method: 'get',
    params
  })
}

export function acceptOrder(data) {
  return request({
    url: '/users/merchant/order/accept/',
    method: 'post',
    data
  })
}

export function cancelOrder(data) {
  return request({
    url: '/users/merchant/order/cancel/',
    method: 'post',
    data
  })
}
