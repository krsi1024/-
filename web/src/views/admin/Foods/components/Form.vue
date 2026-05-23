<template>
  <div>
    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑美食' : '新增美食'" width="700px"
      :close-on-click-modal="false" destroy-on-close top="5vh">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="90px" @submit.prevent="handleSubmit">
        <el-form-item label="名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入美食名称" />
        </el-form-item>
        <el-form-item label="分类" prop="category">
          <el-select v-model="form.category" placeholder="请选择分类" style="width:100%">
            <el-option v-for="c in categories" :key="c" :label="c" :value="c" />
          </el-select>
        </el-form-item>
        <el-form-item label="关联景点">
          <el-select v-model="form.spot_id" placeholder="请选择关联景点" clearable style="width:100%" filterable>
            <el-option v-for="s in allSpots" :key="s.id" :label="s.name" :value="s.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="价格区间">
          <el-input v-model="form.price_range" placeholder="如：30-80元/人" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="form.description" type="textarea" :rows="3" placeholder="请输入美食描述" />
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
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Plus, Delete } from '@element-plus/icons-vue'
import * as foodApi from '@/api/food'
import * as spotApi from '@/api/spot'
import AMapPicker from '@/components/AMapPicker.vue'

const emits = defineEmits(['ok'])
const dialogVisible = ref(false)
const loading = ref(false)
const form = ref({})
const formRef = ref(null)
const mapPos = ref({ lng: 122.1, lat: 30.0 })
const allSpots = ref([])

const categories = ['海鲜', '小吃', '特色餐厅', '甜品饮品', '夜市', '其他']

const rules = {
  name: [{ required: true, message: '请输入美食名称', trigger: 'blur' }],
  category: [{ required: true, message: '请选择分类', trigger: 'change' }],
}

onMounted(async () => {
  allSpots.value = await spotApi.getAllSpots()
})

const open = (row) => {
  form.value = {
    name: '',
    description: '',
    images: [],
    longitude: 122.1,
    latitude: 30.0,
    spot_id: null,
    category: '',
    price_range: '',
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
      await foodApi.updateFood(form.value.id, form.value)
    } else {
      await foodApi.createFood(form.value)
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
