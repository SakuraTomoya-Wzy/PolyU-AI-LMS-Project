<template>
  <div class="reports-page">
    <div class="page-header">
      <div>
        <h1>Reports & Analytics</h1>
        <p>Comprehensive insights into student performance and engagement</p>
      </div>
      <button class="btn btn-primary">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M6 10H14M10 6V14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
        Generate Report
      </button>
    </div>

    <div class="stats-overview">
      <div class="overview-card">
        <div class="overview-icon" style="background: linear-gradient(135deg, #4A90E2, #5BA8E8);">
          <svg width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M4 14L14 4L24 14M7 11V23C7 23.5523 7.44772 24 8 24H11M17 24H20C20.5523 24 21 23.5523 21 23V11" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="overview-details">
          <div class="overview-label">Total Engagement</div>
          <div class="overview-value">87.5%</div>
          <div class="overview-change positive">↑ 5.2% from last week</div>
        </div>
      </div>

      <div class="overview-card">
        <div class="overview-icon" style="background: linear-gradient(135deg, #28A745, #34CE57);">
          <svg width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M4 24L12 16L16 20L24 12" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="14" cy="14" r="10" stroke="white" stroke-width="2.5"/>
          </svg>
        </div>
        <div class="overview-details">
          <div class="overview-label">Average Score</div>
          <div class="overview-value">84.3%</div>
          <div class="overview-change positive">↑ 2.1% from last week</div>
        </div>
      </div>

      <div class="overview-card">
        <div class="overview-icon" style="background: linear-gradient(135deg, #9C27B0, #BA68C8);">
          <svg width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="4" y="4" width="20" height="20" rx="3" stroke="white" stroke-width="2.5"/>
            <path d="M10 10H18M10 14H18M10 18H15" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="overview-details">
          <div class="overview-label">Activities Completed</div>
          <div class="overview-value">1,248</div>
          <div class="overview-change positive">↑ 124 this week</div>
        </div>
      </div>

      <div class="overview-card">
        <div class="overview-icon" style="background: linear-gradient(135deg, #FFC107, #FFD54F);">
          <svg width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="14" cy="14" r="10" stroke="white" stroke-width="2.5"/>
            <path d="M14 8V14L18 16" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="overview-details">
          <div class="overview-label">Avg. Completion Time</div>
          <div class="overview-value">8.5 min</div>
          <div class="overview-change neutral">↓ 0.3 min from last week</div>
        </div>
      </div>
    </div>

    <div class="reports-grid">
      <div class="report-card large">
        <div class="report-header">
          <h2>Activity Performance</h2>
          <select class="filter-select">
            <option>Last 7 Days</option>
            <option>Last 30 Days</option>
            <option>Last 90 Days</option>
          </select>
        </div>
        <div class="chart-placeholder">
          <svg width="100%" height="300" viewBox="0 0 800 300" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M50 250L150 200L250 180L350 220L450 160L550 140L750 100" stroke="url(#lineGradient)" stroke-width="3" stroke-linecap="round"/>
            <circle cx="50" cy="250" r="5" fill="var(--primary-blue)"/>
            <circle cx="150" cy="200" r="5" fill="var(--primary-blue)"/>
            <circle cx="250" cy="180" r="5" fill="var(--primary-blue)"/>
            <circle cx="350" cy="220" r="5" fill="var(--primary-blue)"/>
            <circle cx="450" cy="160" r="5" fill="var(--primary-blue)"/>
            <circle cx="550" cy="140" r="5" fill="var(--primary-blue)"/>
            <circle cx="750" cy="100" r="5" fill="var(--primary-blue)"/>
            <defs>
              <linearGradient id="lineGradient" x1="50" y1="0" x2="750" y2="0">
                <stop stop-color="#4A90E2"/>
                <stop offset="1" stop-color="#5BA8E8"/>
              </linearGradient>
            </defs>
          </svg>
        </div>
      </div>

      <div class="report-card">
        <div class="report-header">
          <h2>Activity Types</h2>
        </div>
        <div class="activity-breakdown">
          <div class="breakdown-item">
            <div class="breakdown-bar" style="width: 65%; background: linear-gradient(135deg, #4A90E2, #5BA8E8);"></div>
            <div class="breakdown-label">
              <span>Quizzes</span>
              <strong>65%</strong>
            </div>
          </div>
          <div class="breakdown-item">
            <div class="breakdown-bar" style="width: 50%; background: linear-gradient(135deg, #28A745, #34CE57);"></div>
            <div class="breakdown-label">
              <span>Polls</span>
              <strong>50%</strong>
            </div>
          </div>
          <div class="breakdown-item">
            <div class="breakdown-bar" style="width: 35%; background: linear-gradient(135deg, #9C27B0, #BA68C8);"></div>
            <div class="breakdown-label">
              <span>Word Clouds</span>
              <strong>35%</strong>
            </div>
          </div>
          <div class="breakdown-item">
            <div class="breakdown-bar" style="width: 28%; background: linear-gradient(135deg, #FFC107, #FFD54F);"></div>
            <div class="breakdown-label">
              <span>Short Answer</span>
              <strong>28%</strong>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="detailed-reports">
      <h2>Recent Reports</h2>
      <div class="reports-list">
        <div class="report-item" v-for="report in reports" :key="report.id">
          <div class="report-icon" :style="{ background: report.color }">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M9 17H5C3.89543 17 3 16.1046 3 15V5C3 3.89543 3.89543 3 5 3H15C16.1046 3 17 3.89543 17 5V9" stroke="white" stroke-width="2" stroke-linecap="round"/>
              <path d="M7 7H13M7 11H10" stroke="white" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </div>
          <div class="report-info">
            <h3>{{ report.title }}</h3>
            <p>{{ report.description }}</p>
          </div>
          <div class="report-meta">
            <span class="report-date">{{ report.date }}</span>
            <button class="btn btn-secondary btn-sm">Download</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const reports = ref([
  { id: 1, title: 'Weekly Performance Summary', description: 'Overall class performance for Week 12', date: '2 days ago', color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)' },
  { id: 2, title: 'Quiz Analysis Report', description: 'Detailed breakdown of Vue 3 Quiz results', date: '5 days ago', color: 'linear-gradient(135deg, #28A745, #34CE57)' },
  { id: 3, title: 'Student Engagement Report', description: 'Monthly engagement metrics and trends', date: '1 week ago', color: 'linear-gradient(135deg, #9C27B0, #BA68C8)' },
])
</script>

<style scoped>
.reports-page {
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

.stats-overview {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 24px;
  margin-bottom: 32px;
}

.overview-card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 2px 8px var(--shadow);
  display: flex;
  align-items: center;
  gap: 20px;
  transition: all 0.3s ease;
  animation: fadeIn 0.5s ease;
}

.overview-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px var(--shadow-md);
}

.overview-icon {
  width: 64px;
  height: 64px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.overview-details {
  flex: 1;
}

.overview-label {
  font-size: 13px;
  color: var(--text-light);
  margin-bottom: 4px;
}

.overview-value {
  font-size: 28px;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 4px;
}

.overview-change {
  font-size: 12px;
  font-weight: 500;
}

.overview-change.positive {
  color: var(--success);
}

.overview-change.neutral {
  color: var(--text-light);
}

.reports-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 24px;
  margin-bottom: 32px;
}

.report-card {
  background: white;
  border-radius: 16px;
  padding: 28px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.report-card.large {
  grid-column: span 2;
}

.report-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.report-header h2 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
}

.filter-select {
  padding: 8px 12px;
  border: 2px solid var(--gray);
  border-radius: 6px;
  font-size: 13px;
  font-weight: 500;
  color: var(--text-dark);
  background: white;
  cursor: pointer;
}

.chart-placeholder {
  padding: 20px 0;
}

.activity-breakdown {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.breakdown-item {
  position: relative;
}

.breakdown-bar {
  height: 40px;
  border-radius: 8px;
  margin-bottom: 8px;
  transition: width 0.5s ease;
}

.breakdown-label {
  display: flex;
  justify-content: space-between;
  font-size: 14px;
}

.breakdown-label span {
  color: var(--text-light);
}

.breakdown-label strong {
  color: var(--text-dark);
}

.detailed-reports {
  animation: fadeIn 0.5s ease;
}

.detailed-reports h2 {
  font-size: 22px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 20px;
}

.reports-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.report-item {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 8px var(--shadow);
  display: flex;
  align-items: center;
  gap: 20px;
  transition: all 0.3s ease;
}

.report-item:hover {
  transform: translateX(4px);
  box-shadow: 0 4px 12px var(--shadow-md);
}

.report-icon {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.report-info {
  flex: 1;
}

.report-info h3 {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 4px;
}

.report-info p {
  font-size: 13px;
  color: var(--text-light);
}

.report-meta {
  display: flex;
  align-items: center;
  gap: 16px;
}

.report-date {
  font-size: 13px;
  color: var(--text-light);
}

.btn-sm {
  padding: 8px 16px;
  font-size: 13px;
}

@media (max-width: 1024px) {
  .reports-grid {
    grid-template-columns: 1fr;
  }

  .report-card.large {
    grid-column: span 1;
  }
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }

  .stats-overview {
    grid-template-columns: 1fr;
  }

  .report-item {
    flex-direction: column;
    text-align: center;
  }

  .report-meta {
    flex-direction: column;
    width: 100%;
  }
}
</style>

