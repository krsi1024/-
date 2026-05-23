import axios from "axios";
import { ElMessage } from "element-plus";
import { useUserStore } from "@/stores/modules/user";
import router from "@/router/index.js";

const service = axios.create({
  baseURL: import.meta.env.VITE_APP_BASE_API || "/",
  timeout: 15000,
});

service.interceptors.request.use(
  (config) => {
    const userStore = useUserStore();
    const token = userStore.token;
    if (token) config.headers["Authorization"] = `Bearer ${token}`;
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

service.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    let message = "请求失败";
    if (error.response) {
      const data = error.response.data;
      switch (error.response.status) {
        case 400:
          message = data?.detail || data?.phone?.[0] || data?.password?.[0] || "请求参数错误";
          break;
        case 401:
          message = data?.detail || "登录已过期";
          const userStore = useUserStore();
          userStore.clearUserData();
          router.push("/login");
          break;
        case 403:
          message = data?.detail || "拒绝访问";
          break;
        case 404:
          message = "请求地址不存在";
          break;
        case 500:
          message = "服务器内部错误";
          break;
        default:
          message = data?.detail || "请求失败";
      }
    } else if (error.request) {
      message = "网络连接失败，请检查网络";
    } else {
      message = error.message || "请求失败";
    }
    ElMessage.error(message);
    return Promise.reject(error);
  }
);

export default service;
