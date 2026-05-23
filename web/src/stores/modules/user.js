import { ref, computed } from "vue";
import { defineStore } from "pinia";
import { ElMessage } from "element-plus";
import * as authApi from "@/api/auth";

const defaultAvatar = "";
import router from "@/router/index.js";

export const useUserStore = defineStore(
  "user",
  () => {
    const loginData = ref(null);
    const userInfo = ref(null);
    const token = ref(null);
    const isLogin = computed(() => !!token.value);

    const login = async (data) => {
      loginData.value = data;
      token.value = data.token;
      const u = data.user || data.userInfo;
      if (u) {
        userInfo.value = {
          id: u.id,
          phone: u.phone,
          nickname: u.nickname,
          avatarUrl: u.avatar || u.avatarUrl || defaultAvatar,
          role: u.role,
          is_active: u.is_active,
        };
      }
      ElMessage.success("登录成功");
      return { token: token.value, userInfo: userInfo.value };
    };

    const getInfo = async () => {
      return userInfo.value;
    };

    const logout = async () => {
      try {
        if (token.value) {
          await authApi.logout();
        }
      } finally {
        clearUserData();
        ElMessage.success("已退出登录");
        router.push("/login");
      }
    };

    const clearUserData = () => {
      loginData.value = null;
      userInfo.value = null;
      token.value = null;
    };

    const hasRole = (requiredRole) => {
      if (!userInfo.value || !userInfo.value.role) return false;
      return userInfo.value.role === requiredRole || userInfo.value.role === "admin";
    };

    const checkAuth = () => {
      return isLogin.value && !!userInfo.value;
    };

    const updateUserInfo = (newUserInfo) => {
      if (userInfo.value) {
        userInfo.value = { ...userInfo.value, ...newUserInfo };
      }
    };

    return {
      loginData, userInfo, token, isLogin,
      login, logout, getInfo, hasRole, checkAuth, updateUserInfo, clearUserData
    };
  },
  {
    persist: {
      key: "user-store",
      storage: localStorage,
      paths: ["token", "userInfo", "loginData"],
    },
  }
);
