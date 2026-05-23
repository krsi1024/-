import request from '@/utils/request'

export function getProductPage(params) {
  return request({
    url: '/users/merchant/product/page/',
    method: 'get',
    params
  })
}

export function saveProduct(data) {
  const formData = new FormData()
  Object.keys(data).forEach(key => {
    if (key === 'imageFile') {
      if (data.imageFile) formData.append('image', data.imageFile)
    } else if (data[key] !== null && data[key] !== undefined) {
      formData.append(key, data[key])
    }
  })
  return request({
    url: '/users/merchant/product/save/',
    method: 'post',
    data: formData,
    headers: { 'Content-Type': 'multipart/form-data' }
  })
}

export function deleteProduct(data) {
  return request({
    url: '/users/merchant/product/delete/',
    method: 'post',
    data
  })
}

export function toggleAvailable(data) {
  return request({
    url: '/users/merchant/product/toggle-available/',
    method: 'post',
    data
  })
}

export function getCategories() {
  return request({
    url: '/users/merchant/product/categories/',
    method: 'get'
  })
}

export function saveCategory(data) {
  return request({
    url: '/users/merchant/product/save-category/',
    method: 'post',
    data
  })
}

export function deleteCategory(data) {
  return request({
    url: '/users/merchant/product/delete-category/',
    method: 'post',
    data
  })
}
