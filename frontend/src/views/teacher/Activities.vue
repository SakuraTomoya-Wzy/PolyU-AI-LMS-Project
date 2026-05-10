<template>
  <div class="activities-page">
    <div class="page-header">
      <div>
        <h1>Learning Activities</h1>
        <p>Create and manage all your interactive learning activities</p>
      </div>
      <button class="btn btn-primary">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M10 4V16M4 10H16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
        Create Activity
      </button>
    </div>

    <div class="activity-types">
      <router-link to="/dashboard/polls" class="activity-type-card">
        <div class="activity-type-icon" style="background: linear-gradient(135deg, #4A90E2, #5BA8E8);">
          <svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M10 22V16M16 22V10M22 22V13" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
            <rect x="4" y="4" width="24" height="24" rx="3" stroke="white" stroke-width="2.5"/>
          </svg>
        </div>
        <h3>Polls</h3>
        <p>Quick opinion gathering with multiple choice questions</p>
        <span class="activity-count">12 active</span>
      </router-link>

      <router-link to="/dashboard/quizzes" class="activity-type-card">
        <div class="activity-type-icon" style="background: linear-gradient(135deg, #28A745, #34CE57);">
          <svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M14 24H8C6.89543 24 6 23.1046 6 22V8C6 6.89543 6.89543 6 8 6H24C25.1046 6 26 6.89543 26 8V14" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
            <path d="M10 10H22M10 15H18" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
            <circle cx="22" cy="22" r="5" stroke="white" stroke-width="2.5"/>
            <path d="M22 20V23M22 23H24.5" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
          </svg>
        </div>
        <h3>Quizzes</h3>
        <p>Test student knowledge with graded assessments</p>
        <span class="activity-count">8 active</span>
      </router-link>

      <router-link to="/dashboard/wordclouds" class="activity-type-card">
        <div class="activity-type-icon" style="background: linear-gradient(135deg, #9C27B0, #BA68C8);">
          <svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M10 16C10 14.8954 10.8954 14 12 14H22C23.1046 14 24 14.8954 24 16V22C24 23.1046 23.1046 24 22 24H10C8.89543 24 8 23.1046 8 22V10C8 8.89543 8.89543 8 10 8H16C17.1046 8 18 8.89543 18 10" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
          </svg>
        </div>
        <h3>Word Clouds</h3>
        <p>Collect and visualize ideas from students</p>
        <span class="activity-count">5 active</span>
      </router-link>

      <router-link to="/dashboard/shortanswer" class="activity-type-card">
        <div class="activity-type-icon" style="background: linear-gradient(135deg, #FFC107, #FFD54F);">
          <svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="6" y="6" width="20" height="20" rx="3" stroke="white" stroke-width="2.5"/>
            <path d="M11 11H21M11 16H21M11 21H17" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
          </svg>
        </div>
        <h3>Short Answer</h3>
        <p>Open-ended questions for detailed responses</p>
        <span class="activity-count">6 active</span>
      </router-link>
    </div>

    <div class="recent-section">
      <h2>Recent Activities</h2>
      <div class="table-container">
        <table class="activities-table">
          <thead>
            <tr>
              <th>Activity Name</th>
              <th>Type</th>
              <th>Responses</th>
              <th>Status</th>
              <th>Created</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="activity in activities" :key="activity.id">
              <td>
                <div class="activity-name">
                  <div class="activity-avatar" :style="{ background: activity.color }"></div>
                  {{ activity.name }}
                </div>
              </td>
              <td><span class="badge badge-primary">{{ activity.type }}</span></td>
              <td>{{ activity.responses }}</td>
              <td><span class="badge" :class="'badge-' + activity.status">{{ activity.status }}</span></td>
              <td>{{ activity.created }}</td>
              <td>
                <div class="action-buttons">
                  <button class="action-btn">
                    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M8 3C4.5 3 2 8 2 8C2 8 4.5 13 8 13C11.5 13 14 8 14 8C14 8 11.5 3 8 3Z" stroke="currentColor" stroke-width="1.5"/>
                      <circle cx="8" cy="8" r="2" stroke="currentColor" stroke-width="1.5"/>
                    </svg>
                  </button>
                  <button class="action-btn">
                    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M11.3333 2.00004L14 4.66671M2 14.6667L4.66667 14L13.3333 5.33337C13.7015 4.96518 13.7015 4.36823 13.3333 4.00004L12 2.66671C11.6318 2.29852 11.0349 2.29852 10.6667 2.66671L2 11.3334V14.6667Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                    </svg>
                  </button>
                  <button class="action-btn delete">
                    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M3 4H13M12 4V13C12 13.5523 11.5523 14 11 14H5C4.44772 14 4 13.5523 4 13V4M6 4V3C6 2.44772 6.44772 2 7 2H9C9.55228 2 10 2.44772 10 3V4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                    </svg>
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const activities = ref([
  { id: 1, name: 'Introduction to Vue 3 Quiz', type: 'Quiz', responses: 42, status: 'active', created: '2 hours ago', color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)' },
  { id: 2, name: 'Weekly Check-in Poll', type: 'Poll', responses: 38, status: 'active', created: '5 hours ago', color: 'linear-gradient(135deg, #28A745, #34CE57)' },
  { id: 3, name: 'JavaScript Concepts', type: 'Word Cloud', responses: 51, status: 'completed', created: '1 day ago', color: 'linear-gradient(135deg, #9C27B0, #BA68C8)' },
  { id: 4, name: 'Code Review Feedback', type: 'Short Answer', responses: 29, status: 'completed', created: '2 days ago', color: 'linear-gradient(135deg, #FFC107, #FFD54F)' },
  { id: 5, name: 'React vs Vue Poll', type: 'Poll', responses: 45, status: 'active', created: '3 days ago', color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)' },
])
</script>

<style scoped>
.activities-page {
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

.activity-types {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 24px;
  margin-bottom: 40px;
}

.activity-type-card {
  background: white;
  border-radius: 16px;
  padding: 28px;
  text-decoration: none;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.activity-type-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 8px 24px var(--shadow-md);
}

.activity-type-icon {
  width: 72px;
  height: 72px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20px;
}

.activity-type-card h3 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.activity-type-card p {
  font-size: 14px;
  color: var(--text-light);
  margin-bottom: 16px;
  line-height: 1.5;
}

.activity-count {
  display: inline-block;
  padding: 6px 12px;
  background: var(--light-blue);
  color: var(--primary-blue);
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
}

.recent-section {
  animation: fadeIn 0.5s ease;
}

.recent-section h2 {
  font-size: 22px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 20px;
}

.table-container {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 2px 8px var(--shadow);
  overflow-x: auto;
}

.activities-table {
  width: 100%;
  border-collapse: collapse;
}

.activities-table thead th {
  text-align: left;
  padding: 12px 16px;
  font-size: 13px;
  font-weight: 600;
  color: var(--text-light);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  border-bottom: 2px solid var(--gray);
}

.activities-table tbody tr {
  border-bottom: 1px solid var(--gray);
  transition: background 0.2s ease;
}

.activities-table tbody tr:hover {
  background: var(--lighter-blue);
}

.activities-table tbody td {
  padding: 16px;
  font-size: 14px;
  color: var(--text-dark);
}

.activity-name {
  display: flex;
  align-items: center;
  gap: 12px;
  font-weight: 500;
}

.activity-avatar {
  width: 36px;
  height: 36px;
  border-radius: 8px;
}

.action-buttons {
  display: flex;
  gap: 8px;
}

.action-btn {
  padding: 8px;
  background: var(--light-blue);
  border: none;
  border-radius: 6px;
  cursor: pointer;
  color: var(--primary-blue);
  transition: all 0.2s ease;
}

.action-btn:hover {
  background: var(--primary-blue);
  color: white;
}

.action-btn.delete {
  background: #FFEBEE;
  color: var(--danger);
}

.action-btn.delete:hover {
  background: var(--danger);
  color: white;
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }

  .activity-types {
    grid-template-columns: 1fr;
  }
}
</style>

