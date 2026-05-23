import request from '@/utils/request'

export function recognizeImage(file) {
  const formData = new FormData()
  formData.append('file', file)
  return request({
    url: '/recognition',
    method: 'post',
    data: formData,
    headers: { 'Content-Type': 'multipart/form-data' },
    timeout: 60000
  })
}

export function getHistory() {
  return request({ url: '/recognition/history', method: 'get' })
}
