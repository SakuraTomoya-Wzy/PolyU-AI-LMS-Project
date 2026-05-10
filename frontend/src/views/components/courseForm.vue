<template>
  <div class="course-form-page">
    <div class="page-header">
      <div>
        <h1>{{ isEditing ? 'Edit Course' : 'Create New Course' }}</h1>
        <p>{{ isEditing ? 'Modify course details' : 'Add a new course to the system' }}</p>
      </div>
    </div>

    <div class="content-card">
      <form @submit.prevent="saveCourse" class="course-form">
        <div class="form-group">
          <label for="courseName">Course Name *</label>
          <input 
            type="text" 
            id="courseName" 
            v-model="courseData.name" 
            required 
            placeholder="Enter course name"
          />
        </div>

        <div class="form-group">
          <label for="courseDescription">Description</label>
          <textarea 
            id="courseDescription" 
            v-model="courseData.description" 
            rows="4" 
            placeholder="Enter course description"
          ></textarea>
        </div>

        <div class="form-group">
          <label for="courseStatus">Status</label>
          <select id="courseStatus" v-model="courseData.status">
            <option value="active">Active</option>
            <option value="draft">Draft</option>
          </select>
        </div>

        <div class="form-actions">
          <button type="button" class="btn btn-outline" @click="cancel">Cancel</button>
          <button type="submit" class="btn btn-primary">{{ isEditing ? 'Update Course' : 'Create Course' }}</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
// 添加axios导入
import axios from 'axios'

// 假设从路由参数判断是否为编辑模式
const route = useRoute()
const router = useRouter()

// 检查是否为编辑模式
const isEditing = computed(() => !!route.params.id)

// 表单数据
const courseData = ref({
  name: '',
  description: '',
  status: 'draft'
})

// 如果是编辑模式，获取课程详情
onMounted(async () => {
  if (isEditing.value) {
    try {
      // 使用axios获取特定课程信息
      const response = await axios.post(`/api/class/get_all_classes`, {}, {
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
      });
      
      if (response.data.code === "20000") {
        const allCourses = response.data.data;
        const course = allCourses.find(c => c.id == route.params.id);
        courseData.value = {
          name: course.name,
          description: course.description,
          status: course.status || 'draft'
        };
      }
    } catch (error) {
      console.error('Error fetching course:', error);
    }
  }
});

// 保存课程
const saveCourse = async () => {
  try {
    if (isEditing.value) {
      // 更新现有课程
      const response = await axios.post('/api/class/update_class', {
        class_id: route.params.id,
        ...courseData.value
      }, {
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
      });
      
      if (response.data.code === "20000") {
        console.log('Course updated successfully');
      }
    } else {
      // 创建新课程
      const response = await axios.post('/api/class/add_class', courseData.value, {
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
      });
      
      if (response.data.code === "20000") {
        console.log('Course created successfully');
      }
    }
    
    // 保存后跳转回课程列表
    router.push('/dashboard/courseList');
  } catch (error) {
    console.error('Error saving course:', error);
  }
};

// 取消操作
const cancel = () => {
  router.push('/dashboard/courseList');
};
</script>

<style scoped>
.course-form-page {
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

.course-form {
  max-width: 600px;
}

.form-group {
  margin-bottom: 24px;
}

.form-group label {
  display: block;
  font-weight: 500;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 12px 16px;
  border: 1px solid var(--border-color);
  border-radius: 8px;
  font-size: 16px;
  transition: border-color 0.3s ease;
  box-sizing: border-box;
}

.form-group input:focus,
.form-group textarea:focus,
.form-group select:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px var(--primary-light);
}

.form-actions {
  display: flex;
  gap: 16px;
  justify-content: flex-end;
  margin-top: 32px;
}

@media (max-width: 768px) {
  .content-card {
    padding: 20px;
  }
  
  .form-actions {
    flex-direction: column;
  }
  
  .form-actions .btn {
    width: 100%;
  }
}
</style>