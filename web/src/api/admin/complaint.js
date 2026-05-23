import request from '@/utils/request'

export function getComplaintPage(params) {
  return request({
    url: '/users/admin/complaint/page/',
    method: 'get',
    params
  })
}

export function processComplaint(data) {
  return request({
    url: '/users/admin/complaint/process/',
    method: 'post',
    data
  })
}

export function closeComplaint(data) {
  return request({
    url: '/users/admin/complaint/close/',
    method: 'post',
    data
  })
}
