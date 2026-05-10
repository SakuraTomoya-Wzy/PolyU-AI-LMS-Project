<template>
  <div class="student-activities">
    <div class="page-header">
      <div>
        <h1>My Activities</h1>
        <p>View and complete all assigned learning activities</p>
      </div>
      <div class="filter-tabs">
        <button class="tab-btn" :class="{ active: activeTab === 'all' }" @click="activeTab = 'all'">All</button>
        <button class="tab-btn" :class="{ active: activeTab === 'pending' }" @click="activeTab = 'pending'">Pending</button>
        <button class="tab-btn" :class="{ active: activeTab === 'completed' }" @click="activeTab = 'completed'">Completed</button>
      </div>
    </div>

    <div class="activities-grid">
      <div class="activity-card" v-for="activity in filteredActivities" :key="activity.id">
        <div class="activity-status" :class="activity.status">
          {{ activity.status === 'completed' ? '✓ Completed' : '⏳ Pending' }}
        </div>
        <div class="activity-type-badge" :style="{ background: activity.color }">
          {{ activity.type }}
        </div>
        <h3>{{ activity.title }}</h3>
        <p>{{ activity.description }}</p>
        <div class="activity-info">
          <div class="info-item">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
              <circle cx="8" cy="8" r="7" stroke="currentColor" stroke-width="1.5"/>
              <path d="M8 4V8L11 10" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
            </svg>
            <span>{{ activity.duration }}</span>
          </div>
          <div class="info-item">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M8 1L9.5 5.5L14 6L10.5 9L11.5 14L8 11.5L4.5 14L5.5 9L2 6L6.5 5.5L8 1Z" stroke="currentColor" stroke-width="1.5"/>
            </svg>
            <span>{{ activity.points }} pts</span>
          </div>
        </div>
        <div class="activity-deadline" v-if="activity.status === 'pending'">
          Due: {{ activity.deadline }}
        </div>
        <div class="activity-score" v-else>
          Score: <strong>{{ activity.score }}%</strong>
        </div>
        <button class="btn btn-primary btn-full" v-if="activity.status === 'pending'">
          Start Activity
        </button>
        <button class="btn btn-secondary btn-full" v-else>
          View Results
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

const activeTab = ref('all')

const activities = ref([
  { id: 1, title: 'Introduction to Vue 3 Quiz', description: 'Test your knowledge on Vue 3 basics', type: 'Quiz', status: 'pending', duration: '15 min', points: 150, deadline: 'Tomorrow at 5:00 PM', color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)' },
  { id: 2, title: 'Weekly Check-in Poll', description: 'Share your feedback', type: 'Poll', status: 'pending', duration: '2 min', points: 50, deadline: 'Today at 11:59 PM', color: 'linear-gradient(135deg, #28A745, #34CE57)' },
  { id: 3, title: 'JavaScript Concepts', description: 'Share words about JavaScript', type: 'Word Cloud', status: 'pending', duration: '5 min', points: 75, deadline: 'Dec 25', color: 'linear-gradient(135deg, #9C27B0, #BA68C8)' },
  { id: 4, title: 'React Basics Quiz', description: 'Components, props, and state', type: 'Quiz', status: 'completed', duration: '20 min', points: 200, score: 92, color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)' },
  { id: 5, title: 'CSS Flexbox Challenge', description: 'Layout challenge', type: 'Quiz', status: 'completed', duration: '10 min', points: 100, score: 88, color: 'linear-gradient(135deg, #28A745, #34CE57)' },
  { id: 6, title: 'Course Feedback', description: 'Help us improve', type: 'Short Answer', status: 'completed', duration: '5 min', points: 50, score: 100, color: 'linear-gradient(135deg, #FFC107, #FFD54F)' },
])

const filteredActivities = computed(() => {
  if (activeTab.value === 'all') return activities.value
  return activities.value.filter(a => a.status === activeTab.value)
})
</script>

<style scoped>
.student-activities {
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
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
  margin-bottom: 20px;
}

.filter-tabs {
  display: flex;
  gap: 12px;
}

.tab-btn {
  padding: 10px 24px;
  border: 2px solid var(--gray);
  background: white;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  color: var(--text-dark);
  cursor: pointer;
  transition: all 0.3s ease;
}

.tab-btn.active {
  background: var(--primary-blue);
  border-color: var(--primary-blue);
  color: white;
}

.activities-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 24px;
}

.activity-card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 2px 8px var(--shadow);
  transition: all 0.3s ease;
  animation: fadeIn 0.5s ease;
  position: relative;
}

.activity-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px var(--shadow-md);
}

.activity-status {
  position: absolute;
  top: 16px;
  right: 16px;
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 600;
}

.activity-status.pending {
  background: #FFF3CD;
  color: #856404;
}

.activity-status.completed {
  background: #D4EDDA;
  color: var(--success);
}

.activity-type-badge {
  display: inline-block;
  padding: 6px 12px;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 600;
  color: white;
  margin-bottom: 16px;
}

.activity-card h3 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.activity-card p {
  font-size: 14px;
  color: var(--text-light);
  margin-bottom: 16px;
  line-height: 1.5;
}

.activity-info {
  display: flex;
  gap: 20px;
  margin-bottom: 12px;
  padding: 12px 0;
  border-top: 1px solid var(--gray);
  border-bottom: 1px solid var(--gray);
}

.info-item {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: var(--text-light);
}

.activity-deadline {
  font-size: 13px;
  color: var(--text-dark);
  font-weight: 500;
  margin-bottom: 16px;
}

.activity-score {
  font-size: 13px;
  color: var(--text-light);
  margin-bottom: 16px;
}

.activity-score strong {
  color: var(--success);
  font-size: 16px;
}

.btn-full {
  width: 100%;
  justify-content: center;
}

@media (max-width: 768px) {
  .activities-grid {
    grid-template-columns: 1fr;
  }

  .filter-tabs {
    flex-wrap: wrap;
  }
}
</style>

