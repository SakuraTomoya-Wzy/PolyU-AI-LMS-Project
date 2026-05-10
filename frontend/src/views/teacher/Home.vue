<template>
  <div class="home-page">
    <!-- Welcome Section -->
    <div class="welcome-section">
      <div class="welcome-content">
        <h1>Welcome back, {{ authStore.user?.name }}! 👋</h1>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '../../stores/auth'

const authStore = useAuthStore()

const recentActivities = ref([
  {
    id: 1,
    title: 'Introduction to Vue 3 Quiz',
    description: 'Multiple choice quiz about Vue 3 fundamentals',
    responses: 42,
    time: '2 hours ago',
    status: 'active',
    color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)'
  },
  {
    id: 2,
    title: 'Weekly Check-in Poll',
    description: 'How are students feeling about the course pace?',
    responses: 38,
    time: '5 hours ago',
    status: 'active',
    color: 'linear-gradient(135deg, #28A745, #34CE57)'
  },
  {
    id: 3,
    title: 'JavaScript Concepts Word Cloud',
    description: 'What concepts are students most interested in?',
    responses: 51,
    time: '1 day ago',
    status: 'completed',
    color: 'linear-gradient(135deg, #9C27B0, #BA68C8)'
  },
  {
    id: 4,
    title: 'Code Review Feedback',
    description: 'Short answer questions about recent project',
    responses: 29,
    time: '2 days ago',
    status: 'completed',
    color: 'linear-gradient(135deg, #FFC107, #FFD54F)'
  }
])
</script>

<style scoped>
.home-page {
  max-width: 1400px;
  margin: 0 auto;
}

.welcome-section {
  background: white;
  border-radius: 16px;
  padding: 32px;
  margin-bottom: 32px;
  display: flex;
  align-items: center;
  justify-content: space-between;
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

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 24px;
  margin-bottom: 32px;
}

.stat-card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 2px 8px var(--shadow);
  display: flex;
  align-items: center;
  gap: 16px;
  transition: all 0.3s ease;
  animation: fadeIn 0.5s ease;
}

.stat-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px var(--shadow-md);
}

.stat-icon {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.stat-details {
  flex: 1;
}

.stat-value {
  font-size: 28px;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 4px;
}

.stat-label {
  font-size: 13px;
  color: var(--text-light);
  font-weight: 500;
}

.stat-trend {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 13px;
  font-weight: 600;
  padding: 4px 8px;
  border-radius: 6px;
}

.stat-trend.positive {
  color: var(--success);
  background: #D4EDDA;
}

.stat-trend.neutral {
  color: var(--text-light);
  background: var(--gray);
}

.content-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}

.content-section {
  background: white;
  border-radius: 16px;
  padding: 28px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.section-header h2 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
}

.view-all {
  color: var(--primary-blue);
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  transition: color 0.3s ease;
}

.view-all:hover {
  color: var(--dark-blue);
}

.activities-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.activity-item {
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding: 16px;
  border-radius: 12px;
  background: var(--lighter-blue);
  transition: all 0.3s ease;
}

.activity-item:hover {
  background: var(--light-blue);
  transform: translateX(4px);
}

.activity-icon {
  width: 48px;
  height: 48px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.activity-details {
  flex: 1;
}

.activity-details h3 {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 4px;
}

.activity-details p {
  font-size: 13px;
  color: var(--text-light);
  margin-bottom: 8px;
}

.activity-meta {
  display: flex;
  gap: 16px;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 12px;
  color: var(--text-light);
}

.quick-actions {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.quick-action-card {
  padding: 20px;
  border-radius: 12px;
  background: var(--lighter-blue);
  text-decoration: none;
  transition: all 0.3s ease;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}

.quick-action-card:hover {
  background: var(--light-blue);
  transform: translateY(-4px);
  box-shadow: 0 4px 12px var(--shadow);
}

.quick-action-icon {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 12px;
}

.quick-action-card h3 {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 4px;
}

.quick-action-card p {
  font-size: 12px;
  color: var(--text-light);
}

@media (max-width: 1024px) {
  .content-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .welcome-section {
    flex-direction: column;
    text-align: center;
    gap: 20px;
  }

  .stats-grid {
    grid-template-columns: 1fr;
  }

  .quick-actions {
    grid-template-columns: 1fr;
  }
}
</style>

