import './assets/main.css'

import { createApp } from 'vue'
import pinia from '@/stores/index'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import './styles/element/index.scss'
import App from './App.vue'
import router from './router'
import zhCn from 'element-plus/es/locale/lang/zh-cn'
import PushableButton from '@/components/PushableButton.vue'
const app = createApp(App)

app.component('PushableButton', PushableButton)
app.use(pinia)
app.use(router)
app.use(ElementPlus,{
  locale: zhCn
})
app.mount('#app')
