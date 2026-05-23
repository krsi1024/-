<template>
  <div>
    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑路线' : '新增路线'" width="800px"
      :close-on-click-modal="false" destroy-on-close top="3vh">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="90px" @submit.prevent="handleSubmit">
        <el-form-item label="路线名称" prop="name">
          <el-input v-model="form.name" placeholder="如：普陀山祈福一日游" />
        </el-form-item>
        <el-form-item label="路线类型" prop="route_type">
          <el-select v-model="form.route_type" placeholder="请选择类型" style="width:100%">
            <el-option v-for="t in routeTypes" :key="t" :label="t" :value="t" />
          </el-select>
        </el-form-item>
        <el-form-item label="路线描述">
          <el-input v-model="form.description" type="textarea" :rows="3" placeholder="请输入路线描述" />
        </el-form-item>
        <el-form-item label="选择景点">
          <el-select placeholder="点击添加景点到路线" style="width:100%" @change="addSpot" :model-value="null" filterable>
            <el-option v-for="s in allSpots" :key="s.id" :label="s.name" :value="s.id">
              <span>{{ s.name }}</span>
              <span style="color:#999;font-size:12px;margin-left:8px">{{ s.category }}</span>
            </el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="路线顺序">
          <div v-if="!form.spots.length" style="color:#909399;font-size:13px">请从上方选择景点添加到路线</div>
          <div class="spot-order-list">
            <div v-for="(s, i) in form.spots" :key="i" class="spot-order-item">
              <span class="spot-index">{{ i + 1 }}</span>
              <span class="spot-name">{{ s.name }}</span>
              <div class="spot-actions">
                <el-button link size="small" :disabled="i === 0" @click="moveSpot(i, -1)">上移</el-button>
                <el-button link size="small" :disabled="i === form.spots.length - 1" @click="moveSpot(i, 1)">下移</el-button>
                <el-button link type="danger" size="small" @click="form.spots.splice(i, 1)">移除</el-button>
              </div>
            </div>
          </div>
        </el-form-item>
        <el-form-item label="路线预览" v-if="form.spots.length >= 2">
          <AMapRoute :spots="form.spots" height="300px" />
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
import * as routeApi from '@/api/route'
import * as spotApi from '@/api/spot'
import AMapRoute from '@/components/AMapRoute.vue'

const emits = defineEmits(['ok'])
const dialogVisible = ref(false)
const loading = ref(false)
const form = ref({ spots: [] })
const formRef = ref(null)
const allSpots = ref([])

const routeTypes = ['海岛亲子游', '祈福游', '海鲜美食游', '环岛骑行', '海岛探险', '摄影打卡', '休闲度假']

const rules = {
  name: [{ required: true, message: '请输入路线名称', trigger: 'blur' }],
  route_type: [{ required: true, message: '请选择路线类型', trigger: 'change' }],
}

onMounted(async () => {
  allSpots.value = await spotApi.getAllSpots()
})

const open = (row) => {
  form.value = {
    name: '',
    description: '',
    route_type: '',
    spots: [],
    cover_image: '',
    ...row,
    spots: row?.spots ? [...row.spots] : []
  }
  dialogVisible.value = true
}

function addSpot(spotId) {
  const spot = allSpots.value.find(s => s.id === spotId)
  if (!spot) return
  if (form.value.spots.find(s => s.spot_id === spotId)) return ElMessage.warning('该景点已在路线中')
  form.value.spots.push({ spot_id: spot.id, name: spot.name, longitude: spot.longitude, latitude: spot.latitude })
}

function moveSpot(index, dir) {
  const ni = index + dir
  if (ni < 0 || ni >= form.value.spots.length) return
  const temp = form.value.spots[index]
  form.value.spots[index] = form.value.spots[ni]
  form.value.spots[ni] = temp
  form.value.spots = [...form.value.spots]
}

const handleSubmit = async () => {
  try {
    await formRef.value.validate()
    if (form.value.spots.length < 2) return ElMessage.warning('至少选择2个景点')
    loading.value = true
    if (form.value.id) {
      await routeApi.updateRoute(form.value.id, form.value)
    } else {
      await routeApi.createRoute(form.value)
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
.spot-order-list { width: 100%; }
.spot-order-item {
  display: flex; align-items: center; gap: 12px; padding: 8px 12px;
  background: #f8f9fb; border-radius: 8px; margin-bottom: 6px;
}
.spot-index {
  width: 24px; height: 24px; background: var(--vt-c-primary, #409eff); color: #fff; border-radius: 50%;
  display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 600; flex-shrink: 0;
}
.spot-name { flex: 1; font-weight: 500; font-size: 14px; }
.spot-actions { display: flex; gap: 4px; }
</style>
