<template>
  <div class="leaderboard-page">
    <div class="page-header">
      <div>
        <h1>Leaderboard</h1>
        <p>Track top performers and encourage healthy competition</p>
      </div>
      <div class="header-actions">
        <select class="filter-select">
          <option>This Week</option>
          <option>This Month</option>
          <option>All Time</option>
        </select>
      </div>
    </div>

    <div class="top-three">
      <div class="podium-item second">
        <div class="podium-avatar" style="background: linear-gradient(135deg, #6C757D, #9BA3A9);">
          <span>JD</span>
        </div>
        <div class="podium-rank">2</div>
        <h3>Jane Doe</h3>
        <div class="podium-score">2,450 pts</div>
        <div class="podium-base">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z" fill="#C0C0C0"/>
          </svg>
        </div>
      </div>

      <div class="podium-item first">
        <div class="podium-avatar" style="background: linear-gradient(135deg, #FFD700, #FFA500);">
          <span>JS</span>
        </div>
        <div class="podium-rank crown">👑</div>
        <h3>John Smith</h3>
        <div class="podium-score">3,280 pts</div>
        <div class="podium-base">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z" fill="#FFD700"/>
          </svg>
        </div>
      </div>

      <div class="podium-item third">
        <div class="podium-avatar" style="background: linear-gradient(135deg, #CD7F32, #B87333);">
          <span>MB</span>
        </div>
        <div class="podium-rank">3</div>
        <h3>Mike Brown</h3>
        <div class="podium-score">2,180 pts</div>
        <div class="podium-base">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z" fill="#CD7F32"/>
          </svg>
        </div>
      </div>
    </div>

    <div class="leaderboard-table">
      <h2>Full Rankings</h2>
      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Rank</th>
              <th>Student</th>
              <th>Activities Completed</th>
              <th>Avg. Score</th>
              <th>Total Points</th>
              <th>Trend</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(student, index) in students" :key="student.id" :class="{ 'current-user': student.isCurrentUser }">
              <td>
                <span class="rank-badge">{{ index + 4 }}</span>
              </td>
              <td>
                <div class="student-info">
                  <div class="student-avatar" :style="{ background: student.color }">
                    {{ student.initials }}
                  </div>
                  <div>
                    <div class="student-name">{{ student.name }}</div>
                    <div class="student-level">{{ student.level }}</div>
                  </div>
                </div>
              </td>
              <td>{{ student.completed }}</td>
              <td>{{ student.avgScore }}%</td>
              <td><strong>{{ student.points }}</strong></td>
              <td>
                <span class="trend" :class="student.trend">
                  <svg v-if="student.trend === 'up'" width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M8 12V4M8 4L4 8M8 4L12 8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                  </svg>
                  <svg v-else-if="student.trend === 'down'" width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M8 4V12M8 12L12 8M8 12L4 8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                  </svg>
                  <svg v-else width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M2 8H14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                  </svg>
                </span>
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

const students = ref([
  { id: 4, name: 'Sarah Wilson', initials: 'SW', level: 'Level 8', completed: 28, avgScore: 91, points: '1,950 pts', trend: 'up', color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)' },
  { id: 5, name: 'Tom Anderson', initials: 'TA', level: 'Level 7', completed: 25, avgScore: 88, points: '1,820 pts', trend: 'up', color: 'linear-gradient(135deg, #28A745, #34CE57)' },
  { id: 6, name: 'Emily Davis', initials: 'ED', level: 'Level 7', completed: 26, avgScore: 87, points: '1,750 pts', trend: 'same', color: 'linear-gradient(135deg, #9C27B0, #BA68C8)' },
  { id: 7, name: 'Chris Lee', initials: 'CL', level: 'Level 6', completed: 24, avgScore: 85, points: '1,680 pts', trend: 'down', color: 'linear-gradient(135deg, #FFC107, #FFD54F)' },
  { id: 8, name: 'Lisa Martinez', initials: 'LM', level: 'Level 6', completed: 22, avgScore: 83, points: '1,590 pts', trend: 'up', color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)' },
])
</script>

<style scoped>
.leaderboard-page {
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 40px;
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

.filter-select {
  padding: 10px 16px;
  border: 2px solid var(--gray);
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  color: var(--text-dark);
  background: white;
  cursor: pointer;
  transition: all 0.3s ease;
}

.filter-select:focus {
  outline: none;
  border-color: var(--primary-blue);
}

.top-three {
  display: flex;
  align-items: flex-end;
  justify-content: center;
  gap: 24px;
  margin-bottom: 48px;
  animation: fadeIn 0.5s ease;
}

.podium-item {
  background: white;
  border-radius: 16px;
  padding: 24px;
  text-align: center;
  box-shadow: 0 4px 16px var(--shadow);
  position: relative;
  flex: 1;
  max-width: 200px;
  transition: all 0.3s ease;
}

.podium-item:hover {
  transform: translateY(-8px);
  box-shadow: 0 8px 24px var(--shadow-md);
}

.podium-item.first {
  order: 2;
  padding-top: 32px;
}

.podium-item.second {
  order: 1;
}

.podium-item.third {
  order: 3;
}

.podium-avatar {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  margin: 0 auto 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  font-weight: 700;
  color: white;
  border: 4px solid white;
  box-shadow: 0 4px 12px var(--shadow);
}

.podium-item.first .podium-avatar {
  width: 96px;
  height: 96px;
  font-size: 28px;
}

.podium-rank {
  position: absolute;
  top: 16px;
  right: 16px;
  width: 32px;
  height: 32px;
  background: var(--light-blue);
  color: var(--primary-blue);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 16px;
}

.podium-rank.crown {
  font-size: 24px;
  background: transparent;
}

.podium-item h3 {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.podium-score {
  font-size: 18px;
  font-weight: 700;
  color: var(--primary-blue);
  margin-bottom: 16px;
}

.podium-base {
  margin-top: 16px;
}

.leaderboard-table {
  background: white;
  border-radius: 16px;
  padding: 32px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease 0.2s;
  animation-fill-mode: both;
}

.leaderboard-table h2 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 24px;
}

.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

thead th {
  text-align: left;
  padding: 12px 16px;
  font-size: 13px;
  font-weight: 600;
  color: var(--text-light);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  border-bottom: 2px solid var(--gray);
}

tbody tr {
  border-bottom: 1px solid var(--gray);
  transition: all 0.2s ease;
}

tbody tr:hover {
  background: var(--lighter-blue);
}

tbody tr.current-user {
  background: var(--light-blue);
  border-left: 3px solid var(--primary-blue);
}

tbody td {
  padding: 16px;
  font-size: 14px;
  color: var(--text-dark);
}

.rank-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  background: var(--light-gray);
  border-radius: 50%;
  font-weight: 600;
  color: var(--text-dark);
}

.student-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.student-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  font-weight: 600;
  color: white;
}

.student-name {
  font-weight: 500;
  color: var(--text-dark);
}

.student-level {
  font-size: 12px;
  color: var(--text-light);
}

.trend {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 50%;
}

.trend.up {
  background: #D4EDDA;
  color: var(--success);
}

.trend.down {
  background: #F8D7DA;
  color: var(--danger);
}

.trend.same {
  background: var(--light-gray);
  color: var(--text-light);
}

@media (max-width: 768px) {
  .top-three {
    flex-direction: column;
    align-items: stretch;
  }

  .podium-item {
    max-width: 100%;
  }

  .podium-item.first,
  .podium-item.second,
  .podium-item.third {
    order: initial;
  }
}
</style>

