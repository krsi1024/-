<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Plus, Edit, Delete, View } from '@element-plus/icons-vue'
import * as routeApi from '@/api/route'
import AMapRoute from '@/components/AMapRoute.vue'
import Form from './components/Form.vue'

const loading = ref(false)
const queryParams = ref({ pageNum: 1, pageSize: 10, keyword: '', route_type: '' })
const total = ref(0)
const tableData = ref([])
const formRef = ref(null)
const previewVisible = ref(false)
const previewRoute = ref(null)

const routeTypes = ['海岛亲子游', '祈福游', '海鲜美食游', '环岛骑行', '海岛探险', '摄影打卡', '休闲度假']

onMounted(() => { loadList() })

const loadList = async () => {
  loading.value = true
  try {
    const res = await routeApi.getRoutes({ keyword: queryParams.value.keyword, route_type: queryParams.value.route_type, page: queryParams.value.pageNum, page_size: queryParams.value.pageSize })
    tableData.value = res.items || []
    total.value = res.total || 0
  } finally {
    loading.value = false
  }
}

const handleSearch = () => { queryParams.value.pageNum = 1; loadList() }
const handleReset = () => { queryParams.value = { pageNum: 1, pageSize: 10, keyword: '', route_type: '' }; loadList() }
const openForm = (row) => { formRef.value.open(row ? { ...row } : undefined) }

const handleDelete = (row) => {
  ElMessageBox.confirm(
    `确定要删除路线"${row.name}"吗？删除后将无法恢复。`,
    '删除确认',
    { confirmButtonText: '确定删除', cancelButtonText: '取消', type: 'warning', confirmButtonClass: 'el-button--danger' }
  ).then(async () => {
    await routeApi.deleteRoute(row.id)
    ElMessage.success('删除成功')
    loadList()
  })
}

const openPreview = (row) => {
  previewRoute.value = row
  previewVisible.value = true
}

const handleSelectionChange = (selection) => {
  tableData.value.forEach(row => { row.selected = selection.includes(row) })
}

const handleBatchDelete = () => {
  const selected = tableData.value.filter(r => r.selected)
  if (!selected.length) return ElMessage.warning('请先选择要删除的路线')
  ElMessageBox.confirm(
    `确定要删除选中的 ${selected.length} 条路线吗？`,
    '批量删除确认',
    { confirmButtonText: '确定删除', cancelButtonText: '取消', type: 'warning', confirmButtonClass: 'el-button--danger' }
  ).then(async () => {
    for (const row of selected) { await routeApi.deleteRoute(row.id) }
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
          <el-input v-model="queryParams.keyword" placeholder="路线名称" clearable @keyup.enter="handleSearch">
            <template #prefix><el-icon><Search /></el-icon></template>
          </el-input>
        </el-form-item>
        <el-form-item>
          <el-select v-model="queryParams.route_type" placeholder="路线类型" clearable>
            <el-option v-for="t in routeTypes" :key="t" :label="t" :value="t" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" round plain @click="handleSearch">查询</el-button>
          <el-button round @click="handleReset">重置</el-button>
          <div class="divider"></div>
          <el-button type="primary" round :icon="Plus" @click="openForm()">新增路线</el-button>
          <el-button type="danger" round plain :icon="Delete" @click="handleBatchDelete" :disabled="!tableData.some(r => r.selected)">批量删除</el-button>
        </el-form-item>
      </el-form>
    </div>

    <div class="table-card">
      <el-table :data="tableData" style="width:100%" class="custom-table" max-height="calc(100vh - 280px)" v-loading="loading"
        @selection-change="handleSelectionChange"
        :header-cell-style="{ background: '#f8f9fb', color: '#606266', fontWeight: '600' }">
        <el-table-column type="selection" width="55" />

        <el-table-column label="路线名称" min-width="180">
          <template #default="{ row }">
            <span style="font-weight:600;color:var(--vt-c-text-main)">{{ row.name }}</span>
          </template>
        </el-table-column>

        <el-table-column label="类型" width="120" align="center">
          <template #default="{ row }">
            <el-tag size="small" round>{{ row.route_type }}</el-tag>
          </template>
        </el-table-column>

        <el-table-column label="途经景点" min-width="260">
          <template #default="{ row }">
            <div style="display:flex;flex-wrap:wrap;gap:4px">
              <el-tag v-for="(s, i) in (row.spots || [])" :key="i" size="small" type="info">
                {{ i + 1 }}. {{ s.name }}
              </el-tag>
            </div>
          </template>
        </el-table-column>

        <el-table-column label="创建时间" width="160" align="center">
          <template #default="{ row }">
            {{ row.created_at ? new Date(row.created_at).toLocaleDateString() : '-' }}
          </template>
        </el-table-column>

        <el-table-column label="操作" width="200" fixed="right" align="center">
          <template #default="{ row }">
            <div class="action-col">
              <el-button link type="success" :icon="View" @click="openPreview(row)">预览</el-button>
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

    <el-dialog v-model="previewVisible" title="路线预览" width="800px" destroy-on-close>
      <div v-if="previewRoute" style="margin-bottom:16px">
        <h3 style="margin:0 0 8px;font-size:18px">{{ previewRoute.name }}</h3>
        <el-tag>{{ previewRoute.route_type }}</el-tag>
        <p style="color:#909399;margin:8px 0;font-size:14px">{{ previewRoute.description }}</p>
      </div>
      <AMapRoute v-if="previewRoute" :spots="previewRoute.spots || []" height="420px" />
    </el-dialog>
  </div>
</template>
