<template>
  <div class="student-home">
    <!-- Welcome Section -->
    <div class="welcome-section">
      <div class="welcome-content">
        <h1>Welcome back, {{ authStore.user?.name }}! 🎓</h1>
        <p>Continue your learning journey today</p>
      </div>
    </div>

    <!-- Assignments List -->
    <!-- <div class="assignments-section">
      <div class="section-header">
        <h2>📚 My Assignments</h2>
      </div>

      <div v-if="isLoading" class="loading-state">
        <svg class="spinner" width="40" height="40" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="20" cy="20" r="18" stroke="currentColor" stroke-width="2" stroke-dasharray="113" stroke-dashoffset="56"/>
        </svg>
        <p>Loading assignments...</p>
      </div>

      <div v-else-if="assignments.length === 0" class="empty-state">
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M16 8H48L56 16V56H8V8H16Z" stroke="var(--gray)" stroke-width="2"/>
          <path d="M20 20H44M20 28H44M20 36H32" stroke="var(--gray)" stroke-width="2" stroke-linecap="round"/>
        </svg>
        <p>No assignments found</p>
      </div>

      <div v-else class="assignments-list">
        <div v-for="(assignment, index) in assignments" :key="assignment.uuid || index" class="assignment-card">
          <div class="assignment-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M8 3H16L20 7V21H4V3H8Z" stroke="currentColor" stroke-width="1.5"/>
              <path d="M8 10H16M8 14H16M8 18H12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
            </svg>
          </div>
          <div class="assignment-info">
            <h3 class="assignment-title">{{ assignment.title || 'Untitled Assignment' }}</h3>
            <div class="assignment-meta">
              <span class="meta-item">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M8 2L10 5H15L11 9L12 14L8 11L4 14L5 9L1 5H6L8 2Z" stroke="currentColor" stroke-width="1.5"/>
                </svg>
                {{ assignment.course_name || 'Course' }}
              </span>
              <span class="meta-item">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1"/>
                  <path d="M8 3V8L10 10" stroke="currentColor" stroke-width="1" stroke-linecap="round"/>
                </svg>
                Start: {{ formatDateTime(assignment.start_time) }}
              </span>
              <span class="meta-item">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1"/>
                  <path d="M8 3V8L10 10" stroke="currentColor" stroke-width="1" stroke-linecap="round"/>
                </svg>
                End: {{ formatDateTime(assignment.end_time) }}
              </span>
            </div>
          </div>
        </div>
      </div>
    </div> -->
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '../../stores/auth'
import axios from 'axios'

const authStore = useAuthStore()

const assignments = ref([])
const isLoading = ref(false)

// Format date time for display
const formatDateTime = (dateTimeString) => {
  if (!dateTimeString) return 'N/A'
  try {
    const date = new Date(dateTimeString)
    return date.toLocaleString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  } catch (error) {
    return dateTimeString
  }
}

// Load assignments from API
const loadAssignments = async () => {
  isLoading.value = true
  
  try {
    const token = localStorage.getItem('token')
    
    if (!token) {
      console.error('No token found')
      return
    }

    // Decode JWT token to get user_id
    const payload = JSON.parse(atob(token.split('.')[1]))
    const userId = payload.sub || payload.user_id || payload.id
    
    if (!userId) {
      console.error('Unable to retrieve user ID from token')
      return
    }

    console.log("student_id", userId.toString())

    const response = await axios.post('/api/select_assignment_by_student_id', {
      user_id: userId.toString()
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    if (response.data.code === '20000' && response.data.assignments) {
      assignments.value = response.data.assignments || []
      console.log('Assignments loaded successfully:', assignments.value)
    } else {
      assignments.value = []
    }
  } catch (error) {
    console.error('Failed to load assignments:', error)
    assignments.value = []
  } finally {
    isLoading.value = false
  }
}

// Load assignments on mount
onMounted(() => {
  loadAssignments()
})
</script>

<style scoped>
.student-home {
  max-width: 1400px;
  margin: 0 auto;
}

.welcome-section {
  background: white;
  border-radius: 16px;
  padding: 32px;
  margin-bottom: 32px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.welcome-content h1 {
  font-size: 28px;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.welcome-content p {
  color: var(--text-light);
  font-size: 16px;
}

.assignments-section {
  background: white;
  border-radius: 16px;
  padding: 28px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.section-header {
  margin-bottom: 24px;
}

.section-header h2 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
}

.loading-state,
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  text-align: center;
  color: var(--text-light);
}

.loading-state svg,
.empty-state svg {
  margin-bottom: 16px;
  color: var(--gray);
}

.loading-state p,
.empty-state p {
  font-size: 14px;
  margin: 0;
}

.spinner {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

.assignments-list {
  display: grid;
  gap: 16px;
}

.assignment-card {
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding: 20px;
  border-radius: 12px;
  background: var(--lighter-blue);
  border: 2px solid transparent;
  transition: all 0.3s ease;
}

.assignment-card:hover {
  border-color: var(--primary-blue);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.assignment-icon {
  width: 48px;
  height: 48px;
  border-radius: 10px;
  background: var(--primary-blue);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.assignment-info {
  flex: 1;
  min-width: 0;
}

.assignment-title {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0 0 12px 0;
}

.assignment-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: var(--text-light);
}

.meta-item svg {
  flex-shrink: 0;
  color: var(--primary-blue);
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 768px) {
  .welcome-section {
    padding: 24px;
  }

  .assignments-section {
    padding: 20px;
  }

  .assignment-card {
    flex-direction: column;
    gap: 12px;
  }

  .assignment-meta {
    flex-direction: column;
    gap: 8px;
  }
}
</style>

