import request from '@/utils/request'

export function getChatRooms() {
  return request({ url: '/users/merchant/chat/rooms/', method: 'get' })
}

export function getChatMessages(room_id) {
  return request({ url: '/users/merchant/chat/messages/', method: 'get', params: { room_id } })
}

export function sendMessage(data) {
  return request({ url: '/users/merchant/chat/send/', method: 'post', data })
}
