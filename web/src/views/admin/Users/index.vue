<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Plus, Edit, Delete } from '@element-plus/icons-vue'
import StatusDot from '@/components/StatusDot.vue'
import * as userApi from '@/api/admin/user'
import Form from './components/Form.vue'

const loading = ref(false)
const queryParams = ref({
    pageNum: 1,
    pageSize: 10,
    nickname: '',
    phone: '',
    role: ''
})

const total = ref(0)
const tableData = ref([])
const formRef = ref(null)

onMounted(() => {
    loadList()
})

const loadList = async () => {
    loading.value = true
    try {
        const response = await userApi.getUserPage(queryParams.value)
        tableData.value = response.records || []
        total.value = response.total || 0
    } catch (error) {
        console.error('获取用户列表失败:', error)
    } finally {
        loading.value = false
    }
}

const handleSearch = () => {
    queryParams.value.pageNum = 1
    loadList()
}

const handleReset = () => {
    queryParams.value = {
        pageNum: 1,
        pageSize: 10,
        nickname: '',
        phone: '',
        role: ''
    }
    loadList()
}

// 打开对话框
const openForm = (row) => {
    formRef.value.open({ ...row })
}

// 删除用户
const handleDelete = (row) => {
    ElMessageBox.confirm(
        `确定要删除用户"${row.nickname}"吗？删除后将无法恢复。`,
        '删除确认',
        {
            confirmButtonText: '确定删除',
            cancelButtonText: '取消',
            type: 'warning',
            confirmButtonClass: 'el-button--danger'
        }
    ).then(async () => {
        await userApi.deleteUser(row)
        ElMessage.success('删除成功')
        loadList()
    })
}

// 批量删除
const handleBatchDelete = () => {
    const selectedRows = tableData.value.filter(row => row.selected)
    if (selectedRows.length === 0) {
        ElMessage.warning('请先选择要删除的用户')
        return
    }

    const names = selectedRows.map(row => row.nickname).join('、')
    ElMessageBox.confirm(
        `确定要删除选中的 ${selectedRows.length} 个用户吗？包括：${names}`,
        '批量删除确认',
        {
            confirmButtonText: '确定删除',
            cancelButtonText: '取消',
            type: 'warning',
            confirmButtonClass: 'el-button--danger'
        }
    ).then(async () => {
        try {
            const ids = selectedRows.map(row => row.id)
            await userApi.batchDeleteUsers(ids)
            ElMessage.success('批量删除成功')
            loadList()
        } catch (error) {
            console.error('批量删除失败:', error)
            ElMessage.error('批量删除失败')
        }
    })
}

const handleToggleStatus = (row) => {
    const actionText = row.is_active ? '禁用' : '启用'
    const type = row.is_active ? 'warning' : 'success'

    ElMessageBox.confirm(
        `确定要${actionText}用户"${row.nickname}"吗？`,
        '状态变更',
        { confirmButtonText: '确定', cancelButtonText: '取消', type }
    ).then(async () => {
        await userApi.toggleUserStatus({ id: row.id })
        row.is_active = !row.is_active
        ElMessage.success(`${actionText}成功`)
    })
}

// 表格选择
const handleSelectionChange = (selection) => {
    tableData.value.forEach(row => {
        row.selected = selection.includes(row)
    })
}

// 格式化角色显示
const getRoleText = (role) => {
    const roleMap = {
        'student': '学生',
        'rider': '骑手',
        'merchant': '商家',
        'admin': '管理员'
    }
    return roleMap[role] || role
}

</script>

<template>
    <div class="page-container">
        <div class="filter-card">
            <el-form :inline="true" :model="queryParams" class="form-inline">
                <el-form-item>
                    <el-input v-model="queryParams.nickname" placeholder="昵称" clearable @keyup.enter="handleSearch">
                        <template #prefix>
                            <el-icon>
                                <Search />
                            </el-icon>
                        </template>
                    </el-input>
                </el-form-item>

                <el-form-item>
                    <el-input v-model="queryParams.phone" placeholder="手机号" clearable @keyup.enter="handleSearch">
                        <template #prefix>
                            <el-icon>
                                <Search />
                            </el-icon>
                        </template>
                    </el-input>
                </el-form-item>

                <el-form-item>
                    <el-select v-model="queryParams.role" placeholder="角色" clearable>
                        <el-option label="学生" value="student" />
                        <el-option label="骑手" value="rider" />
                        <el-option label="商家" value="merchant" />
                        <el-option label="管理员" value="admin" />
                    </el-select>
                </el-form-item>

                <el-form-item>
                    <el-button type="primary" round plain @click="handleSearch">查询</el-button>
                    <el-button round @click="handleReset">重置</el-button>
                    <div class="divider"></div>
                    <el-button type="primary" round :icon="Plus" @click="openForm">新增用户</el-button>
                    <el-button type="danger" round plain :icon="Delete" @click="handleBatchDelete" :disabled="!tableData.some(r => r.selected)">批量删除</el-button>
                </el-form-item>
            </el-form>
        </div>

        <!-- 表格区域 -->
        <div class="table-card">
            <el-table :data="tableData" style="width: 100%" class="custom-table" max-height="calc(100vh - 280px)" v-loading="loading"
                @selection-change="handleSelectionChange"
                :header-cell-style="{ background: '#f8f9fb', color: '#606266', fontWeight: '600' }">
                <el-table-column type="selection" width="55" />

                <el-table-column label="用户信息" min-width="240">
                    <template #default="{ row }">
                        <div class="user-cell">
                            <el-avatar :size="40" :src="row.avatar" class="user-avatar">
                                {{ row.nickname?.charAt(0) || row.phone?.charAt(0) }}
                            </el-avatar>
                            <div class="user-info">
                                <div class="name-row">
                                    <span class="nickname">{{ row.nickname || '未设置' }}</span>
                                    <el-tag v-if="row.role === 'admin'" size="small" effect="dark" type="danger" round
                                        class="role-badge">管理员</el-tag>
                                </div>
                                <span class="username">{{ row.phone }} (ID: {{ row.id }})</span>
                            </div>
                        </div>
                    </template>
                </el-table-column>

                <el-table-column label="角色" width="100" align="center">
                    <template #default="{ row }">
                        <el-tag size="small" round>{{ getRoleText(row.role) }}</el-tag>
                    </template>
                </el-table-column>

                <el-table-column label="状态" width="100" align="center">
                    <template #default="{ row }">
                        <StatusDot :status="row.is_active ? 'active' : 'banned'" :dict="{
                            active: '启用',
                            banned: '禁用'
                        }" />
                    </template>
                </el-table-column>

                <el-table-column label="创建时间" width="160" align="center">
                    <template #default="{ row }">
                        {{ row.created_at ? new Date(row.created_at).toLocaleDateString() : '-' }}
                    </template>
                </el-table-column>

                <el-table-column label="操作" width="180" fixed="right" align="center">
                    <template #default="{ row }">
                        <div class="action-col">
                            <el-button link type="primary" :icon="Edit" @click="openForm(row)">编辑</el-button>
                            <el-button link type="danger" :icon="Delete" @click="handleDelete(row)">删除</el-button>
                            <el-button link :type="row.is_active ? 'warning' : 'success'"
                                @click="handleToggleStatus(row)">
                                {{ row.is_active ? '禁用' : '启用' }}
                            </el-button>
                        </div>
                    </template>
                </el-table-column>
            </el-table>

            <!-- 分页 -->
            <div class="pagination-bar">
                <el-pagination v-model:current-page="queryParams.pageNum" background layout="total, prev, pager, next"
                    :total="total" :page-size="queryParams.pageSize" @current-change="loadList" />
            </div>
        </div>

        <Form ref="formRef" @ok="loadList" />
    </div>
</template>

<style lang="scss" scoped>
.user-cell {
    display: flex;
    gap: 12px;
    align-items: center;

    .user-avatar {
        flex-shrink: 0;
        background: var(--vt-c-primary, #409eff);
        font-size: 16px;
        font-weight: 600;
        color: #fff;
    }

    .user-info {
        display: flex;
        flex-direction: column;

        .name-row {
            display: flex;
            align-items: center;
            gap: 6px;
            margin-bottom: 2px;

            .nickname {
                font-size: 14px;
                font-weight: 600;
                color: var(--vt-c-text-main, #303133);
            }

            .role-badge {
                height: 20px;
                line-height: 18px;
                padding: 0 6px;
                font-size: 11px;
                font-weight: 600;
                transform: scale(0.95);
                transform-origin: left center;
            }
        }

        .username {
            font-size: 12px;
            color: var(--vt-c-text-light, #909399);
        }
    }
}

// Contact Cell
.contact-cell {
    display: flex;
    flex-direction: column;
    gap: 2px;
    font-size: 13px;

    .row {
        display: flex;
        align-items: center;

        .label {
            color: var(--vt-c-text-light, #909399);
            width: 36px;
        }

        .val {
            font-family: Arial;
            color: var(--vt-c-text-sub, #606266);
            font-weight: 500;
        }
    }
}

// Role/Gender Cell
.role-gender-cell {
    display: flex;
    flex-direction: column;
    gap: 2px;
    font-size: 13px;

    .role-text {
        font-weight: 600;
        color: var(--vt-c-text-main, #303133);
    }

    .gender-text {
        color: var(--vt-c-text-light, #909399);
    }
}

// Actions
.action-col {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
}
</style>