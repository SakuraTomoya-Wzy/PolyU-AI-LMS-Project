<template>
  <div class="courseList-page">
    <div class="page-header">
      <div>
        <h1>Course List</h1>
        <p>All courses are listed here</p>
      </div>
      <!-- 添加点击事件处理 -->
      <button class="btn btn-primary" @click="createCourse">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M10 4V16M4 10H16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
        Create Course
      </button>
    </div>

    <!-- Delete:<div class="content-card">
      <div class="empty-state">
        <div class="empty-icon">
          <svg width="80" height="80" viewBox="0 0 80 80" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M15 10C12.2386 10 10 12.2386 10 15V65C10 67.7614 12.2386 70 15 70H65C67.7614 70 70 67.7614 70 65V15C70 12.2386 67.7614 10 65 10H15Z" stroke="var(--success)" stroke-width="3"/>
            <path d="M20 20H60M20 30H60M20 40H50" stroke="var(--success)" stroke-width="3" stroke-linecap="round"/>
            <circle cx="60" cy="60" r="10" stroke="var(--success)" stroke-width="3"/>
            <path d="M60 55V60L63 63" stroke="var(--success)" stroke-width="3" stroke-linecap="round"/>
          </svg>
        </div>
        <h2>Build Your First Quiz</h2>
        <p>Quizzes allow you to assess student understanding with graded questions. Add multiple question types, set time limits, and provide instant feedback.</p>
        <button class="btn btn-primary">Create Quiz</button>
      </div>
    </div> -->

    <!-- 添加课程列表 -->
    <div class="content-card">
      <div class="course-list">
        <div class="course-item" v-for="course in courses" :key="course.id">
          <div class="course-header">
            <div class="course-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M15 10C12.2386 10 10 12.2386 10 15V65C10 67.7614 12.2386 70 15 70H65C67.7614 70 70 67.7614 70 65V15C70 12.2386 67.7614 10 65 10H15Z" stroke="currentColor" stroke-width="2"/>
              </svg>
            </div>
            <div class="course-info">
              <h3>{{ course.name }}</h3>
              <p>{{ course.description }}</p>
            </div>
            <div class="course-actions">
              <!-- 添加编辑课程的点击事件 -->
              <button class="btn btn-outline" @click="editCourse(course.id)">Edit</button>
              <button class="btn btn-danger">Delete</button>
            </div>
          </div>
          <div class="course-details">
            <div class="detail-item">
              <span class="label">Students:</span>
              <span>{{ course.students }} enrolled</span>
            </div>
            <div class="detail-item">
              <span class="label">Quizzes:</span>
              <span>{{ course.quizzes }} quizzes</span>
            </div>
            <div class="detail-item">
              <span class="label">Status:</span>
              <span class="status" :class="course.status">{{ course.status }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
// 添加路由相关导入
import { useRouter } from 'vue-router'
// 添加axios导入
import axios from 'axios'

// 添加路由实例
const router = useRouter()

const courses = ref([])

// 获取课程列表数据
const fetchCourses = async () => {
  try {
    const response = await axios.post('/api/class/get_all_classes', {}, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}` // 假设token存储在localStorage中
      }
    })
    
    const result = response.data
    
    if (result.code === "20000") {
      courses.value = result.data.map(course => ({
        id: course.class_id,
        name: course.class_name,
        description: course.description || 'no description',
        students: course.student_count || 0,
        quizzes: course.quiz_count || 0,
        status: course.status || 'draft'
      }))
    } else {
      console.error('Failed to fetch courses:', result.message)
    }
  } catch (error) {
    console.error('Error fetching courses:', error)
  }
}

// 页面加载时获取数据
onMounted(() => {
  fetchCourses()
})

// 添加创建课程的方法
const createCourse = () => {
  router.push('/dashboard/course/new')
}

// 添加编辑课程的方法
const editCourse = (courseId) => {
  router.push(`/dashboard/course/${courseId}/edit`)
}
</script>

<style scoped>
.courseList-page {
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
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

.content-card {
  background: white;
  border-radius: 16px;
  padding: 30px 40px;
  box-shadow: 0 2px 8px var(--shadow);
  margin-bottom: 32px;
  animation: fadeIn 0.5s ease;
}

.course-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.course-item {
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 20px;
  transition: all 0.3s ease;
}

.course-item:hover {
  box-shadow: 0 4px 16px var(--shadow-md);
  transform: translateY(-2px);
}

.course-header {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 15px;
}

.course-icon {
  background: var(--primary-light);
  border-radius: 8px;
  padding: 10px;
  color: var(--primary);
}

.course-info h3 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 5px;
}

.course-info p {
  font-size: 14px;
  color: var(--text-light);
}

.course-actions {
  margin-left: auto;
  display: flex;
  gap: 10px;
}

.course-details {
  display: flex;
  gap: 20px;
  padding-left: 50px;
}

.detail-item {
  display: flex;
  gap: 5px;
}

.label {
  font-weight: 500;
  color: var(--text-dark);
}

.status {
  padding: 2px 8px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.status.active {
  background: var(--success-light);
  color: var(--success);
}

.status.draft {
  background: var(--warning-light);
  color: var(--warning);
}

.btn-outline {
  border: 1px solid var(--border-color);
  background: transparent;
  color: var(--text-dark);
}

.btn-danger {
  background: var(--danger-light);
  color: var(--danger);
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }

  .content-card {
    padding: 20px;
  }

  .course-header {
    flex-wrap: wrap;
  }

  .course-actions {
    width: 100%;
    margin-left: 0;
    padding-top: 10px;
  }

  .course-details {
    flex-direction: column;
    padding-left: 0;
    gap: 10px;
  }
}
</style>