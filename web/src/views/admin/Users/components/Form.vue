<template>
    <div>
        <el-dialog v-model="dialogVisible" :title="form.id ? '编辑用户' : '新增用户'" width="500px"
            :close-on-click-modal="false" destroy-on-close top="10vh">
            <el-form ref="formRef" :model="form" :rules="rules" label-width="80px" @submit.prevent="handleSubmit">
                <el-form-item label="手机号" prop="phone">
                    <el-input v-model="form.phone" placeholder="请输入手机号" maxlength="11" :disabled="!!form.id" />
                </el-form-item>

                <el-form-item label="昵称" prop="nickname">
                    <el-input v-model="form.nickname" placeholder="请输入昵称" maxlength="50" />
                </el-form-item>

                <el-form-item label="密码" prop="password" v-if="!form.id">
                    <el-input v-model="form.password" type="password" placeholder="请输入密码" maxlength="100" show-password />
                </el-form-item>

                <el-form-item label="角色" prop="role">
                    <el-select v-model="form.role" placeholder="请选择角色" style="width: 100%">
                        <el-option label="学生" value="student" />
                        <el-option label="骑手" value="rider" />
                        <el-option label="商家" value="merchant" />
                        <el-option label="管理员" value="admin" />
                    </el-select>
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
import * as userApi from '@/api/admin/user'

const emits = defineEmits(['ok'])
const dialogVisible = ref(false)
const loading = ref(false)
const form = ref({})
const formRef = ref(null)

const rules = {
    phone: [
        { required: true, message: '请输入手机号', trigger: 'blur' },
        { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号', trigger: 'blur' }
    ],
    nickname: [
        { max: 50, message: '昵称不超过50字符', trigger: 'blur' }
    ],
    password: [
        { required: true, message: '请输入密码', trigger: 'blur' },
        { min: 6, message: '密码至少6位', trigger: 'blur' }
    ],
    role: [
        { required: true, message: '请选择角色', trigger: 'change' }
    ],
}

const open = (row) => {
    form.value = {
        phone: '',
        nickname: '',
        password: '',
        role: 'student',
        ...row
    }
    dialogVisible.value = true
}

const handleSubmit = async () => {
    try {
        await formRef.value.validate()
        loading.value = true
        await userApi.saveOrUpdateUser(form.value)
        ElMessage.success(form.value.id ? '更新成功' : '创建成功')
        dialogVisible.value = false
        emits('ok')
    } finally {
        loading.value = false
    }
}

defineExpose({ open })
</script>
