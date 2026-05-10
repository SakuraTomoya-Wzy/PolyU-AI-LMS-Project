import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const routes = [
  {
    path: '/',
    redirect: '/login'
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue')
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/Register.vue')
  },

  // Student Dashboard Routes
  {
    path: '/student',
    component: () => import('../views/StudentDashboard.vue'),
    meta: { requiresAuth: true, requiresRole: 'student' },
    children: [
      {
        path: '',
        name: 'StudentHome',
        component: () => import('../views/student/Home.vue')
      },
      {
        path: 'courses',
        name: 'StudentCourses',
        component: () => import('../views/student/Courses.vue')
      },
    ]
  },

  // Teacher Dashboard Routes
  {
    path: '/teacher',
    component: () => import('../views/TeacherDashboard.vue'),
    meta: { requiresAuth: true, requiresRole: 'teacher' },
    children: [
      {
        path: '',
        name: 'TeacherHome',
        component: () => import('../views/teacher/Home.vue')
      },
      {
        path: 'courses',
        name: 'TeacherCourses',
        component: () => import('../views/teacher/Courses.vue')
      },
      {
        path: 'courseList',
        name: 'TeacherCourseList',
        component: () => import('../views/components/CourseList.vue')
      },
      {
        path: 'course/new',
        name: 'TeacherCourseNew',
        component: () => import('../views/components/courseForm.vue')
      },
      {
        path: 'course/:id/edit',
        name: 'TeacherCourseEdit',
        component: () => import('../views/components/courseForm.vue')
      }
    ]
  },

  // Admin Dashboard Routes
  {
    path: '/admin',
    component: () => import('../views/AdminDashboard.vue'),
    meta: { requiresAuth: true, requiresRole: 'admin' },
    children: [
      {
        path: '',
        name: 'AdminHome',
        component: () => import('../views/admin/Home.vue')
      },
      {
        path: 'users',
        name: 'AdminUsers',
        component: () => import('../views/admin/Users.vue')
      },
      {
        path: 'courses',
        name: 'AdminCourses',
        component: () => import('../views/admin/Courses.vue')
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫 - 检查认证和权限
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()

  // 检查是否需要认证
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login')
    return
  }

  // 检查是否已认证但访问登录/注册页
  if ((to.path === '/login' || to.path === '/register') && authStore.isAuthenticated) {
    // 根据角色重定向到对应首页
    switch (authStore.user?.role) {
      case 'admin':
        next('/admin')
        break
      case 'teacher':
        next('/teacher')
        break
      case 'student':
        next('/student')
        break
      default:
        next('/login')
    }
    return
  }

  // 检查角色权限
  if (to.meta.requiresRole && authStore.user?.role !== to.meta.requiresRole) {
    // 没有权限，重定向到对应角色的首页
    switch (authStore.user?.role) {
      case 'admin':
        next('/admin')
        break
      case 'teacher':
        next('/teacher')
        break
      case 'student':
        next('/student')
        break
      default:
        next('/login')
    }
    return
  }

  next()
})

export default router