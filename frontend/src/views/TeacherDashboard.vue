<template>
  <div class="dashboard-container">
    <!-- Sidebar -->
    <aside class="sidebar" :class="{ collapsed: sidebarCollapsed }">
      <div class="sidebar-header">
        <div class="logo">
          <svg width="40" height="40" viewBox="0 0 50 50" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect width="50" height="50" rx="10" fill="url(#gradient)"/>
            <path d="M15 20H35M15 25H35M15 30H28" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
            <defs>
              <linearGradient id="gradient" x1="0" y1="0" x2="50" y2="50" gradientUnits="userSpaceOnUse">
                <stop stop-color="#4A90E2"/>
                <stop offset="1" stop-color="#5BA8E8"/>
              </linearGradient>
            </defs>
          </svg>
          <span v-show="!sidebarCollapsed" class="logo-text">LMS</span>
        </div>
        <button @click="toggleSidebar" class="toggle-btn">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M15 5L5 15M5 5L15 15" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
          </svg>
        </button>
      </div>

      <nav class="sidebar-nav">
        <router-link to="/teacher" class="nav-item" exact-active-class="active">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M3 10L10 3L17 10M5 8V16C5 16.5523 5.44772 17 6 17H8M12 17H14C14.5523 17 15 16.5523 15 16V8" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <span v-show="!sidebarCollapsed">Home</span>
        </router-link>

        <router-link to="/teacher/courses" class="nav-item">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M2 3H18C19.1046 3 20 3.89543 20 5V15C20 16.1046 19.1046 17 18 17H2C0.89543 17 0 16.1046 0 15V5C0 3.89543 0.89543 3 2 3Z" stroke="currentColor" stroke-width="2"/>
            <path d="M0 7H20M7 3V7M13 3V7" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
          </svg>
          <span v-show="!sidebarCollapsed">My Courses</span>
        </router-link>

        
      </nav>
    </aside>

    <!-- Main Content -->
    <div class="main-content">
      <!-- Top Bar -->
      <header class="topbar">
        <div class="topbar-left">
          <button @click="toggleSidebar" class="menu-btn">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M4 6H20M4 12H20M4 18H20" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </button>
          <h2 class="page-title">{{ pageTitle }}</h2>
        </div>

        <div class="topbar-right">


          <div class="user-menu">
            <div class="user-avatar">
              {{ userInitials }}
            </div>
            <div class="user-info">
              <div class="user-name">{{ authStore.user?.name }}</div>
              <div class="user-role">{{ authStore.user?.role }}</div>
            </div>
            <button @click="handleLogout" class="logout-btn">
              <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M7 13L3 9M3 9L7 5M3 9H11M11 3H13C14.1046 3 15 3.89543 15 5V13C15 14.1046 14.1046 15 13 15H11" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </button>
          </div>
        </div>
      </header>

      <!-- Page Content -->
      <main class="page-content">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

const sidebarCollapsed = ref(false)

const toggleSidebar = () => {
  sidebarCollapsed.value = !sidebarCollapsed.value
}

const userInitials = computed(() => {
  const name = authStore.user?.name || 'User'
  return name.split(' ').map(n => n[0]).join('').toUpperCase().slice(0, 2)
})

const pageTitle = computed(() => {
  const routeName = route.name
  const titles = {
    'Home': 'Dashboard',
    'TeacherCourses': 'My Courses',
    'Activities': 'Learning Activities',
    'Polls': 'Polls',
    'Quizzes': 'Quizzes',
    'WordClouds': 'Word Clouds',
    'ShortAnswer': 'Short Answer',
    'Leaderboard': 'Leaderboard',
    'Reports': 'Reports',
    'Admin': 'Admin Panel'
  }
  return titles[routeName] || 'Dashboard'
})

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.dashboard-container {
  display: flex;
  min-height: 100vh;
  background: var(--lighter-blue);
}

/* Sidebar */
.sidebar {
  width: 260px;
  background: white;
  box-shadow: 2px 0 10px var(--shadow);
  transition: width 0.3s ease;
  display: flex;
  flex-direction: column;
  position: fixed;
  height: 100vh;
  z-index: 100;
}

.sidebar.collapsed {
  width: 80px;
}

.sidebar-header {
  padding: 24px;
  border-bottom: 1px solid var(--gray);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.logo {
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo-text {
  font-size: 20px;
  font-weight: 700;
  background: linear-gradient(135deg, var(--primary-blue), var(--accent-blue));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.toggle-btn {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-light);
  padding: 4px;
  display: none;
}

.sidebar-nav {
  flex: 1;
  overflow-y: auto;
  padding: 20px 0;
}

.nav-section {
  margin-bottom: 24px;
}

.nav-section-title {
  padding: 8px 24px;
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  color: var(--text-light);
  letter-spacing: 0.5px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 24px;
  color: var(--text-dark);
  text-decoration: none;
  transition: all 0.3s ease;
  font-size: 14px;
  font-weight: 500;
  border-left: 3px solid transparent;
}

.nav-item:hover {
  background: var(--light-blue);
  color: var(--primary-blue);
}

.nav-item.active {
  background: var(--light-blue);
  color: var(--primary-blue);
  border-left-color: var(--primary-blue);
}

.collapsed .nav-item {
  justify-content: center;
  padding: 12px;
}

/* Main Content */
.main-content {
  flex: 1;
  margin-left: 260px;
  transition: margin-left 0.3s ease;
  display: flex;
  flex-direction: column;
}

.sidebar.collapsed ~ .main-content {
  margin-left: 80px;
}

/* Topbar */
.topbar {
  background: white;
  padding: 20px 32px;
  box-shadow: 0 2px 8px var(--shadow);
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: sticky;
  top: 0;
  z-index: 50;
}

.topbar-left {
  display: flex;
  align-items: center;
  gap: 16px;
}

.menu-btn {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-dark);
  padding: 8px;
  display: none;
}

.page-title {
  font-size: 24px;
  font-weight: 600;
  color: var(--text-dark);
}

.topbar-right {
  display: flex;
  align-items: center;
  gap: 20px;
}

.icon-btn {
  position: relative;
  background: var(--light-blue);
  border: none;
  border-radius: 10px;
  padding: 10px;
  cursor: pointer;
  color: var(--primary-blue);
  transition: all 0.3s ease;
}

.icon-btn:hover {
  background: var(--primary-blue);
  color: white;
}

.notification-badge {
  position: absolute;
  top: -4px;
  right: -4px;
  background: var(--danger);
  color: white;
  border-radius: 10px;
  padding: 2px 6px;
  font-size: 10px;
  font-weight: 600;
}

.user-menu {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--primary-blue), var(--accent-blue));
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 600;
  font-size: 14px;
}

.user-info {
  display: flex;
  flex-direction: column;
}

.user-name {
  font-size: 14px;
  font-weight: 600;
  color: var(--text-dark);
}

.user-role {
  font-size: 12px;
  color: var(--text-light);
  text-transform: capitalize;
}

.logout-btn {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-light);
  padding: 8px;
  transition: color 0.3s ease;
}

.logout-btn:hover {
  color: var(--danger);
}

/* Page Content */
.page-content {
  flex: 1;
  padding: 32px;
  animation: fadeIn 0.3s ease;
}

/* Responsive */
@media (max-width: 768px) {
  .sidebar {
    transform: translateX(-100%);
  }

  .sidebar.collapsed {
    transform: translateX(0);
  }

  .main-content {
    margin-left: 0;
  }

  .menu-btn,
  .toggle-btn {
    display: block;
  }

  .user-info {
    display: none;
  }
}
</style>

