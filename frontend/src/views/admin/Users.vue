<template>
  <div class="admin-users">
    <div class="page-header">
      <div>
        <h1>User Management</h1>
        <p>Manage all users, roles, and permissions</p>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="isLoading && allUsers.length === 0" class="loading-state">
      <div class="loading-spinner"></div>
      <p>Loading users...</p>
    </div>

    <!-- Success Message -->
    <div v-if="showSuccessMessage" class="success-message">
      {{ successMessage }}
    </div>

    <!-- Error Message -->
    <div v-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </div>

    <template v-if="!isLoading || allUsers.length > 0">
    <div class="user-stats">
      <div class="stat-box">
          <span class="stat-value">{{ studentCount }}</span>
        <span class="stat-label">Students</span>
      </div>
      <div class="stat-box">
          <span class="stat-value">{{ teacherCount }}</span>
        <span class="stat-label">Teachers</span>
      </div>
      <div class="stat-box">
          <span class="stat-value">{{ adminCount }}</span>
        <span class="stat-label">Administrators</span>
      </div>
    </div>

    <div class="users-table-section">
      <div class="table-header">
          <div class="search-input-wrapper">
            <svg class="search-icon" width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
              <circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="2"/>
              <path d="M12.5 12.5L17 17" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
            <input 
              type="search" 
              v-model="searchQuery"
              @input="handleSearch"
              placeholder="Search by name, email, or user ID..." 
              class="search-input"
            >
            <button 
              v-if="searchQuery"
              @click="clearSearch"
              class="clear-search-btn"
              type="button"
            >
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M12 4L4 12M4 4L12 12" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
              </svg>
            </button>
          </div>
          <select class="filter-select" v-model="roleFilter" @change="handleFilter">
            <option value="">All Roles</option>
            <option value="student">Students</option>
            <option value="teacher">Teachers</option>
            <option value="admin">Administrators</option>
        </select>
      </div>

        <!-- Search/Filter Info -->
        <div v-if="(searchQuery || roleFilter) && filteredUsers.length > 0" class="info-banner">
          <span>Showing <strong>{{ filteredUsers.length }}</strong> of <strong>{{ allUsers.length }}</strong> users</span>
          <button @click="clearFilters" class="btn-link">Clear filters</button>
        </div>

      <div class="table-container">
          <table class="users-table" v-if="filteredUsers.length > 0">
          <thead>
            <tr>
              <th>User</th>
              <th>Email</th>
              <th>Role</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
              <tr v-for="user in filteredUsers" :key="user.user_id">
              <td>
                <div class="user-cell">
                    <div class="user-avatar" :style="{ background: getUserColor(user.user_id) }">
                      {{ getUserInitials(user.user_name) }}
                    </div>
                    <div class="user-info">
                      <span class="user-name">{{ user.user_name }}</span>
                      <span class="user-id">ID: {{ user.user_id }}</span>
                    </div>
                </div>
              </td>
                <td>{{ user.user_email }}</td>
                <td>
                  <span class="badge" :class="'badge-' + user.role">
                    {{ capitalizeRole(user.role) }}
                  </span>
                </td>
              <td>
                <div class="action-buttons">
                    <button class="action-btn" @click="openEditModal(user)">Edit Role</button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
          <div v-else class="empty-state-table">
            <p>No users found matching your criteria</p>
          </div>
        </div>
      </div>
    </template>

    <!-- Edit Role Modal -->
    <div v-if="showEditModal" class="modal-overlay" @click="showEditModal = false">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h2>Edit User Role</h2>
          <button class="modal-close" @click="showEditModal = false">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M15 5L5 15M5 5L15 15" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </button>
        </div>
        
        <div class="modal-body">
          <div class="user-edit-info">
            <div class="user-avatar-large" :style="{ background: getUserColor(editingUser.user_id) }">
              {{ getUserInitials(editingUser.user_name) }}
            </div>
            <div class="user-details">
              <h3>{{ editingUser.user_name }}</h3>
              <p>{{ editingUser.user_email }}</p>
            </div>
          </div>

          <div class="form-group">
            <label for="user_role">User Role *</label>
            <select 
              id="user_role" 
              v-model="editingUser.role"
              class="role-select"
            >
              <option value="student">Student</option>
              <option value="teacher">Teacher</option>
              <option value="admin">Administrator</option>
            </select>
          </div>

          <div class="modal-actions">
            <button type="button" class="btn btn-secondary" @click="showEditModal = false">
              Cancel
            </button>
            <button type="button" class="btn btn-primary" @click="updateUserRole" :disabled="isLoading">
              {{ isLoading ? 'Updating...' : 'Update Role' }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from "../../stores/auth"

const authStore = useAuthStore()
const isLoading = ref(false)
const showSuccessMessage = ref(false)
const successMessage = ref('')
const errorMessage = ref('')

// User data
const allUsers = ref([])
const filteredUsers = ref([])
const searchQuery = ref('')
const roleFilter = ref('')

// Edit modal
const showEditModal = ref(false)
const editingUser = ref({
  user_id: '',
  user_name: '',
  user_email: '',
  role: ''
})

// Fetch users when component mounts
onMounted(() => {
  fetchUsers()
})

// Computed statistics
const studentCount = computed(() => {
  return allUsers.value.filter(user => user.role === 'student').length
})

const teacherCount = computed(() => {
  return allUsers.value.filter(user => user.role === 'teacher').length
})

const adminCount = computed(() => {
  return allUsers.value.filter(user => user.role === 'admin').length
})

// Fetch all users
const fetchUsers = async () => {
  isLoading.value = true
  errorMessage.value = ''
  
  try {
    const token = authStore.token
    
    if (!token) {
      throw new Error('No authentication token found. Please log in again.')
    }

    const response = await axios.post('/api/get_all_users', 
      {},
      {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      }
    )
    
    if (response.data.code === "20000") {
      allUsers.value = response.data.users
      filteredUsers.value = response.data.users
      console.log('Users loaded:', allUsers.value)
    } else {
      throw new Error('Failed to fetch users: ' + response.data.message)
    }
  } catch (error) {
    console.error('Error fetching users:', error)
    
    if (error.response) {
      switch (error.response.status) {
        case 401:
          errorMessage.value = 'Authentication failed. Please log in again.'
          break
        case 403:
          errorMessage.value = 'Access forbidden. You do not have permission to view users.'
          break
        case 404:
          errorMessage.value = 'API endpoint not found.'
          break
        case 500:
          errorMessage.value = 'Server error. Please try again later.'
          break
        default:
          errorMessage.value = error.response.data?.detail || 
                              error.response.data?.message || 
                              `Error: ${error.response.status}`
      }
    } else if (error.request) {
      errorMessage.value = 'Network error. Please check your connection.'
    } else {
      errorMessage.value = error.message || 'Failed to load users. Please try again.'
    }
    
    setTimeout(() => {
      errorMessage.value = ''
    }, 5000)
  } finally {
    isLoading.value = false
  }
}

// Search and filter logic
const handleSearch = () => {
  applyFilters()
}

const handleFilter = () => {
  applyFilters()
}

const applyFilters = () => {
  let result = allUsers.value

  // Apply role filter
  if (roleFilter.value) {
    result = result.filter(user => user.role === roleFilter.value)
  }

  // Apply search filter
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase().trim()
    result = result.filter(user => {
      const userName = user.user_name?.toLowerCase() || ''
      const userEmail = user.user_email?.toLowerCase() || ''
      const userId = user.user_id?.toLowerCase() || ''
      
      return userName.includes(query) ||
             userEmail.includes(query) ||
             userId.includes(query)
    })
  }

  filteredUsers.value = result
}

const clearSearch = () => {
  searchQuery.value = ''
  applyFilters()
}

const clearFilters = () => {
  searchQuery.value = ''
  roleFilter.value = ''
  filteredUsers.value = allUsers.value
}

// Open edit modal
const openEditModal = (user) => {
  editingUser.value = {
    user_id: user.user_id,
    user_name: user.user_name,
    user_email: user.user_email,
    role: user.role
  }
  showEditModal.value = true
}

// Update user role
const updateUserRole = async () => {
  isLoading.value = true
  errorMessage.value = ''
  
  try {
    const token = authStore.token
    
    if (!token) {
      throw new Error('No authentication token found. Please log in again.')
    }

    const response = await axios.post('/api/update_role', 
      {
        user_id: editingUser.value.user_id,
        role: editingUser.value.role
      },
      {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      }
    )
    
    if (response.data.code === "20000" || response.status === 200) {
      // Update local user data
      const userIndex = allUsers.value.findIndex(u => u.user_id === editingUser.value.user_id)
      if (userIndex !== -1) {
        allUsers.value[userIndex].role = editingUser.value.role
      }
      
      applyFilters()
      
      showEditModal.value = false
      successMessage.value = 'User role updated successfully!'
      showSuccessMessage.value = true
      
      setTimeout(() => {
        showSuccessMessage.value = false
      }, 3000)
    } else {
      throw new Error('Failed to update user role')
    }
  } catch (error) {
    console.error('Error updating user role:', error)
    
    if (error.response) {
      errorMessage.value = error.response.data?.detail || 
                          error.response.data?.message || 
                          'Failed to update user role'
    } else {
      errorMessage.value = error.message || 'Failed to update user role. Please try again.'
    }
    
    setTimeout(() => {
      errorMessage.value = ''
    }, 5000)
  } finally {
    isLoading.value = false
  }
}

// Helper functions
const getUserInitials = (name) => {
  if (!name) return '??'
  const parts = name.split(' ')
  if (parts.length >= 2) {
    return (parts[0][0] + parts[1][0]).toUpperCase()
  }
  return name.substring(0, 2).toUpperCase()
}

const getUserColor = (userId) => {
  const colors = [
    'linear-gradient(135deg, #4A90E2, #5BA8E8)',
    'linear-gradient(135deg, #28A745, #34CE57)',
    'linear-gradient(135deg, #9C27B0, #BA68C8)',
    'linear-gradient(135deg, #FFC107, #FFD54F)',
    'linear-gradient(135deg, #FF6B6B, #FF8E8E)',
    'linear-gradient(135deg, #48DBFB, #6FE7FF)'
  ]
  
  const hash = userId.split('').reduce((a, b) => {
    a = ((a << 5) - a) + b.charCodeAt(0)
    return a & a
  }, 0)
  
  return colors[Math.abs(hash) % colors.length]
}

const capitalizeRole = (role) => {
  if (!role) return ''
  return role.charAt(0).toUpperCase() + role.slice(1)
}
</script>

<style scoped>
.admin-users {
  max-width: 1600px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 32px;
  animation: fadeIn 0.5s ease;
}

.page-header h1 {
  font-size: 28px;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.page-header p {
  color: var(--text-light);
  font-size: 15px;
}

.user-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  margin-bottom: 32px;
}

.stat-box {
  background: white;
  padding: 24px;
  border-radius: 12px;
  box-shadow: 0 2px 8px var(--shadow);
  display: flex;
  flex-direction: column;
  align-items: center;
  animation: fadeIn 0.5s ease;
}

.stat-value {
  font-size: 36px;
  font-weight: 700;
  color: var(--primary-blue);
  margin-bottom: 8px;
}

.stat-label {
  font-size: 14px;
  color: var(--text-light);
}

.users-table-section {
  background: white;
  border-radius: 16px;
  padding: 28px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.table-header {
  display: flex;
  gap: 16px;
  margin-bottom: 24px;
}

.search-input-wrapper {
  position: relative;
  flex: 1;
  display: flex;
  align-items: center;
}

.search-icon {
  position: absolute;
  left: 12px;
  color: var(--text-light);
  pointer-events: none;
}

.search-input {
  width: 100%;
  padding: 12px 40px 12px 40px;
  border: 2px solid var(--gray);
  border-radius: 8px;
  font-size: 14px;
  transition: all 0.3s ease;
}

.search-input:focus {
  outline: none;
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

.clear-search-btn {
  position: absolute;
  right: 8px;
  background: none;
  border: none;
  padding: 4px;
  cursor: pointer;
  color: var(--text-light);
  border-radius: 4px;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
}

.clear-search-btn:hover {
  background: var(--gray);
  color: var(--text-dark);
}

.filter-select {
  padding: 12px 16px;
  border: 2px solid var(--gray);
  border-radius: 8px;
  font-size: 14px;
  background: white;
  cursor: pointer;
  transition: all 0.3s ease;
}

.filter-select:focus {
  outline: none;
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

.table-container {
  overflow-x: auto;
}

.users-table {
  width: 100%;
  border-collapse: collapse;
}

.users-table thead th {
  text-align: left;
  padding: 12px 16px;
  font-size: 13px;
  font-weight: 600;
  color: var(--text-light);
  text-transform: uppercase;
  border-bottom: 2px solid var(--gray);
}

.users-table tbody tr {
  border-bottom: 1px solid var(--gray);
  transition: background 0.2s ease;
}

.users-table tbody tr:hover {
  background: var(--lighter-blue);
}

.users-table tbody td {
  padding: 16px;
  font-size: 14px;
  color: var(--text-dark);
}

.user-cell {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 600;
  color: white;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 600;
}

.status-badge.active {
  background: #D4EDDA;
  color: var(--success);
}

.action-buttons {
  display: flex;
  gap: 8px;
}

.action-btn {
  padding: 6px 12px;
  border: none;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 500;
  cursor: pointer;
  background: var(--light-blue);
  color: var(--primary-blue);
}

.action-btn.danger {
  background: #FFEBEE;
  color: var(--danger);
}

.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  color: var(--text-light);
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 3px solid var(--gray);
  border-top: 3px solid var(--primary-blue);
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 16px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.success-message {
  background: #D4EDDA;
  color: var(--success);
  padding: 12px 16px;
  border-radius: 8px;
  margin-bottom: 20px;
  border: 1px solid #C3E6CB;
  font-weight: 500;
  animation: fadeIn 0.3s ease;
}

.error-message {
  background: #F8D7DA;
  color: var(--danger);
  padding: 12px 16px;
  border-radius: 8px;
  margin-bottom: 20px;
  border: 1px solid #F5C6CB;
  font-weight: 500;
  animation: fadeIn 0.3s ease;
}

.info-banner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  background: #D1ECF1;
  border: 1px solid #BEE5EB;
  border-radius: 8px;
  margin-bottom: 16px;
  font-size: 14px;
  color: #0C5460;
}

.btn-link {
  background: none;
  border: none;
  color: #0C5460;
  text-decoration: underline;
  cursor: pointer;
  font-weight: 600;
  padding: 0;
  transition: opacity 0.3s ease;
}

.btn-link:hover {
  opacity: 0.8;
}

.empty-state-table {
  text-align: center;
  padding: 40px 20px;
  color: var(--text-light);
}

.user-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.user-name {
  font-weight: 500;
  color: var(--text-dark);
}

.user-id {
  font-size: 12px;
  color: var(--text-light);
}

/* Modal Styles */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 20px;
}

.modal-content {
  background: white;
  border-radius: 16px;
  width: 100%;
  max-width: 500px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
  animation: modalSlideIn 0.3s ease;
}

@keyframes modalSlideIn {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 24px;
  border-bottom: 1px solid var(--gray);
}

.modal-header h2 {
  font-size: 22px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0;
}

.modal-close {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-light);
  padding: 4px;
  border-radius: 6px;
  transition: all 0.3s ease;
}

.modal-close:hover {
  background: var(--gray);
  color: var(--text-dark);
}

.modal-body {
  padding: 24px;
}

.user-edit-info {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
  padding: 16px;
  background: var(--lighter-blue);
  border-radius: 12px;
}

.user-avatar-large {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  font-weight: 700;
  color: white;
  flex-shrink: 0;
}

.user-details h3 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 4px;
}

.user-details p {
  font-size: 14px;
  color: var(--text-light);
  margin: 0;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  font-size: 14px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.role-select {
  width: 100%;
  padding: 12px;
  border: 2px solid var(--gray);
  border-radius: 8px;
  font-size: 14px;
  background: white;
  cursor: pointer;
  transition: all 0.3s ease;
}

.role-select:focus {
  outline: none;
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

.modal-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  margin-top: 24px;
  padding-top: 20px;
  border-top: 1px solid var(--gray);
}

.badge-student {
  background: #E3F2FD;
  color: #1976D2;
}

.badge-teacher {
  background: #E8F5E9;
  color: #388E3C;
}

.badge-admin {
  background: #FFF3E0;
  color: #F57C00;
}
</style>

