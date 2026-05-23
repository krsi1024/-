import request from '@/utils/request'

export function saveOrUpdateUser(data) {
  return request({
    url: '/users/admin/user/save/',
    method: 'post',
    data
  })
}

export function deleteUser(data) {
  return request({
    url: '/users/admin/user/delete/',
    method: 'post',
    data
  })
}

export function batchDeleteUsers(ids) {
  return request({
    url: '/users/admin/user/del/batch/',
    method: 'post',
    data: ids
  })
}

export function getUserPage(params) {
  return request({
    url: '/users/admin/user/page/',
    method: 'get',
    params
  })
}

export function toggleUserStatus(data) {
  return request({
    url: '/users/admin/user/toggle-status/',
    method: 'post',
    data
  })
}
