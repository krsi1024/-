import request from '@/utils/request'

export function getReviewPage(params) {
  return request({ url: '/users/merchant/review/page/', method: 'get', params })
}

export function replyReview(data) {
  return request({ url: '/users/merchant/review/reply/', method: 'post', data })
}
