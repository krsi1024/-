import { createRouter, createWebHistory } from "vue-router";
import AdminLayout from "../layouts/AdminLayout.vue";
import UserLayout from "../layouts/UserLayout.vue";
import { useUserStore } from "@/stores/modules/user";
import { ElMessage } from "element-plus";
import { recordVisit } from "@/api/visit";

const routes = [
  {
    path: "/login",
    name: "login",
    component: () => import("../views/login.vue"),
    meta: { requiresAuth: false },
  },
  {
    path: "/",
    redirect: "/user/home",
  },
  {
    path: "/admin",
    component: AdminLayout,
    redirect: "/admin/dashboard",
    meta: { requiresAuth: true, requiresRole: "admin" },
    children: [
      {
        path: "dashboard",
        name: "admin-dashboard",
        component: () => import("../views/admin/Dashboard.vue"),
      },
      {
        path: "spots",
        name: "admin-spots",
        component: () => import("../views/admin/Spots/index.vue"),
      },
      {
        path: "routes",
        name: "admin-routes",
        component: () => import("../views/admin/Routes/index.vue"),
      },
      {
        path: "foods",
        name: "admin-foods",
        component: () => import("../views/admin/Foods/index.vue"),
      },
    ],
  },
  {
    path: "/user",
    component: UserLayout,
    redirect: "/user/home",
    meta: { requiresAuth: false },
    children: [
      {
        path: "home",
        name: "user-home",
        component: () => import("../views/user/Home.vue"),
      },
      {
        path: "recognize",
        name: "user-recognize",
        component: () => import("../views/user/Recognize.vue"),
        meta: { requiresAuth: true },
      },
      {
        path: "routes",
        name: "user-routes",
        component: () => import("../views/user/Routes.vue"),
      },
      {
        path: "foods",
        name: "user-foods",
        component: () => import("../views/user/Foods.vue"),
      },
    ],
  },
];

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior() {
    return { top: 0 };
  },
});

router.beforeEach((to, from, next) => {
  const userStore = useUserStore();

  if (to.path === "/login") {
    if (userStore.isLogin) {
      const role = userStore.userInfo?.role;
      next(role === "admin" ? "/admin/dashboard" : "/user/home");
      return;
    }
    next();
    return;
  }

  const requiresAuth = to.matched.some((record) => record.meta.requiresAuth);
  const requiresRole = to.matched.find((record) => record.meta.requiresRole)?.meta.requiresRole;

  if (!requiresAuth) {
    next();
    return;
  }

  if (!userStore.isLogin) {
    ElMessage.warning("请先登录");
    next("/login");
    return;
  }

  if (requiresRole) {
    const userRole = userStore.userInfo?.role;
    if (userRole !== requiresRole && userRole !== "admin") {
      ElMessage.error("您没有权限访问该页面");
      next("/user/home");
      return;
    }
  }

  next();
});

router.afterEach((to) => {
  recordVisit(to.fullPath).catch(() => {});
});

export default router;
