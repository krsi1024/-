<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Plus, Edit, Delete } from '@element-plus/icons-vue'
import * as foodApi from '@/api/food'
import Form from './components/Form.vue'

const loading = ref(false)
const queryParams = ref({ pageNum: 1, pageSize: 10, keyword: '', category: '' })
const total = ref(0)
const tableData = ref([])
const formRef = ref(null)

const categories = ['海鲜', '小吃', '特色餐厅', '甜品饮品', '夜市', '其他']

onMounted(() => { loadList() })

const loadList = async () => {
  loading.value = true
  try {
    const res = await foodApi.getFoods({ keyword: queryParams.value.keyword, category: queryParams.value.category, page: queryParams.value.pageNum, page_size: queryParams.value.pageSize })
    tableData.value = res.items || []
    total.value = res.total || 0
  } finally {
    loading.value = false
  }
}

const handleSearch = () => { queryParams.value.pageNum = 1; loadList() }
const handleReset = () => { queryParams.value = { pageNum: 1, pageSize: 10, keyword: '', category: '' }; loadList() }
const openForm = (row) => { formRef.value.open(row ? { ...row } : undefined) }

const handleDelete = (row) => {
  ElMessageBox.confirm(
    `确定要删除"${row.name}"吗？删除后将无法恢复。`,
    '删除确认',
    { confirmButtonText: '确定删除', cancelButtonText: '取消', type: 'warning', confirmButtonClass: 'el-button--danger' }
  ).then(async () => {
    await foodApi.deleteFood(row.id)
    ElMessage.success('删除成功')
    loadList()
  })
}

const handleSelectionChange = (selection) => {
  tableData.value.forEach(row => { row.selected = selection.includes(row) })
}

const handleBatchDelete = () => {
  const selected = tableData.value.filter(r => r.selected)
  if (!selected.length) return ElMessage.warning('请先选择要删除的美食')
  ElMessageBox.confirm(
    `确定要删除选中的 ${selected.length} 个美食吗？`,
    '批量删除确认',
    { confirmButtonText: '确定删除', cancelButtonText: '取消', type: 'warning', confirmButtonClass: 'el-button--danger' }
  ).then(async () => {
    for (const row of selected) { await foodApi.deleteFood(row.id) }
    ElMessage.success('批量删除成功')
    loadList()
  })
}
</script>

<template>
  <div class="page-container">
    <div class="filter-card">
      <el-form :inline="true" :model="queryParams" class="form-inline">
        <el-form-item>
          <el-input v-model="queryParams.keyword" placeholder="美食名称" clearable @keyup.enter="handleSearch">
            <template #prefix><el-icon><Search /></el-icon></template>
          </el-input>
        </el-form-item>
        <el-form-item>
          <el-select v-model="queryParams.category" placeholder="分类" clearable>
            <el-option v-for="c in categories" :key="c" :label="c" :value="c" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" round plain @click="handleSearch">查询</el-button>
          <el-button round @click="handleReset">重置</el-button>
          <div class="divider"></div>
          <el-button type="primary" round :icon="Plus" @click="openForm()">新增美食</el-button>
          <el-button type="danger" round plain :icon="Delete" @click="handleBatchDelete" :disabled="!tableData.some(r => r.selected)">批量删除</el-button>
        </el-form-item>
      </el-form>
    </div>

    <div class="table-card">
      <el-table :data="tableData" style="width:100%" class="custom-table" max-height="calc(100vh - 280px)" v-loading="loading"
        @selection-change="handleSelectionChange"
        :header-cell-style="{ background: '#f8f9fb', color: '#606266', fontWeight: '600' }">
        <el-table-column type="selection" width="55" />

        <el-table-column label="美食信息" min-width="240">
          <template #default="{ row }">
            <div class="food-cell">
              <el-image v-if="row.images?.length" :src="row.images[0]" fit="cover" class="food-thumb" :preview-src-list="row.images" />
              <div v-else class="food-thumb food-thumb-empty">🍜</div>
              <div class="food-info">
                <div class="name-row">
                  <span class="food-name">{{ row.name }}</span>
                </div>
                <span class="food-desc">{{ row.description || '暂无描述' }}</span>
              </div>
            </div>
          </template>
        </el-table-column>

        <el-table-column label="分类" width="100" align="center">
          <template #default="{ row }">
            <el-tag size="small" round>{{ row.category || '-' }}</el-tag>
          </template>
        </el-table-column>

        <el-table-column label="关联景点" width="120" align="center">
          <template #default="{ row }">
            <el-tag v-if="row.spot_name" size="small" type="info">{{ row.spot_name }}</el-tag>
            <span v-else style="color:#c0c4cc">-</span>
          </template>
        </el-table-column>

        <el-table-column label="价格" width="110" align="center">
          <template #default="{ row }">
            <span style="color:#f97316;font-weight:500;font-size:13px">{{ row.price_range || '-' }}</span>
          </template>
        </el-table-column>

        <el-table-column label="创建时间" width="160" align="center">
          <template #default="{ row }">
            {{ row.created_at ? new Date(row.created_at).toLocaleDateString() : '-' }}
          </template>
        </el-table-column>

        <el-table-column label="操作" width="150" fixed="right" align="center">
          <template #default="{ row }">
            <div class="action-col">
              <el-button link type="primary" :icon="Edit" @click="openForm(row)">编辑</el-button>
              <el-button link type="danger" :icon="Delete" @click="handleDelete(row)">删除</el-button>
            </div>
          </template>
        </el-table-column>
      </el-table>

      <div class="pagination-bar">
        <el-pagination v-model:current-page="queryParams.pageNum" background layout="total, prev, pager, next"
          :total="total" :page-size="queryParams.pageSize" @current-change="loadList" />
      </div>
    </div>

    <Form ref="formRef" @ok="loadList" />
  </div>
</template>

<style lang="scss" scoped>
.food-cell {
  display: flex;
  gap: 12px;
  align-items: center;

  .food-thumb {
    width: 56px;
    height: 56px;
    border-radius: 8px;
    flex-shrink: 0;
    object-fit: cover;
  }
  .food-thumb-empty {
    background: #fef3c7;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
  }

  .food-info {
    display: flex;
    flex-direction: column;
    overflow: hidden;

    .name-row {
      display: flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 2px;
    }
    .food-name {
      font-size: 14px;
      font-weight: 600;
      color: var(--vt-c-text-main, #303133);
    }
    .food-desc {
      font-size: 12px;
      color: var(--vt-c-text-light, #909399);
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      max-width: 200px;
    }
  }
}
</style>
