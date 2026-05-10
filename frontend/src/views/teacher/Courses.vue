<template>
  <div class="teacher-courses">
    <div class="page-header">
      <div>
        <h1>My Courses</h1>
        <p>View and manage all the courses you teach</p>
      </div>
      <div class="header-actions">
        <div class="search-container">
          <div class="search-input-wrapper">
            <svg class="search-icon" width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
              <circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="2"/>
              <path d="M12.5 12.5L17 17" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
            <input
              type="text"
              v-model="searchQuery"
              @input="handleSearch"
              placeholder="Search by course name, description..."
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
        </div>
        <button class="btn btn-primary" @click="fetchCourses">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M4 10C4 10 4 4 10 4C16 4 16 10 16 10C16 10 16 16 10 16C4 16 4 10 4 10Z" stroke="currentColor" stroke-width="2"/>
            <path d="M10 4V10L13 13" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
          </svg>
          Refresh
        </button>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="isLoading && courses.length === 0" class="loading-state">
      <div class="loading-spinner"></div>
      <p>Loading courses...</p>
    </div>

    <!-- Empty State -->
    <div v-else-if="courses.length === 0 && !searchQuery" class="empty-state">
      <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect x="4" y="8" width="56" height="48" rx="4" stroke="var(--gray)" stroke-width="2"/>
        <path d="M24 24H40M24 32H40M24 40H32" stroke="var(--gray)" stroke-width="2" stroke-linecap="round"/>
      </svg>
      <h3>No Courses Found</h3>
      <p>You haven't been assigned any courses yet</p>
    </div>

    <!-- Search Results Info -->
    <div v-if="searchQuery && courses.length > 0" class="info-message">
      <div class="info-content">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="10" cy="10" r="8" stroke="currentColor" stroke-width="2"/>
          <path d="M10 6V10M10 14H10.01" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
        <span>Found <strong>{{ courses.length }}</strong> course{{ courses.length !== 1 ? 's' : '' }} matching "<strong>{{ searchQuery }}</strong>"</span>
        <button @click="clearSearch" class="btn-link">Clear search</button>
      </div>
    </div>

    <!-- No Search Results -->
    <div v-if="searchQuery && courses.length === 0 && !isLoading" class="empty-state">
      <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="24" cy="24" r="18" stroke="var(--gray)" stroke-width="2"/>
        <path d="M38 38L52 52" stroke="var(--gray)" stroke-width="2" stroke-linecap="round"/>
        <path d="M24 16V24M20 20H28" stroke="var(--gray)" stroke-width="2" stroke-linecap="round"/>
      </svg>
      <h3>No Courses Found</h3>
      <p>No courses match your search for "{{ searchQuery }}"</p>
      <button class="btn btn-secondary" @click="clearSearch">
        Clear search
      </button>
    </div>

    <!-- Error Message -->
    <div v-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </div>

    <!-- Course Management Modal -->
    <div
      v-if="showManageModal"
      class="modal-overlay"
      :class="{ closing: isClosing }"
      @click="closeManageModal"
    >
      <!-- Close Button (Outside Modal Container) -->
      <button class="close-btn-floating" @click="closeManageModal">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M18 6L6 18M6 6L18 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
      </button>

      <div
        class="modal-container"
        :class="{ closing: isClosing }"
        @click.stop
      >
        <!-- Modal Sidebar Navigation -->
        <div class="modal-sidebar-nav">
          <div class="modal-sidebar-header">
            <div class="course-mini-info">
              <div class="mini-icon" :style="{ background: getCourseGradient(selectedCourse?.course_id || '') }">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <rect x="4" y="6" width="16" height="12" rx="1" stroke="white" stroke-width="2"/>
                  <path d="M8 6V18M16 6V18M4 11H20M4 13H20" stroke="white" stroke-width="2" stroke-linecap="round"/>
                </svg>
              </div>
              <div class="mini-text">
                <div class="mini-course-name">{{ selectedCourse?.course_name || '' }}</div>
                <div class="mini-course-id">Course Management</div>
              </div>
            </div>
          </div>

          <nav class="modal-nav-links">
            <button 
              class="modal-nav-item" 
              :class="{ active: activeModalTab === 'home' }"
              @click="setActiveTab('home')"
            >
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M3 10L10 3L17 10M5 8V16C5 16.5523 5.44772 17 6 17H8M12 17H14C14.5523 17 15 16.5523 15 16V8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
              </svg>
              <span>Home Page</span>
            </button>



            <button 
              class="modal-nav-item"
              :class="{ active: activeModalTab === 'content' }"
              @click="setActiveTab('content')"
            >
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M4 4H16V16H4V4Z" stroke="currentColor" stroke-width="2"/>
                <path d="M8 8H12M8 12H12" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
              </svg>
              <span>Material</span>
            </button>



            <button 
              class="modal-nav-item"
              :class="{ active: activeModalTab === 'Assignment' }"
              @click="setActiveTab('Assignment')"
            >
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M4 6H16M4 10H16M4 14H12" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
              </svg>
              <span>Assignment</span>
            </button>

            <button 
              class="modal-nav-item"
              :class="{ active: activeModalTab === 'gradebook' }"
              @click="setActiveTab('gradebook')"
            >
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="3" y="3" width="14" height="14" rx="2" stroke="currentColor" stroke-width="2"/>
                <path d="M7 7H13M7 10H13M7 13H10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
              </svg>
              <span>Gradebook</span>
            </button>


          </nav>
        </div>

        <!-- Modal Main Content -->
        <div class="modal-main-content" v-if="selectedCourse">
          <!-- Course Header -->
          <div v-if="activeModalTab !== 'content' && activeModalTab !== 'Assignment' && activeModalTab !== 'gradebook'" class="course-detail-header" :style="{ background: getCourseGradient(selectedCourse.course_id) }">
            <div class="course-detail-icon">
              <svg width="60" height="60" viewBox="0 0 60 60" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="10" y="15" width="40" height="30" rx="3" stroke="white" stroke-width="3"/>
                <path d="M20 15V45M40 15V45M10 27H50M10 33H50" stroke="white" stroke-width="3" stroke-linecap="round"/>
              </svg>
            </div>
            <h2>{{ selectedCourse.course_name }}</h2>
            <div class="course-meta-badges">
              <span class="badge">{{ selectedCourse.week }} Weeks</span>
              <span class="badge">{{ selectedCourse.student_count }} Students</span>
              <span class="badge" :class="getCourseStatus(selectedCourse.start_time, selectedCourse.end_time, selectedCourse.week).class">
                {{ getCourseStatus(selectedCourse.start_time, selectedCourse.end_time, selectedCourse.week).text }}
              </span>
            </div>
          </div>

          <!-- Tab Content Based on Active Sidebar Tab -->
          <div class="tab-content-wrapper">
            <!-- Home Page Tab -->
            <div v-if="activeModalTab === 'home'" class="course-details-section">
              <div class="section-title">Course Information</div>
              
              <div class="detail-group">
                <div class="detail-item">
                  <div class="detail-label">
                    <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M10 10C11.6569 10 13 8.65685 13 7C13 5.34315 11.6569 4 10 4C8.34315 4 7 5.34315 7 7C7 8.65685 8.34315 10 10 10Z" stroke="currentColor" stroke-width="2"/>
                      <path d="M4 18V16.5C4 14.567 5.567 13 7.5 13H12.5C14.433 13 16 14.567 16 16.5V18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    </svg>
                    Teacher
                  </div>
                  <div class="detail-value">{{ selectedCourse.teacher_name }}</div>
                </div>

                <div class="detail-item">
                  <div class="detail-label">
                    <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M10 5C11.6569 5 13 6.34315 13 8C13 9.65685 11.6569 11 10 11C8.34315 11 7 9.65685 7 8C7 6.34315 8.34315 5 10 5Z" stroke="currentColor" stroke-width="2"/>
                      <path d="M4 18C4 15.2386 6.23858 13 9 13H11C13.7614 13 16 15.2386 16 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                      <path d="M13 7C13.5523 7 14 7.44772 14 8C14 8.55228 13.5523 9 13 9" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                      <path d="M16 17C16.5523 17 17 17.4477 17 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    </svg>
                    Total Students
                  </div>
                  <div class="detail-value">{{ selectedCourse.student_count }} Student{{ selectedCourse.student_count !== 1 ? 's' : '' }}</div>
                </div>
              </div>

              <div class="detail-group">
                <div class="detail-item full-width">
                  <div class="detail-label">
                    <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <rect x="3" y="3" width="14" height="14" rx="2" stroke="currentColor" stroke-width="2"/>
                      <path d="M3 7H17M7 3V7" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    </svg>
                    Course Duration
                  </div>
                  <div class="detail-value">{{ formatDateOnly(selectedCourse.start_time) }} - {{ formatDateOnly(selectedCourse.end_time) }}</div>
                </div>
              </div>

              <div class="detail-group">
                <div class="detail-item full-width">
                  <div class="detail-label">
                    <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M3 3H17V17H3V3Z" stroke="currentColor" stroke-width="2"/>
                      <path d="M7 7H13M7 10H13M7 13H10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    </svg>
                    Description
                  </div>
                  <div class="detail-value description">{{ selectedCourse.course_info || 'No description available' }}</div>
                </div>
              </div>
            </div>

            <!-- Content Tab -->
            <div v-else-if="activeModalTab === 'content'">
              <CourseMaterial
                :course-id="selectedCourse.course_id"
                :course-name="selectedCourse.course_name"
                :total-weeks="selectedCourse.week"
              />
            </div>

            <!-- Assignment Tab -->
            <div v-else-if="activeModalTab === 'Assignment'">
              <CourseAssignment
                :course-id="selectedCourse.course_id"
                :course-name="selectedCourse.course_name"
                :total-weeks="selectedCourse.week"
              />
            </div>

            <!-- Gradebook Tab -->
            <div v-else-if="activeModalTab === 'gradebook'">
              <CourseGradebook
                :course-id="selectedCourse.course_id"
                :course-name="selectedCourse.course_name"
                :total-weeks="selectedCourse.week"
              />
            </div>

            <!-- Other Tabs (Placeholder) -->
            <div v-else class="coming-soon-tab">
              <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
                <circle cx="32" cy="32" r="28" stroke="var(--gray)" stroke-width="2"/>
                <path d="M32 20V32M32 44H32.02" stroke="var(--gray)" stroke-width="2" stroke-linecap="round"/>
              </svg>
              <h3>Coming Soon</h3>
              <p>This feature is under development</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Courses Grid -->
    <div v-if="courses.length > 0" class="courses-grid">
      <div class="course-card" v-for="course in courses" :key="course.course_id">
        <div class="course-header" :style="{ background: getCourseGradient(course.course_id) }">
          <div class="course-icon">
            <svg width="40" height="40" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
              <rect x="6" y="10" width="28" height="20" rx="2" stroke="white" stroke-width="2"/>
              <path d="M14 10V30M26 10V30M6 18H34M6 22H34" stroke="white" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </div>
        </div>
        <div class="course-content">
          <h3>{{ course.course_name }}</h3>
          <p class="course-description">{{ course.course_info }}</p>
          
          <!-- Course Status Badge -->
          <div class="course-status-badge" :class="getCourseStatus(course.start_time, course.end_time, course.week).class">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M8 2V8L11 11M14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2C11.3137 2 14 4.68629 14 8Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
            </svg>
            {{ getCourseStatus(course.start_time, course.end_time, course.week).text }}
          </div>

          <div class="course-meta">
            <div class="meta-item">
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M8 8C9.10457 8 10 7.10457 10 6C10 4.89543 9.10457 4 8 4C6.89543 4 6 4.89543 6 6C6 7.10457 6.89543 8 8 8Z" stroke="currentColor" stroke-width="1.5"/>
                <path d="M4 14V12.6667C4 11.9594 4.28095 11.2811 4.78105 10.781C5.28115 10.281 5.95942 10 6.66667 10H9.33333C10.0406 10 10.7189 10.281 11.219 10.781C11.719 11.2811 12 11.9594 12 12.6667V14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
              <strong>{{ course.teacher_name }}</strong>
            </div>
            <div class="meta-item">
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M8 4C9.65685 4 11 5.34315 11 7C11 8.65685 9.65685 10 8 10C6.34315 10 5 8.65685 5 7C5 5.34315 6.34315 4 8 4Z" stroke="currentColor" stroke-width="1.5"/>
                <path d="M3 14C3 11.7909 4.79086 10 7 10H9C11.2091 10 13 11.7909 13 14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                <path d="M11 6C11.5523 6 12 6.44772 12 7C12 7.55228 11.5523 8 11 8" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                <path d="M13 13C13.5523 13 14 13.4477 14 14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
              {{ course.student_count }} Student{{ course.student_count !== 1 ? 's' : '' }}
            </div>
            <div class="meta-item">
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="2" y="2" width="12" height="12" rx="1" stroke="currentColor" stroke-width="1.5"/>
                <path d="M2 6H14M6 2V6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
              {{ course.week }} Week{{ course.week !== 1 ? 's' : '' }}
            </div>
          </div>
          <div class="course-actions">
            <button class="btn btn-primary btn-sm" @click="manageCourse(course)">
              Manage Course
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'
import { useAuthStore } from "../../stores/auth"
import { useRouter } from 'vue-router'
import CourseMaterial from './components/CourseMaterial.vue'
import CourseAssignment from './components/CourseAssignment.vue'
import CourseGradebook from './components/CourseGradebook.vue'


const authStore = useAuthStore()
const router = useRouter()
const isLoading = ref(false)
const errorMessage = ref('')

// Search state
const searchQuery = ref('')
const allCourses = ref([])
const courses = ref([])

// Modal state
const showManageModal = ref(false)
const selectedCourse = ref(null)
const activeModalTab = ref('home')
const isClosing = ref(false)

// Fetch courses when component mounts
onMounted(() => {
  fetchCourses()
})

const fetchCourses = async () => {
  isLoading.value = true
  errorMessage.value = ''
  
  try {
    const token = authStore.token
    
    if (!token) {
      throw new Error('No authentication token found. Please log in again.')
    }

    // Decode JWT token to get teacher_id
    const payload = JSON.parse(atob(token.split('.')[1]))
    const teacherId = payload.sub || payload.user_id || payload.id
    
    if (!teacherId) {
      throw new Error('Unable to retrieve teacher ID from token.')
    }

    console.log('Fetching courses for teacher:', teacherId)

    const response = await axios.post('/api/select_course_by_teacher_id', 
      {
        user_id: teacherId
      },
      {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      }
    )
    
    if (response.data.code === "20000") {
      allCourses.value = response.data.courses || []
      courses.value = allCourses.value
      console.log('Courses loaded successfully:', courses.value.length, 'course(s)')
    } else {
      throw new Error('Failed to fetch courses: ' + (response.data.message || 'Unknown error'))
    }
  } catch (error) {
    console.error('Error fetching courses:', error)
    
    if (error.response) {
      switch (error.response.status) {
        case 401:
          errorMessage.value = 'Authentication failed. Please log in again.'
          setTimeout(() => {
            authStore.logout()
            router.push('/login')
          }, 2000)
          break
        case 403:
          errorMessage.value = 'Access forbidden. You do not have permission to view courses.'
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
      errorMessage.value = error.message || 'Failed to load courses. Please try again.'
    }
    
    setTimeout(() => {
      errorMessage.value = ''
    }, 5000)
  } finally {
    isLoading.value = false
  }
}

// Search handler
const handleSearch = () => {
  const query = searchQuery.value.toLowerCase().trim()
  
  if (!query) {
    courses.value = allCourses.value
    return
  }
  
  courses.value = allCourses.value.filter(course => {
    const courseName = course.course_name?.toLowerCase() || ''
    const courseInfo = course.course_info?.toLowerCase() || ''
    const courseId = course.course_id?.toLowerCase() || ''
    
    return courseName.includes(query) ||
           courseInfo.includes(query) ||
           courseId.includes(query)
  })
}

// Clear search
const clearSearch = () => {
  searchQuery.value = ''
  courses.value = allCourses.value
}

// Helper functions
const getCourseGradient = (courseId) => {
  const gradients = [
    'linear-gradient(135deg, #4A90E2, #5BA8E8)',
    'linear-gradient(135deg, #28A745, #34CE57)',
    'linear-gradient(135deg, #9C27B0, #BA68C8)',
    'linear-gradient(135deg, #FFC107, #FFD54F)',
    'linear-gradient(135deg, #FF6B6B, #FF8E8E)',
    'linear-gradient(135deg, #48DBFB, #6FE7FF)'
  ]
  
  const hash = courseId.split('').reduce((a, b) => {
    a = ((a << 5) - a) + b.charCodeAt(0)
    return a & a
  }, 0)
  
  return gradients[Math.abs(hash) % gradients.length]
}

const formatDate = (dateString) => {
  if (!dateString) return 'N/A'
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  })
}

const formatDateFull = (dateString) => {
  if (!dateString) return 'N/A'
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

const formatDateOnly = (dateString) => {
  if (!dateString) return 'N/A'
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

const manageCourse = (course) => {
  selectedCourse.value = course
  showManageModal.value = true
  activeModalTab.value = 'home'
  isClosing.value = false
  // Prevent body scroll when modal is open
  document.body.style.overflow = 'hidden'
  console.log('Opening course management for:', course.course_name)
}

const closeManageModal = () => {
  if (isClosing.value) return
  isClosing.value = true
  // Restore body scroll
  document.body.style.overflow = ''
  setTimeout(() => {
    showManageModal.value = false
    isClosing.value = false
    selectedCourse.value = null
  }, 350)
}

const setActiveTab = (tab) => {
  activeModalTab.value = tab
}

// Calculate current week based on start_time, end_time
const getCurrentWeek = (startTime, endTime) => {
  const now = new Date()
  const start = new Date(startTime)
  const end = new Date(endTime)
  
  // Check if current date is within course period
  if (now < start || now > end) {
    return null // Course is not active
  }
  
  // Calculate the number of days since course start
  const daysSinceStart = Math.floor((now - start) / (1000 * 60 * 60 * 24))
  
  // Calculate current week (1-based)
  const currentWeek = Math.floor(daysSinceStart / 7) + 1
  
  return currentWeek
}

// Get course status label
const getCourseStatus = (startTime, endTime, totalWeeks) => {
  const currentWeek = getCurrentWeek(startTime, endTime)
  
  if (currentWeek === null) {
    return {
      status: 'closed',
      text: 'Course Closed',
      class: 'status-closed'
    }
  }
  
  return {
    status: 'active',
    text: `Week ${currentWeek} of ${totalWeeks}`,
    class: 'status-active'
  }
}
</script>

<style scoped>
.teacher-courses {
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

.header-actions {
  display: flex;
  gap: 12px;
  align-items: center;
  flex-wrap: wrap;
}

.search-container {
  flex: 1;
  min-width: 300px;
  max-width: 600px;
}

.search-input-wrapper {
  position: relative;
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
  padding: 10px 40px 10px 40px;
  border: 2px solid var(--gray);
  border-radius: 8px;
  font-size: 14px;
  transition: all 0.3s ease;
  box-sizing: border-box;
}

.search-input:focus {
  outline: none;
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

.search-input::placeholder {
  color: var(--text-light);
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

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 80px 20px;
  text-align: center;
  background: white;
  border-radius: 16px;
  box-shadow: 0 2px 8px var(--shadow);
}

.empty-state h3 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 16px 0 8px;
}

.empty-state p {
  color: var(--text-light);
  margin-bottom: 24px;
}

.info-message {
  background: #D1ECF1;
  color: #0C5460;
  padding: 12px 16px;
  border-radius: 8px;
  margin-bottom: 20px;
  border: 1px solid #BEE5EB;
  font-weight: 500;
}

.info-content {
  display: flex;
  align-items: center;
  gap: 10px;
}

.info-content svg {
  flex-shrink: 0;
}

.info-content strong {
  font-weight: 600;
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
  margin-left: auto;
  transition: opacity 0.3s ease;
}

.btn-link:hover {
  opacity: 0.8;
}

.error-message {
  background: #F8D7DA;
  color: var(--danger);
  padding: 12px 16px;
  border-radius: 8px;
  margin-bottom: 20px;
  border: 1px solid #F5C6CB;
  font-weight: 500;
}

.courses-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 24px;
}

.course-card {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 2px 8px var(--shadow);
  transition: all 0.3s ease;
  animation: fadeIn 0.5s ease;
}

.course-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px var(--shadow-md);
}

.course-header {
  position: relative;
  height: 120px;
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  padding: 16px;
}

.course-icon {
  position: absolute;
  left: 16px;
  top: 16px;
}

.course-content {
  padding: 24px;
}

.course-content h3 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.course-description {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  font-size: 14px;
  color: var(--text-light);
  margin-bottom: 12px;
  min-height: 40px;
}

.course-status-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  margin-bottom: 16px;
  transition: all 0.3s ease;
}

.status-active {
  background: #D4EDDA;
  color: #155724;
  border: 1px solid #C3E6CB;
}

.status-active svg {
  color: #28A745;
}

.status-closed {
  background: #F8D7DA;
  color: #721C24;
  border: 1px solid #F5C6CB;
}

.status-closed svg {
  color: #DC3545;
}

.course-meta {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 16px;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: var(--text-light);
}

.course-actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.btn-sm {
  padding: 8px 16px;
  font-size: 13px;
  flex: 1;
  justify-content: center;
}

/* Modal Styles */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.6);
  z-index: 1000;
  display: flex;
  justify-content: flex-end;
  animation: fadeIn 0.3s ease;
  overflow: hidden;
}

.modal-overlay.closing {
  animation: fadeOut 0.35s ease forwards;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

@keyframes fadeOut {
  from {
    opacity: 1;
  }
  to {
    opacity: 0;
  }
}

.modal-container {
  background: white;
  width: calc(100% - 40px);
  height: 100vh;
  box-shadow: -4px 0 20px rgba(0, 0, 0, 0.2);
  animation: slideInRight 0.3s ease;
  display: flex;
  overflow: hidden;
  position: relative;
  transform-origin: right center;
}

.modal-container.closing {
  animation: shrinkRightToLeft 0.35s forwards ease-in;
}

@keyframes slideInRight {
  from {
    transform: translateX(100%);
  }
  to {
    transform: translateX(0);
  }
}

@keyframes shrinkRightToLeft {
  from {
    transform: scaleX(1);
    opacity: 1;
  }
  to {
    transform: scaleX(0);
    opacity: 0;
  }
}

.close-btn-floating {
  position: fixed;
  top: 20px;
  left: 8px;
  background: var(--light-blue);
  border: none;
  width: 40px;
  height: 40px;
  border-radius: 12px;
  cursor: pointer;
  color: var(--primary-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  z-index: 1001;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.close-btn-floating:hover {
  background: var(--primary-blue);
  color: white;
  transform: rotate(90deg) scale(1.05);
}

/* Modal Sidebar Navigation */
.modal-sidebar-nav {
  width: 260px;
  background: #f8f9fa;
  border-right: 1px solid var(--gray);
  display: flex;
  flex-direction: column;
  overflow-y: auto;
}

.modal-sidebar-header {
  padding: 24px 16px;
  border-bottom: 1px solid var(--gray);
}

.course-mini-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.mini-icon {
  width: 48px;
  height: 48px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.mini-text {
  flex: 1;
  min-width: 0;
}

.mini-course-name {
  font-size: 14px;
  font-weight: 700;
  color: var(--text-dark);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.mini-course-id {
  font-size: 12px;
  color: var(--text-light);
  margin-top: 2px;
}

.modal-nav-links {
  padding: 16px 8px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.modal-nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  background: none;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  color: var(--text-dark);
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
  text-align: left;
  width: 100%;
}

.modal-nav-item:hover {
  background: white;
  color: var(--primary-blue);
}

.modal-nav-item.active {
  background: var(--primary-blue);
  color: white;
}

.modal-nav-item svg {
  flex-shrink: 0;
}

/* Modal Main Content */
.modal-main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
}

.course-detail-header {
  padding: 48px 32px;
  text-align: center;
  color: white;
  position: relative;
}

.course-detail-icon {
  display: flex;
  justify-content: center;
  margin-bottom: 24px;
}

.course-detail-header h2 {
  font-size: 28px;
  font-weight: 700;
  margin-bottom: 12px;
  color: white;
}

.course-meta-badges {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  justify-content: center;
}

.badge {
  display: inline-flex;
  align-items: center;
  background: rgba(255, 255, 255, 0.2);
  padding: 6px 12px;
  border-radius: 16px;
  font-size: 12px;
  font-weight: 600;
  color: white;
  backdrop-filter: blur(10px);
}

.tab-content-wrapper {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
}

.coming-soon-tab {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 80px 20px;
  text-align: center;
}

.coming-soon-tab h3 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 16px 0 8px;
}

.coming-soon-tab p {
  color: var(--text-light);
  font-size: 14px;
}

.course-details-section {
  flex: 1;
  padding: 32px;
}

.section-title {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 24px;
  padding-bottom: 12px;
  border-bottom: 2px solid var(--gray);
}

.detail-group {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
  margin-bottom: 32px;
}

.detail-group:last-child {
  margin-bottom: 0;
}

.detail-item {
  background: var(--lighter-blue);
  padding: 20px;
  border-radius: 12px;
  transition: all 0.3s ease;
}

.detail-item:hover {
  background: var(--light-blue);
  transform: translateY(-2px);
}

.detail-item.full-width {
  grid-column: 1 / -1;
}

.detail-label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  font-weight: 600;
  color: var(--text-light);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 12px;
}

.detail-label svg {
  color: var(--primary-blue);
}

.detail-value {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
  word-break: break-word;
}

.detail-value.description {
  font-weight: 400;
  line-height: 1.6;
  color: var(--text-light);
}

.modal-status-badge {
  display: inline-flex;
  align-items: center;
  padding: 8px 16px;
  border-radius: 24px;
  font-size: 14px;
  font-weight: 600;
}

/* Responsive Design */
@media (max-width: 768px) {
  .header-actions {
    width: 100%;
  }

  .search-container {
    min-width: 100%;
    max-width: 100%;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }

  .modal-container {
    width: 100%;
    flex-direction: column;
  }

  .modal-sidebar-nav {
    width: 100%;
    max-height: 150px;
    border-right: none;
    border-bottom: 1px solid var(--gray);
  }

  .modal-nav-links {
    flex-direction: row;
    overflow-x: auto;
    padding: 8px;
  }

  .modal-nav-item span {
    display: none;
  }

  .detail-group {
    grid-template-columns: 1fr;
  }

  .course-detail-header {
    padding: 32px 24px;
  }

  .course-detail-header h2 {
    font-size: 24px;
  }

  .course-details-section {
    padding: 24px;
  }

  .close-btn-floating {
    top: 12px;
    left: 12px;
    width: 42px;
    height: 42px;
  }
}
</style>

