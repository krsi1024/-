import request from '@/utils/request'

export function getFoods(params) {
  return request({ url: '/foods', method: 'get', params })
}

export function getAllFoods() {
  return request({ url: '/foods/all', method: 'get' })
}

export function getFood(id) {
  return request({ url: `/foods/${id}`, method: 'get' })
}

export function createFood(data) {
  return request({ url: '/foods', method: 'post', data })
}

export function updateFood(id, data) {
  return request({ url: `/foods/${id}`, method: 'put', data })
}

export function deleteFood(id) {
  return request({ url: `/foods/${id}`, method: 'delete' })
}

export function getFoodsBySpot(spotId) {
  return request({ url: `/foods/by-spot/${spotId}`, method: 'get' })
}
