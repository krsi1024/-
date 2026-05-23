<template>
  <div>
    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑景点' : '新增景点'" width="700px"
      :close-on-click-modal="false" destroy-on-close top="5vh">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px" @submit.prevent="handleSubmit">
        <el-form-item label="名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入景点名称" />
        </el-form-item>
        <el-form-item label="分类" prop="category">
          <el-select v-model="form.category" placeholder="请选择分类" style="width:100%">
            <el-option v-for="c in categories" :key="c" :label="c" :value="c" />
          </el-select>
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="form.description" type="textarea" :rows="3" placeholder="请输入景点描述" />
        </el-form-item>
        <el-form-item label="开放时间">
          <div style="display:flex;gap:12px;align-items:center;width:100%">
            <el-time-select v-model="form.opening_time" :max-time="form.closing_time" placeholder="开放时间" start="00:00" step="00:30" end="23:30" style="flex:1" />
            <span style="color:#94a3b8">至</span>
            <el-time-select v-model="form.closing_time" :min-time="form.opening_time" placeholder="关闭时间" start="00:00" step="00:30" end="23:30" style="flex:1" />
          </div>
        </el-form-item>
        <el-form-item label="人流量">
          <el-slider v-model="form.crowd_level" :min="1" :max="5" :step="1" show-stops :marks="{1:'稀少',2:'较少',3:'一般',4:'较多',5:'拥挤'}" style="width:80%;margin-left:8px" />
        </el-form-item>
        <el-form-item label="图片">
          <div class="image-list">
            <div v-for="(img, i) in form.images" :key="i" class="image-item">
              <el-image :src="img" fit="cover" style="width:80px;height:80px;border-radius:6px" />
              <el-button class="remove-btn" type="danger" circle size="small" :icon="Delete" @click="form.images.splice(i, 1)" />
            </div>
            <el-upload :show-file-list="false" :http-request="handleUpload" accept="image/*">
              <div class="upload-trigger">
                <el-icon :size="24"><Plus /></el-icon>
              </div>
            </el-upload>
          </div>
        </el-form-item>
        <el-form-item label="地图选点">
          <div style="width:100%;font-size:13px;color:#909399;margin-bottom:8px">
            经度: {{ form.longitude?.toFixed(6) }} / 纬度: {{ form.latitude?.toFixed(6) }}
            <span style="margin-left:8px">（点击地图或拖动标记选择位置）</span>
          </div>
          <AMapPicker :model-value="mapPos" @update:model-value="onMapChange" height="280px" />
        </el-form-item>
      </el-form>
      <template #footer>
        <div class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit" :loading="loading">
            {{ form.id ? '更新' : '保存' }}
          </el-button>
        </div>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import { Plus, Delete } from '@element-plus/icons-vue'
import * as spotApi from '@/api/spot'
import AMapPicker from '@/components/AMapPicker.vue'

const emits = defineEmits(['ok'])
const dialogVisible = ref(false)
const loading = ref(false)
const form = ref({})
const formRef = ref(null)
const mapPos = ref({ lng: 122.1, lat: 30.0 })

const categories = ['自然风光', '人文古迹', '海岛沙滩', '寺庙祈福', '渔港码头', '公园广场', '其他']

const rules = {
  name: [{ required: true, message: '请输入景点名称', trigger: 'blur' }],
  category: [{ required: true, message: '请选择分类', trigger: 'change' }],
}

const open = (row) => {
  form.value = {
    name: '',
    description: '',
    images: [],
    longitude: 122.1,
    latitude: 30.0,
    category: '',
    opening_time: '08:00',
    closing_time: '18:00',
    crowd_level: 3,
    ...row,
    images: row?.images ? [...row.images] : []
  }
  mapPos.value = { lng: form.value.longitude, lat: form.value.latitude }
  dialogVisible.value = true
}

function onMapChange(pos) {
  mapPos.value = pos
  form.value.longitude = pos.lng
  form.value.latitude = pos.lat
}

async function handleUpload(options) {
  try {
    const res = await spotApi.uploadImage(options.file)
    form.value.images.push(res.url)
  } catch (e) {
    ElMessage.error('上传失败')
  }
}

const handleSubmit = async () => {
  try {
    await formRef.value.validate()
    loading.value = true
    if (form.value.id) {
      await spotApi.updateSpot(form.value.id, form.value)
    } else {
      await spotApi.createSpot(form.value)
    }
    ElMessage.success(form.value.id ? '更新成功' : '创建成功')
    dialogVisible.value = false
    emits('ok')
  } finally {
    loading.value = false
  }
}

defineExpose({ open })
</script>

<style scoped>
.image-list { display: flex; gap: 12px; flex-wrap: wrap; }
.image-item { position: relative; }
.image-item .remove-btn { position: absolute; top: -8px; right: -8px; }
.upload-trigger {
  width: 80px; height: 80px; border: 2px dashed #dcdfe6; border-radius: 6px;
  display: flex; align-items: center; justify-content: center; cursor: pointer;
  transition: border-color 0.2s;
}
.upload-trigger:hover { border-color: var(--vt-c-primary); }
</style>
