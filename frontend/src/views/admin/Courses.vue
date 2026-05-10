<template>
  <div class="admin-courses">
    <div class="page-header">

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
              placeholder="Search courses by name, description, teacher..."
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
        <div class="filter-group">
          <select v-model="sortBy" @change="applyFilters" class="filter-select">
            <option value="name">Sort: A-Z</option>
            <option value="date">Sort: Start Date</option>
          </select>
          <select v-model="filterTeacher" @change="applyFilters" class="filter-select">
            <option value="">All Teachers</option>
            <option 
              v-for="teacher in teachers" 
              :key="teacher.user_id" 
              :value="teacher.user_name"
            >
              {{ teacher.user_name }}
            </option>
          </select>
        </div>
        <button class="btn btn-primary" @click="showCreateModal = true">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M10 4V16M4 10H16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
          </svg>
          Create Course
        </button>
      </div>
    </div>

    <!-- Create Course Modal -->
    <div v-if="showCreateModal" class="modal-overlay" @click="showCreateModal = false">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h2>Create New Course</h2>
          <button class="modal-close" @click="showCreateModal = false">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M15 5L5 15M5 5L15 15" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </button>
        </div>
        
        <form @submit.prevent="createCourse" class="modal-form">
          <div class="form-group">
            <label for="class_name">Course Name *</label>
            <input
              id="class_name"
              v-model="newCourse.class_name"
              type="text"
              required
              placeholder="Enter course name"
            >
          </div>

          <div class="form-group">
            <label for="class_info">Course Description *</label>
            <textarea
              id="class_info"
              v-model="newCourse.class_info"
              required
              placeholder="Enter course description"
              rows="3"
            ></textarea>
          </div>

          <div class="form-group">
            <label for="teacher_select">Select Teacher *</label>
            <select
              id="teacher_select"
              v-model="newCourse.teacher_id"
              required
              @change="updateTeacherName('new')"
              class="select-input"
            >
              <option value="" disabled>Select a teacher</option>
              <option 
                v-for="teacher in teachers" 
                :key="teacher.user_id" 
                :value="teacher.user_id"
              >
                {{ teacher.user_name }} ({{ teacher.user_email }})
              </option>
            </select>
          </div>

          <div class="form-group">
            <label for="students_select">Select Students</label>
            <div class="multi-select-wrapper">
              <div class="selected-students" v-if="newCourse.selectedStudents.length > 0">
                <span 
                  v-for="studentId in newCourse.selectedStudents" 
                  :key="studentId"
                  class="student-tag"
                >
                  {{ getStudentName(studentId) }}
                  <button 
                    type="button" 
                    @click="removeStudent('new', studentId)"
                    class="remove-student"
                  >
                    <svg width="14" height="14" viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M10 4L4 10M4 4L10 10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    </svg>
                  </button>
                </span>
              </div>
              <select
                id="students_select"
                v-model="studentToAdd.new"
                @change="addStudent('new')"
                class="select-input"
              >
                <option value="">Select students to add...</option>
                <option 
                  v-for="student in availableStudents('new')" 
                  :key="student.user_id" 
                  :value="student.user_id"
                >
                  {{ student.user_name }} ({{ student.user_email }})
                </option>
              </select>
            </div>
          </div>

          <div class="form-row">
            <div class="form-group">
              <label for="start_time">Start Time *</label>
              <input
                id="start_time"
                v-model="newCourse.start_time"
                type="datetime-local"
                required
              >
            </div>

            <div class="form-group">
              <label for="week_duration">Week Duration *</label>
              <input
                id="week_duration"
                v-model.number="newCourse.week_duration"
                type="number"
                min="1"
                step="1"
                required
                placeholder="Enter number of weeks"
              >
            </div>
          </div>

          <div class="modal-actions">
            <button type="button" class="btn btn-secondary" @click="showCreateModal = false">
              Cancel
            </button>
            <button type="submit" class="btn btn-primary" :disabled="isLoading">
              {{ isLoading ? 'Creating...' : 'Create Course' }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- Edit Course Modal -->
<div v-if="showEditModal" class="modal-overlay" @click="showEditModal = false">
  <div class="modal-content" @click.stop>
    <div class="modal-header">
      <h2>Edit Course</h2>
      <button class="modal-close" @click="showEditModal = false">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M15 5L5 15M5 5L15 15" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
      </button>
    </div>
    
    <form @submit.prevent="updateCourse" class="modal-form">
      <div class="form-group">
        <label for="edit_class_name">Course Name *</label>
        <input
          id="edit_class_name"
          v-model="editingCourse.class_name"
          type="text"
          required
          placeholder="Enter course name"
        >
      </div>

      <div class="form-group">
        <label for="edit_class_info">Course Description *</label>
        <textarea
          id="edit_class_info"
          v-model="editingCourse.class_info"
          required
          placeholder="Enter course description"
          rows="3"
        ></textarea>
      </div>

      <div class="form-group">
        <label for="edit_teacher_select">Select Teacher *</label>
        <select
          id="edit_teacher_select"
          v-model="editingCourse.teacher_id"
          required
          @change="updateTeacherName('edit')"
          class="select-input"
        >
          <option value="" disabled>Select a teacher</option>
          <option 
            v-for="teacher in teachers" 
            :key="teacher.user_id" 
            :value="teacher.user_id"
          >
            {{ teacher.user_name }} ({{ teacher.user_email }})
          </option>
        </select>
      </div>

      <div class="form-group">
        <label for="edit_students_select">Select Students</label>
        <div class="multi-select-wrapper">
          <div class="selected-students" v-if="editingCourse.selectedStudents.length > 0">
            <span 
              v-for="studentId in editingCourse.selectedStudents" 
              :key="studentId"
              class="student-tag"
            >
              {{ getStudentName(studentId) }}
              <button 
                type="button" 
                @click="removeStudent('edit', studentId)"
                class="remove-student"
              >
                <svg width="14" height="14" viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M10 4L4 10M4 4L10 10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                </svg>
              </button>
            </span>
          </div>
          <select
            id="edit_students_select"
            v-model="studentToAdd.edit"
            @change="addStudent('edit')"
            class="select-input"
          >
            <option value="">Select students to add...</option>
            <option 
              v-for="student in availableStudents('edit')" 
              :key="student.user_id" 
              :value="student.user_id"
            >
              {{ student.user_name }} ({{ student.user_email }})
            </option>
          </select>
        </div>
      </div>

      <div class="form-row">
        <div class="form-group">
          <label for="edit_start_time">Start Time *</label>
          <input
            id="edit_start_time"
            v-model="editingCourse.start_time"
            type="datetime-local"
            required
          >
        </div>

        <div class="form-group">
          <label for="edit_week_duration">Week Duration *</label>
          <input
            id="edit_week_duration"
            v-model.number="editingCourse.week_duration"
            type="number"
            min="1"
            step="1"
            required
            placeholder="Enter number of weeks"
          >
        </div>
      </div>

      <div class="modal-actions">
        <button type="button" class="btn btn-secondary" @click="showEditModal = false">
          Cancel
        </button>
        <button type="submit" class="btn btn-primary" :disabled="isLoading">
          {{ isLoading ? 'Updating...' : 'Update Course' }}
        </button>
      </div>
    </form>
  </div>
</div>

<!-- Delete Confirmation Modal -->
<div v-if="showDeleteModal" class="modal-overlay" @click="cancelDelete">
  <div class="modal-content delete-modal" @click.stop>
    <div class="modal-header">
      <h2>Delete Course</h2>
      <button class="modal-close" @click="cancelDelete">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M15 5L5 15M5 5L15 15" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
      </button>
    </div>
    
    <div class="modal-body">
      <div class="warning-icon">
        <svg width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="24" cy="24" r="20" stroke="#dc3545" stroke-width="2"/>
          <path d="M24 16V26M24 30V32" stroke="#dc3545" stroke-width="2" stroke-linecap="round"/>
        </svg>
      </div>
      <p class="delete-message">
        Are you sure you want to delete <strong>{{ courseToDelete?.course_name }}</strong>?
      </p>
      <p class="delete-warning">This action cannot be undone.</p>
    </div>

    <div class="modal-actions delete-actions">
      <button type="button" class="btn btn-secondary" @click="cancelDelete">
        Cancel
      </button>
      <button type="button" class="btn btn-danger" @click="confirmDeleteCourse">
        Delete Course
      </button>
    </div>
  </div>
</div>

    <!-- Loading State -->
    <div v-if="isLoading && courses.length === 0" class="loading-state">
      <div class="loading-spinner"></div>
      <p>Loading courses...</p>
    </div>

    <!-- Empty State -->
    <div v-else-if="courses.length === 0" class="empty-state">
      <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect x="4" y="8" width="56" height="48" rx="4" stroke="var(--gray)" stroke-width="2"/>
        <path d="M24 24H40M24 32H40M24 40H32" stroke="var(--gray)" stroke-width="2" stroke-linecap="round"/>
      </svg>
      <h3>No courses found</h3>
      <p>Create your first course to get started</p>
      <button class="btn btn-primary" @click="showCreateModal = true">
        Create Course
      </button>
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
      <h3>No courses found</h3>
      <p>No courses match your search for "{{ searchQuery }}"</p>
      <button class="btn btn-secondary" @click="clearSearch">
        Clear search
      </button>
    </div>

    <!-- Success Message -->
    <div v-if="showSuccessMessage" class="success-message">
      Course created successfully!
    </div>

    <!-- Error Message -->
    <div v-if="errorMessage" class="error-message">
      {{ errorMessage }}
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
          <div class="course-meta">
            <div class="meta-item">
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M8 8C9.10457 8 10 7.10457 10 6C10 4.89543 9.10457 4 8 4C6.89543 4 6 4.89543 6 6C6 7.10457 6.89543 8 8 8Z" stroke="currentColor" stroke-width="1.5"/>
                <path d="M4 14V12.6667C4 11.9594 4.28095 11.2811 4.78105 10.781C5.28115 10.281 5.95942 10 6.66667 10H9.33333C10.0406 10 10.7189 10.281 11.219 10.781C11.719 11.2811 12 11.9594 12 12.6667V14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
              {{ course.teacher_name }}
            </div>
            <div class="meta-item">
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="2" y="2" width="12" height="12" rx="1" stroke="currentColor" stroke-width="1.5"/>
                <path d="M2 6H14M6 2V6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
              Starts: {{ formatDate(course.start_time) }}
            </div>
            <div class="meta-item">
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="2" y="2" width="12" height="12" rx="1" stroke="currentColor" stroke-width="1.5"/>
                <path d="M2 6H14M6 2V6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
              Ends: {{ formatDate(course.end_time) }}
            </div>
          </div>
          <div class="course-actions">
            <button class="btn btn-secondary btn-sm" @click="openEditModal(course)">Edit</button>
<button class="btn btn-danger btn-sm" @click="openDeleteModal(course)">Delete</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from "../../stores/auth";

const authStore = useAuthStore()
const showCreateModal = ref(false)
const isLoading = ref(false)
const showSuccessMessage = ref(false)
const errorMessage = ref('')

// Search state
const searchQuery = ref('')
const allCourses = ref([])

// Filter state
const sortBy = ref('name') // 'name' or 'date'
const filterTeacher = ref('') // teacher name filter

// Users state
const allUsers = ref([])
const teachers = ref([])
const students = ref([])
const studentToAdd = reactive({
  new: '',
  edit: ''
})

// Add these new reactive states
const showDeleteModal = ref(false)
const courseToDelete = ref(null)
const showEditModal = ref(false)
const editingCourse = reactive({
  class_id: '',
  class_name: '',
  class_info: '',
  class_picture_key: '',
  teacher_id: '',
  teacher_name: '',
  start_time: '',
  end_time: '',
  week_duration: 1,
  selectedStudents: [],
  originalStudents: [] // Store original students to track deletions
})

const courses = ref([])

const newCourse = reactive({
  class_name: '',
  class_info: '',
  class_picture_key: '',
  teacher_id: '',
  teacher_name: '',
  start_time: '',
  end_time: '',
  week_duration: 1,
  selectedStudents: []
})

// Fetch courses and users when component mounts
onMounted(() => {
  fetchCourses()
  fetchUsers()
})

// Fetch all users
const fetchUsers = async () => {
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
      teachers.value = allUsers.value.filter(user => user.role === 'teacher')
      students.value = allUsers.value.filter(user => user.role === 'student')
      console.log('Users loaded:', { teachers: teachers.value.length, students: students.value.length })
    } else {
      throw new Error('Failed to fetch users: ' + response.data.message)
    }
  } catch (error) {
    console.error('Error fetching users:', error)
    errorMessage.value = 'Failed to load users. Some features may be limited.'
    setTimeout(() => {
      errorMessage.value = ''
    }, 5000)
  }
}

// Update teacher name when teacher is selected
const updateTeacherName = (formType) => {
  const form = formType === 'new' ? newCourse : editingCourse
  const selectedTeacher = teachers.value.find(t => t.user_id === form.teacher_id)
  if (selectedTeacher) {
    form.teacher_name = selectedTeacher.user_name
  }
}

// Get student name by ID
const getStudentName = (studentId) => {
  const student = students.value.find(s => s.user_id === studentId)
  return student ? student.user_name : studentId
}

// Get available students (not yet selected)
const availableStudents = (formType) => {
  const form = formType === 'new' ? newCourse : editingCourse
  return students.value.filter(s => !form.selectedStudents.includes(s.user_id))
}

// Add student to selection
const addStudent = (formType) => {
  const form = formType === 'new' ? newCourse : editingCourse
  const studentId = studentToAdd[formType]
  
  if (studentId && !form.selectedStudents.includes(studentId)) {
    form.selectedStudents.push(studentId)
  }
  
  // Reset the select dropdown
  studentToAdd[formType] = ''
}

// Remove student from selection
const removeStudent = (formType, studentId) => {
  const form = formType === 'new' ? newCourse : editingCourse
  form.selectedStudents = form.selectedStudents.filter(id => id !== studentId)
}

const createCourse = async () => {
  isLoading.value = true
  errorMessage.value = ''
  
  try {
    const token = authStore.token
    
    if (!token) {
      throw new Error('No authentication token found. Please log in again.')
    }

    // Format date to YYYY-MM-DD
    const formatDate = (dateTimeString) => {
      if (!dateTimeString) return ''
      const date = new Date(dateTimeString)
      const year = date.getFullYear()
      const month = String(date.getMonth() + 1).padStart(2, '0')
      const day = String(date.getDate()).padStart(2, '0')
      
      return `${year}-${month}-${day}`
    }

    const response = await axios.post("/api/insert_course", {
      course_id: "",
      course_name: newCourse.class_name,
      teacher_id: newCourse.teacher_id,
      teacher_name: newCourse.teacher_name,
      course_info: newCourse.class_info,
      start_time: formatDate(newCourse.start_time),
      week: String(newCourse.week_duration)
    }, {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    const createdClassId = response.data.class_id || response.data.course_id
    
    // Add students to the class if any are selected
    if (newCourse.selectedStudents.length > 0 && createdClassId) {
      await addStudentsToClass(createdClassId, newCourse.selectedStudents)
    }
    
    resetForm()
    showCreateModal.value = false
    showSuccessMessage.value = true
    
    // Refresh the courses list after creating a new one
    await fetchCourses()
    
    setTimeout(() => {
      showSuccessMessage.value = false
    }, 3000)

    console.log('Course created successfully:', response.data)
    
  } catch (error) {
    console.error('Error creating course:', error)
    
    if (error.response) {
      switch (error.response.status) {
        case 401:
          errorMessage.value = 'Authentication failed. Please log in again.'
          break
        case 403:
          errorMessage.value = 'Access forbidden. You do not have permission to create courses.'
          break
        case 404:
          errorMessage.value = 'API endpoint not found. Please check the URL.'
          break
        case 422:
          errorMessage.value = 'Validation error. Please check your input data.'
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
      errorMessage.value = error.message || 'Failed to create course. Please try again.'
    }
    
    setTimeout(() => {
      errorMessage.value = ''
    }, 5000)
  } finally {
    isLoading.value = false
  }
}

const fetchCourses = async () => {
  isLoading.value = true
  try {
    const token = authStore.token
    
    if (!token) {
      throw new Error('No authentication token found. Please log in again.')
    }

    const response = await axios.post('/api/get_all_courses', 
      {}, // Empty object as request body for POST request
      {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      }
    )
    
    if (response.data.code === "20000") {
      allCourses.value = response.data.courses
      applyFilters() // Apply filters after loading
      console.log('Courses loaded:', courses.value)
    } else {
      throw new Error('Failed to fetch courses: ' + response.data.message)
    }
  } catch (error) {
    console.error('Error fetching courses:', error)
    
    if (error.response) {
      switch (error.response.status) {
        case 401:
          errorMessage.value = 'Authentication failed. Please log in again.'
          break
        case 403:
          errorMessage.value = 'Access forbidden. You do not have permission to view courses.'
          break
        case 404:
          errorMessage.value = 'API endpoint not found. Please check the URL.'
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

// Apply filters and sorting
const applyFilters = () => {
  let filteredCourses = [...allCourses.value]
  
  // Apply search filter
  const query = searchQuery.value.toLowerCase().trim()
  if (query) {
    filteredCourses = filteredCourses.filter(course => {
      const courseName = course.course_name?.toLowerCase() || ''
      const courseInfo = course.course_info?.toLowerCase() || ''
      const teacherId = course.teacher_id?.toLowerCase() || ''
      const teacherName = course.teacher_name?.toLowerCase() || ''
      const startTime = course.start_time?.toLowerCase() || ''
      const endTime = course.end_time?.toLowerCase() || ''
      const courseId = course.course_id?.toLowerCase() || ''
      
      return courseName.includes(query) ||
             courseInfo.includes(query) ||
             teacherId.includes(query) ||
             teacherName.includes(query) ||
             startTime.includes(query) ||
             endTime.includes(query) ||
             courseId.includes(query)
    })
  }
  
  // Apply teacher filter
  if (filterTeacher.value) {
    filteredCourses = filteredCourses.filter(course => 
      course.teacher_name === filterTeacher.value
    )
  }
  
  // Apply sorting
  if (sortBy.value === 'name') {
    filteredCourses.sort((a, b) => {
      const nameA = a.course_name?.toLowerCase() || ''
      const nameB = b.course_name?.toLowerCase() || ''
      return nameA.localeCompare(nameB)
    })
  } else if (sortBy.value === 'date') {
    filteredCourses.sort((a, b) => {
      const dateA = new Date(a.start_time || 0)
      const dateB = new Date(b.start_time || 0)
      return dateA - dateB
    })
  }
  
  courses.value = filteredCourses
}

// Search handler
const handleSearch = () => {
  applyFilters()
}

// Clear search
const clearSearch = () => {
  searchQuery.value = ''
  applyFilters()
}

// Open delete confirmation modal
const openDeleteModal = (course) => {
  courseToDelete.value = course
  showDeleteModal.value = true
}

// Confirm and delete course
const confirmDeleteCourse = async () => {
  if (!courseToDelete.value) return
  
  try {
    const token = authStore.token
    await axios.post('/api/delete_course_by_id', 
      {
        course_id: courseToDelete.value.course_id
      },
      {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      }
    )
    
    // Remove course from local state
    courses.value = courses.value.filter(course => course.course_id !== courseToDelete.value.course_id)
    showSuccessMessage.value = true
    showDeleteModal.value = false
    courseToDelete.value = null
    
    setTimeout(() => {
      showSuccessMessage.value = false
    }, 3000)
  } catch (error) {
    console.error('Error deleting course:', error)
    errorMessage.value = 'Failed to delete course. Please try again.'
    setTimeout(() => {
      errorMessage.value = ''
    }, 5000)
  }
}

// Cancel delete
const cancelDelete = () => {
  showDeleteModal.value = false
  courseToDelete.value = null
}

// Fetch enrolled students for a specific course
const fetchCourseStudents = async (courseId) => {
  try {
    const token = authStore.token
    
    if (!token) {
      throw new Error('No authentication token found.')
    }

    const response = await axios.post('/api/get_select_course_group_by_course_id', 
      {
        course_id: courseId
      }, 
      {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      }
    )

    if (response.data.code === "20000") {
      console.log("Fetched students for course:", courseId, response.data)
      // Extract user_ids from the user_list
      return response.data.user_list.map(user => user.user_id)
    } else {
      console.error('Failed to fetch course students:', response.data)
      return []
    }
  } catch (error) {
    console.error('Error fetching course students:', error)
    return []
  }
}

// Add students to class
const addStudentsToClass = async (courseId, studentIds) => {
  try {
    const token = authStore.token
    
    if (!token) {
      throw new Error('No authentication token found.')
    }

    const response = await axios.post('/api/insert_many_stu_to_course', {
      course_id: courseId,
      user_id_list: studentIds
    }, {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    console.log('Students added to course successfully:', response.data)
  } catch (error) {
    console.error('Error adding students to course:', error)
    // Don't throw error, just log it so course creation/update still succeeds
  }
}

// Remove student from course
const removeStudentFromCourse = async (courseId, userId) => {
  try {
    const token = authStore.token
    
    if (!token) {
      throw new Error('No authentication token found.')
    }

    const response = await axios.post('/api/delete_select_course_by_user_id', {
      course_id: courseId,
      user_id: userId
    }, {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    console.log('Student removed from course successfully:', response.data)
  } catch (error) {
    console.error('Error removing student from course:', error)
    // Don't throw error, just log it so course update still succeeds
  }
}

// Open edit modal with course data
const openEditModal = async (course) => {
  editingCourse.class_id = course.course_id
  editingCourse.class_name = course.course_name
  editingCourse.class_info = course.course_info
  editingCourse.class_picture_key = course.class_picture_key || ''
  editingCourse.teacher_id = course.teacher_id
  editingCourse.teacher_name = course.teacher_name
  editingCourse.selectedStudents = []
  
  // Format dates for datetime-local input
  editingCourse.start_time = course.start_time ? formatDateTimeForInput(course.start_time) : ''
  editingCourse.end_time = course.end_time ? formatDateTimeForInput(course.end_time) : ''
  
  // Calculate week_duration from start_time and end_time
  if (course.start_time && course.end_time) {
    const startDate = new Date(course.start_time)
    const endDate = new Date(course.end_time)
    const diffTime = Math.abs(endDate - startDate)
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24))
    editingCourse.week_duration = Math.round(diffDays / 7)
  } else {
    editingCourse.week_duration = 1
  }
  
  showEditModal.value = true
  
  // Fetch enrolled students for this course
  try {
    console.log("course id", course.course_id)
    const enrolledStudentIds = await fetchCourseStudents(course.course_id)
    editingCourse.selectedStudents = enrolledStudentIds
    editingCourse.originalStudents = [...enrolledStudentIds] // Store original students
    console.log('Loaded enrolled students for course:', course.course_name, 'Students:', enrolledStudentIds.length)
  } catch (error) {
    console.error('Error loading enrolled students:', error)
    errorMessage.value = 'Unable to load enrolled students.'
    setTimeout(() => {
      errorMessage.value = ''
    }, 3000)
  }
}

// Update course
const updateCourse = async () => {
  isLoading.value = true
  errorMessage.value = ''
  
  try {
    const token = authStore.token
    
    if (!token) {
      throw new Error('No authentication token found. Please log in again.')
    }

    // Format date to YYYY-MM-DD
    const formatDate = (dateTimeString) => {
      if (!dateTimeString) return ''
      const date = new Date(dateTimeString)
      const year = date.getFullYear()
      const month = String(date.getMonth() + 1).padStart(2, '0')
      const day = String(date.getDate()).padStart(2, '0')
      
      return `${year}-${month}-${day}`
    }

    const response = await axios.post("/api/update_course_by_course_id", {
      course_id: editingCourse.class_id,
      course_name: editingCourse.class_name,
      teacher_id: editingCourse.teacher_id,
      teacher_name: editingCourse.teacher_name,
      course_info: editingCourse.class_info,
      start_time: formatDate(editingCourse.start_time),
      week: String(editingCourse.week_duration)
    }, {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    // Find students that were removed (in original but not in current)
    const removedStudents = editingCourse.originalStudents.filter(
      studentId => !editingCourse.selectedStudents.includes(studentId)
    )

    // Find students that were added (in current but not in original)
    const addedStudents = editingCourse.selectedStudents.filter(
      studentId => !editingCourse.originalStudents.includes(studentId)
    )

    // Remove students that were deleted from the course
    if (removedStudents.length > 0) {
      console.log('Removing students from course:', removedStudents)
      for (const studentId of removedStudents) {
        await removeStudentFromCourse(editingCourse.class_id, studentId)
      }
    }

    // Add new students to the course
    if (addedStudents.length > 0) {
      console.log('Adding students to course:', addedStudents)
      await addStudentsToClass(editingCourse.class_id, addedStudents)
    }
    
    showEditModal.value = false
    showSuccessMessage.value = true
    
    // Refresh the courses list after updating
    await fetchCourses()
    
    setTimeout(() => {
      showSuccessMessage.value = false
    }, 3000)

    console.log('Course updated successfully:', response.data)
    
  } catch (error) {
    console.error('Error updating course:', error)
    
    if (error.response) {
      switch (error.response.status) {
        case 401:
          errorMessage.value = 'Authentication failed. Please log in again.'
          break
        case 403:
          errorMessage.value = 'Access forbidden. You do not have permission to update courses.'
          break
        case 404:
          errorMessage.value = 'API endpoint not found. Please check the URL.'
          break
        case 422:
          errorMessage.value = 'Validation error. Please check your input data.'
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
      errorMessage.value = error.message || 'Failed to update course. Please try again.'
    }
    
    setTimeout(() => {
      errorMessage.value = ''
    }, 5000)
  } finally {
    isLoading.value = false
  }
}

// Helper function to format date for input
const formatDateTimeForInput = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  const hours = String(date.getHours()).padStart(2, '0')
  const minutes = String(date.getMinutes()).padStart(2, '0')
  
  return `${year}-${month}-${day}T${hours}:${minutes}`
}

const resetForm = () => {
  newCourse.class_name = ''
  newCourse.class_info = ''
  newCourse.class_picture_key = ''
  newCourse.teacher_id = ''
  newCourse.teacher_name = ''
  newCourse.start_time = ''
  newCourse.end_time = ''
  newCourse.week_duration = 1
  newCourse.selectedStudents = []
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
  
  // Simple hash function to get consistent colors for same courseId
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
</script>

<style scoped>
/* Add these new styles */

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

.filter-group {
  display: flex;
  gap: 12px;
  align-items: center;
}

.filter-select {
  padding: 10px 36px 10px 12px;
  border: 2px solid var(--gray);
  border-radius: 8px;
  font-size: 14px;
  background-color: white;
  background-image: url("data:image/svg+xml,%3Csvg width='12' height='8' viewBox='0 0 12 8' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M1 1L6 6L11 1' stroke='%236B7280' stroke-width='2' stroke-linecap='round'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 12px center;
  cursor: pointer;
  transition: all 0.3s ease;
  appearance: none;
  font-weight: 500;
  color: var(--text-dark);
}

.filter-select:hover {
  border-color: var(--primary-blue);
}

.filter-select:focus {
  outline: none;
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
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

.course-image {
  width: 60px;
  height: 60px;
  border-radius: 8px;
  overflow: hidden;
  position: absolute;
  left: 16px;
  top: 16px;
}

.course-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.course-icon {
  position: absolute;
  left: 16px;
  top: 16px;
}

.course-header {
  position: relative;
  height: 120px;
  display: flex;
  align-items: flex-start;
  justify-content: flex-end;
  padding: 16px;
}

.course-description {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  margin-bottom: 16px;
  min-height: 40px;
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

.btn-danger {
  background: var(--danger);
  color: white;
}

.btn-danger:hover {
  background: #dc3545;
}
.admin-courses {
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
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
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

.modal-form {
  padding: 24px;
}

.form-group {
  margin-bottom: 20px;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

label {
  display: block;
  font-size: 14px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 8px;
}

input, textarea, select {
  width: 100%;
  padding: 12px;
  border: 2px solid var(--gray);
  border-radius: 8px;
  font-size: 14px;
  transition: all 0.3s ease;
  box-sizing: border-box;
  font-family: inherit;
}

input:focus, textarea:focus, select:focus {
  outline: none;
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

textarea {
  resize: vertical;
  min-height: 80px;
}

.select-input {
  cursor: pointer;
  background-color: white;
  background-image: url("data:image/svg+xml,%3Csvg width='12' height='8' viewBox='0 0 12 8' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M1 1L6 6L11 1' stroke='%236B7280' stroke-width='2' stroke-linecap='round'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 12px center;
  padding-right: 36px;
  appearance: none;
}

.multi-select-wrapper {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.selected-students {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  padding: 8px;
  background: #F3F4F6;
  border-radius: 8px;
  min-height: 40px;
}

.student-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 10px;
  background: var(--primary-blue);
  color: white;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 500;
}

.remove-student {
  background: none;
  border: none;
  cursor: pointer;
  color: white;
  padding: 2px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 3px;
  transition: all 0.2s ease;
}

.remove-student:hover {
  background: rgba(255, 255, 255, 0.2);
}

.modal-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  margin-top: 24px;
  padding-top: 20px;
  border-top: 1px solid var(--gray);
}

/* Message Styles */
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

.success-message {
  background: #D4EDDA;
  color: var(--success);
  padding: 12px 16px;
  border-radius: 8px;
  margin-bottom: 20px;
  border: 1px solid #C3E6CB;
  font-weight: 500;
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
  height: 120px;
  display: flex;
  align-items: flex-start;
  justify-content: flex-end;
  padding: 16px;
}

.course-badge {
  padding: 6px 12px;
  background: white;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  color: var(--primary-blue);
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

.course-content p {
  font-size: 14px;
  color: var(--text-light);
  margin-bottom: 16px;
}

.course-stats {
  display: flex;
  gap: 16px;
  margin-bottom: 16px;
  font-size: 13px;
  color: var(--text-light);
}

.course-actions {
  display: flex;
  gap: 12px;
}

.btn-sm {
  padding: 8px 16px;
  font-size: 13px;
}

.delete-modal {
  max-width: 500px;
}

.modal-body {
  padding: 32px 24px;
  text-align: center;
}

.warning-icon {
  display: flex;
  justify-content: center;
  margin-bottom: 20px;
}

.delete-message {
  font-size: 17px;
  color: var(--text-dark);
  margin-bottom: 12px;
  line-height: 1.5;
}

.delete-message strong {
  color: var(--danger);
  font-weight: 600;
}

.delete-warning {
  font-size: 14px;
  color: var(--text-light);
}

.delete-actions {
  justify-content: space-between !important;
  padding: 20px 24px;
  margin-top: 0;
}

.delete-actions .btn {
  min-width: 140px;
  padding: 10px 24px;
  font-weight: 600;
}

/* Responsive Design */
@media (max-width: 768px) {
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .modal-content {
    margin: 20px;
    width: calc(100% - 40px);
  }
  
  .modal-actions {
    flex-direction: column;
  }

  .header-actions {
    width: 100%;
  }

  .search-container {
    min-width: 100%;
    max-width: 100%;
  }

  .filter-group {
    width: 100%;
    flex-wrap: wrap;
  }

  .filter-select {
    flex: 1;
    min-width: 150px;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }
}
</style>