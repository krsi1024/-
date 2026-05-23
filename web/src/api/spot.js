import request from '@/utils/request'

export function getSpots(params) {
  return request({ url: '/spots', method: 'get', params })
}

export function getAllSpots() {
  return request({ url: '/spots/all', method: 'get' })
}

export function getSpot(id) {
  return request({ url: `/spots/${id}`, method: 'get' })
}

export function createSpot(data) {
  return request({ url: '/spots', method: 'post', data })
}

export function updateSpot(id, data) {
  return request({ url: `/spots/${id}`, method: 'put', data })
}

export function deleteSpot(id) {
  return request({ url: `/spots/${id}`, method: 'delete' })
}

export function uploadImage(file) {
  const formData = new FormData()
  formData.append('file', file)
  return request({ url: '/spots/upload', method: 'post', data: formData, headers: { 'Content-Type': 'multipart/form-data' } })
}
