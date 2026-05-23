<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Plus, Edit, Delete } from '@element-plus/icons-vue'
import * as spotApi from '@/api/spot'
import Form from './components/Form.vue'

const loading = ref(false)
const queryParams = ref({ pageNum: 1, pageSize: 10, keyword: '', category: '' })
const total = ref(0)
const tableData = ref([])
const formRef = ref(null)

const categories = ['自然风光', '人文古迹', '海岛沙滩', '寺庙祈福', '渔港码头', '公园广场', '其他']

onMounted(() => { loadList() })

const loadList = async () => {
  loading.value = true
  try {
    const res = await spotApi.getSpots({ keyword: queryParams.value.keyword, category: queryParams.value.category, page: queryParams.value.pageNum, page_size: queryParams.value.pageSize })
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
    `确定要删除景点"${row.name}"吗？删除后将无法恢复。`,
    '删除确认',
    { confirmButtonText: '确定删除', cancelButtonText: '取消', type: 'warning', confirmButtonClass: 'el-button--danger' }
  ).then(async () => {
    await spotApi.deleteSpot(row.id)
    ElMessage.success('删除成功')
    loadList()
  })
}

const handleSelectionChange = (selection) => {
  tableData.value.forEach(row => { row.selected = selection.includes(row) })
}

const handleBatchDelete = () => {
  const selected = tableData.value.filter(r => r.selected)
  if (!selected.length) return ElMessage.warning('请先选择要删除的景点')
  ElMessageBox.confirm(
    `确定要删除选中的 ${selected.length} 个景点吗？`,
    '批量删除确认',
    { confirmButtonText: '确定删除', cancelButtonText: '取消', type: 'warning', confirmButtonClass: 'el-button--danger' }
  ).then(async () => {
    for (const row of selected) { await spotApi.deleteSpot(row.id) }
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
          <el-input v-model="queryParams.keyword" placeholder="景点名称" clearable @keyup.enter="handleSearch">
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
          <el-button type="primary" round :icon="Plus" @click="openForm()">新增景点</el-button>
          <el-button type="danger" round plain :icon="Delete" @click="handleBatchDelete" :disabled="!tableData.some(r => r.selected)">批量删除</el-button>
        </el-form-item>
      </el-form>
    </div>

    <div class="table-card">
      <el-table :data="tableData" style="width:100%" class="custom-table" max-height="calc(100vh - 280px)" v-loading="loading"
        @selection-change="handleSelectionChange"
        :header-cell-style="{ background: '#f8f9fb', color: '#606266', fontWeight: '600' }">
        <el-table-column type="selection" width="55" />

        <el-table-column label="景点信息" min-width="260">
          <template #default="{ row }">
            <div class="spot-cell">
              <el-image v-if="row.images?.length" :src="row.images[0]" fit="cover" class="spot-thumb" :preview-src-list="row.images" />
              <div v-else class="spot-thumb spot-thumb-empty">📍</div>
              <div class="spot-info">
                <div class="name-row">
                  <span class="spot-name">{{ row.name }}</span>
                </div>
                <span class="spot-desc">{{ row.description || '暂无描述' }}</span>
              </div>
            </div>
          </template>
        </el-table-column>

        <el-table-column label="分类" width="110" align="center">
          <template #default="{ row }">
            <el-tag size="small" round>{{ row.category || '-' }}</el-tag>
          </template>
        </el-table-column>

        <el-table-column label="开放时间" width="140" align="center">
          <template #default="{ row }">
            <span style="font-size:13px;color:#606266">{{ row.opening_time || '-' }} ~ {{ row.closing_time || '-' }}</span>
          </template>
        </el-table-column>

        <el-table-column label="状态" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="row.is_open ? 'success' : 'info'" size="small" round>{{ row.is_open ? '开放中' : '已关闭' }}</el-tag>
          </template>
        </el-table-column>

        <el-table-column label="人流量" width="90" align="center">
          <template #default="{ row }">
            <el-rate :model-value="row.crowd_level || 3" disabled size="small" />
          </template>
        </el-table-column>

        <el-table-column label="经纬度" width="200" align="center">
          <template #default="{ row }">
            <span style="font-size:13px;color:#909399;font-family:Arial">
              {{ row.longitude?.toFixed(4) }}, {{ row.latitude?.toFixed(4) }}
            </span>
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
.spot-cell {
  display: flex;
  gap: 12px;
  align-items: center;

  .spot-thumb {
    width: 56px;
    height: 56px;
    border-radius: 8px;
    flex-shrink: 0;
    object-fit: cover;
  }
  .spot-thumb-empty {
    background: #f0f5ff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
  }

  .spot-info {
    display: flex;
    flex-direction: column;
    overflow: hidden;

    .name-row {
      display: flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 2px;
    }
    .spot-name {
      font-size: 14px;
      font-weight: 600;
      color: var(--vt-c-text-main, #303133);
    }
    .spot-desc {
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
