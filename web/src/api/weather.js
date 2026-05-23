import request from '@/utils/request'

export function getWeatherTides() {
  return request({ url: '/weather', method: 'get' })
}
