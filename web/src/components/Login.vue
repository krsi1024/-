<template>
    <div>
        <el-dialog v-model="dialogVisible" width="776" :show-close="false">
            <div class="login">
                <div class="login-left">
                    <div>
                        <img src="../assets/logo.png" alt="">
                    </div>
                    <img src="../assets/images/login-bg.png" alt="">
                </div>
                <div class="login-right" v-if="type == 'login'">
                    <p>登录</p>
                    <el-form ref="formRef" :model="loginForm" :rules="loginRules">
                        <el-form-item prop="username">
                            <el-input v-model="loginForm.username" placeholder="请输入用户名或手机号"
                                :disabled="loading"></el-input>
                        </el-form-item>
                        <el-form-item prop="password">
                            <el-input v-model="loginForm.password" show-password placeholder="请输入密码" :disabled="loading"
                                @keyup.enter="loginFn"></el-input>
                        </el-form-item>
                        <el-form-item prop="captcha">
                            <div class="captcha-box">
                                <el-input v-model="loginForm.captcha" placeholder="请输入验证码" :disabled="loading"
                                    @keyup.enter="loginFn"></el-input>
                                <div class="captcha-img">
                                    <img :src="captchaImage" @click="getCaptcha"  alt="验证码"></img>
                                </div>
                            </div>
                        </el-form-item>
                        <div class="no-user">
                            <span>没有账号? </span>
                            <a @click="type = 'register'">马上注册</a>
                        </div>
                        <el-form-item style="margin-bottom: 5px;">
                            <el-button class="submit" type="primary" @click="loginFn" :loading="loading"
                                :disabled="loading">登录</el-button>
                        </el-form-item>
                    </el-form>
                </div>
                <div class="login-right register" v-if="type == 'register'">
                    <p>注册</p>
                    <el-form ref="registerFormRef" :model="registerForm" :rules="registerRules">
                        <el-form-item prop="username">
                            <el-input v-model="registerForm.username" placeholder="请输入用户名"
                                :disabled="loading"></el-input>
                        </el-form-item>
                        <el-form-item prop="nickname">
                            <el-input v-model="registerForm.nickname" placeholder="请输入昵称"
                                :disabled="loading"></el-input>
                        </el-form-item>
                        <el-form-item prop="phone">
                            <el-input v-model="registerForm.phone" placeholder="请输入手机号码" :disabled="loading"></el-input>
                        </el-form-item>
                        <el-form-item prop="password">
                            <el-input v-model="registerForm.password" show-password placeholder="请输入密码"
                                :disabled="loading"></el-input>
                        </el-form-item>
                        <el-form-item prop="confirmPassword">
                            <el-input v-model="registerForm.confirmPassword" show-password placeholder="请确认密码"
                                :disabled="loading" @keyup.enter="registerFn"></el-input>
                        </el-form-item>
                        <div class="no-user">
                            <span>已有账号? </span>
                            <a @click="type = 'login'">马上登录</a>
                        </div>
                        <el-form-item style="margin-bottom: 5px;">
                            <el-button class="submit" type="primary" @click="registerFn" :loading="loading"
                                :disabled="loading">注册</el-button>
                        </el-form-item>
                    </el-form>
                </div>
            </div>
        </el-dialog>
    </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage, ElLoading } from 'element-plus'
import { useUserStore } from '@/stores/modules/user'
import * as authApi from '@/api/auth'

const userStore = useUserStore()
const dialogVisible = ref(false)
const type = ref('login')
const formRef = ref(null)
const registerFormRef = ref(null)
const loading = ref(false)
const emits = defineEmits(['ok'])

// 登录表单
const loginForm = reactive({
    username: '',
    password: '',
    captcha: '',
    captchaKey: '',
    loginType: 'username'
})

const captchaImage = ref('')

// 注册表单
const registerForm = reactive({
    username: '',
    password: '',
    confirmPassword: '',
    phone: '',
    nickname: '',
    role: 'normal'  // 默认普通用户
})

// 登录表单验证规则
const loginRules = reactive({
    username: [
        { required: true, message: '请输入用户名或手机号', trigger: 'blur' }
    ],
    password: [
        { required: true, message: '请输入密码', trigger: 'blur' }
    ],
    captcha: [
        { required: true, message: '请输入验证码', trigger: 'blur' }
    ]
})

// 注册表单验证规则
const registerRules = reactive({
    username: [
        { required: true, message: '请输入用户名', trigger: 'blur' },
        { min: 3, max: 20, message: '用户名长度在3到20个字符', trigger: 'blur' }
    ],
    password: [
        { required: true, message: '请输入密码', trigger: 'blur' },
    ],
    confirmPassword: [
        { required: true, message: '请确认密码', trigger: 'blur' },
        {
            validator: (rule, value, callback) => {
                if (value !== registerForm.password) {
                    callback(new Error('两次输入密码不一致'))
                } else {
                    callback()
                }
            },
            trigger: 'blur'
        }
    ],
    phone: [
        { required: true, message: '请输入手机号', trigger: 'blur' },
        { pattern: /^[1][3,4,5,6,7,8,9][0-9]{9}$/, message: '请输入正确的手机号', trigger: 'blur' }
    ],
    nickname: [
        { required: true, message: '请输入昵称', trigger: 'blur' },
        { min: 2, max: 20, message: '昵称长度在2到20个字符', trigger: 'blur' }
    ]
})

const getCaptcha = async () => {
    try {
        const res = await authApi.getCaptcha()
        captchaImage.value = 'data:image/png;base64,' + res.image
        loginForm.captchaKey = res.key
    } catch (error) {
        console.error('获取验证码失败:', error)
    }
}

// 打开登录弹窗
const open = (typeVal = 'login') => {
    type.value = typeVal
    dialogVisible.value = true
    resetForms()
    if (typeVal === 'login') {
        getCaptcha()
    }
}

// 重置表单
const resetForms = () => {
    if (formRef.value) {
        formRef.value.resetFields()
    }
    if (registerFormRef.value) {
        registerFormRef.value.resetFields()
    }

    Object.keys(loginForm).forEach(key => {
        if (key !== 'captchaKey') {
            loginForm[key] = ''
        }
    })
    loginForm.loginType = 'username'

    Object.keys(registerForm).forEach(key => {
        if (key === 'role') {
            registerForm[key] = 'normal'
        } else {
            registerForm[key] = ''
        }
    })
}

// 登录函数
const loginFn = async () => {
    try {
        await formRef.value.validate()

        loading.value = true
        const loadingInstance = ElLoading.service({
            lock: true,
            text: '登录中...',
            background: 'rgba(0, 0, 0, 0.7)'
        })

        try {
            // 判断登录类型
            if (/^[1][3,4,5,6,7,8,9][0-9]{9}$/.test(loginForm.username)) {
                loginForm.loginType = 'phone'
            } else {
                loginForm.loginType = 'username'
            }
            const response = await authApi.login(loginForm)
            await userStore.login(response)
            dialogVisible.value = false
            emits('ok', response)
        } finally {
            loadingInstance.close()
            loading.value = false
        }
    } catch (error) {
        getCaptcha()
        console.log('表单验证失败:', error)
    }
}

// 注册函数
const registerFn = async () => {
    try {
        await registerFormRef.value.validate()

        loading.value = true
        const loadingInstance = ElLoading.service({
            lock: true,
            text: '注册中...',
            background: 'rgba(0, 0, 0, 0.7)'
        })

        try {
            await authApi.register(registerForm)
            ElMessage.success('注册成功，请登录')
            type.value = 'login'
            Object.keys(registerForm).forEach(key => {
                if (key === 'role') {
                    registerForm[key] = 'normal'
                } else {
                    registerForm[key] = ''
                }
            })

        } finally {
            loadingInstance.close()
            loading.value = false
        }

    } catch (error) {
        console.log('表单验证失败:', error)
    }
}
defineExpose({
    open
})
</script>

<style lang="scss" scoped>
.login {
    width: 776px;
    height: 492px;
    display: grid;
    grid-template-columns: 1fr 1fr;

    .login-left {
        display: flex;
        flex-direction: column;
        text-align: center;
        justify-content: center;
        padding: 0 30px;
        background: linear-gradient(180deg, #ffffff, #4cdb8a);

        >div {
            img {
                width: 80%;
                margin-top: 20px;
            }
        }

        img {
            width: 100%;
        }
    }

    .login-right {
        display: flex;
        padding: 20px 40px;
        justify-content: center;
        flex-direction: column;
        align-items: center;
        width: 100%;

        .code-img {
            width: 200px;
            height: 200px;

            img {
                width: 100%;
                height: 100%;
            }
        }

        .code-box {
            display: flex;
            align-items: center;
            background-color: #f4f4f4;
            border-radius: 50px;

            :deep(.el-input) {
                margin-left: 2px;

                .el-input__wrapper {
                    height: 42px;
                    box-shadow: none !important;
                }
            }

            box-sizing: border-box;
            transition: .2s all;
            box-shadow:inset 0 0 0 1px #e9e9e9;

            &:hover {
                box-shadow: inset 0 0 0 1px #bebebe;
            }

            &:focus-within {
                box-shadow: inset 0 0 0 1px #028f52;
            }

            .el-button {
                height: 45px;
                border-radius: 150px;
            }
        }

        >p {
            color: #3d3d3d;
            font-size: 28px;
            margin-bottom: 30px;
        }

        .no-user {
            font-size: 12px;

            >span {
                color: #636363;
            }

            >a {
                cursor: pointer;
                color: #028f52;

                &:hover {
                    text-decoration: underline;
                }
            }
        }

        .agreement {
            width: 100%;
            display: flex;
            font-size: 12px;
            text-align: left;

            p {
                color: var(--el-color-primary);

                a {
                    color: var(--el-color-primary);
                    transition: .4s all;

                    &:hover {
                        opacity: .6;
                    }
                }
            }
        }

        .other {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin-top: 20px;
            justify-content: center;
            font-size: #333333;
            font-size: 12px;

            img {
                width: 46px;
                height: 46px;
                margin-top: 12px;
                cursor: pointer;
                transition: .2s all;

                &:hover {
                    transform: scale(1.1);
                }
            }
        }

        .el-form {
            width: 100%;

            .captcha-box {
                display: flex;
                gap: 10px;
                align-items: center;

                :deep(.el-input) {
                    flex: 1;
                }

                .captcha-img {
                    width: 100px;
                    height: 44px;
                    padding: 4px 10px;
                    cursor: pointer;
                    img {
                        width: 100%;
                        height: 100%;
                    }
                }
            }

            .submit {
                width: 100%;
                margin-top: 10px;
                height: 42px;
                border-radius: 250px;
                box-shadow: 0px 4px 10px 0px rgba(2, 143, 73, 0.34);
            }
        }
    }

    .wx {
        .agreement {
            justify-content: center;
            margin-top: 20px;
        }
    }

    .reset-password {
        .el-form-item {
            margin-bottom: 10px;
        }

        >p {
            margin-bottom: 10px;
        }
    }
}

:deep(.el-dialog),
:deep(.el-dialog__header) {
    padding: 0;
    border-radius: 12px;
    overflow: hidden;
}

:deep(.el-input__wrapper) {
    --el-input-border-color: #e9e9e9;
    border-radius: 149px;
    background-color: #f4f4f4;
    height: 44px;
    padding: 0 20px;
}
</style>