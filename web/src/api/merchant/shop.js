import request from '@/utils/request'

export function getShopInfo() {
  return request({
    url: '/users/merchant/shop/info/',
    method: 'get'
  })
}

export function updateShopInfo(data) {
  const formData = new FormData()
  Object.keys(data).forEach(key => {
    if (key === 'logoFile') {
      if (data.logoFile) formData.append('shop_logo', data.logoFile)
    } else if (key !== 'logoPreview' && data[key] !== null && data[key] !== undefined) {
      formData.append(key, data[key])
    }
  })
  return request({
    url: '/users/merchant/shop/update_info/',
    method: 'put',
    data: formData,
    headers: { 'Content-Type': 'multipart/form-data' }
  })
}

export function toggleOpen() {
  return request({
    url: '/users/merchant/shop/toggle-open/',
    method: 'post'
  })
}

export function toggleAutoAccept() {
  return request({
    url: '/users/merchant/shop/toggle-auto-accept/',
    method: 'post'
  })
}
