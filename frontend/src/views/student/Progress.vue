<template>
  <div class="student-progress">
    <div class="page-header">
      <div>
        <h1>My Progress</h1>
        <p>Track your learning journey and achievements</p>
      </div>
    </div>

    <div class="progress-overview">
      <div class="overview-card">
        <h3>Overall Progress</h3>
        <div class="circular-progress">
          <svg width="120" height="120" viewBox="0 0 120 120">
            <circle cx="60" cy="60" r="54" fill="none" stroke="var(--gray)" stroke-width="8"/>
            <circle cx="60" cy="60" r="54" fill="none" stroke="url(#progressGradient)" stroke-width="8"
                    stroke-dasharray="339.292" stroke-dashoffset="67.858" stroke-linecap="round"
                    transform="rotate(-90 60 60)"/>
            <defs>
              <linearGradient id="progressGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#4A90E2"/>
                <stop offset="100%" stop-color="#5BA8E8"/>
              </linearGradient>
            </defs>
          </svg>
          <div class="progress-text">
            <div class="progress-value">80%</div>
            <div class="progress-label">Complete</div>
          </div>
        </div>
      </div>

      <div class="achievements-summary">
        <h3>Achievements</h3>
        <div class="achievement-grid">
          <div class="achievement-badge earned">
            <div class="badge-icon">🏆</div>
            <div class="badge-name">Quick Learner</div>
          </div>
          <div class="achievement-badge earned">
            <div class="badge-icon">⚡</div>
            <div class="badge-name">Speed Demon</div>
          </div>
          <div class="achievement-badge earned">
            <div class="badge-icon">🎯</div>
            <div class="badge-name">Perfect Score</div>
          </div>
          <div class="achievement-badge locked">
            <div class="badge-icon">🌟</div>
            <div class="badge-name">Master</div>
          </div>
        </div>
      </div>
    </div>

    <div class="stats-detail">
      <h2>Performance by Activity Type</h2>
      <div class="stats-grid">
        <div class="stat-detail-card">
          <div class="stat-header">
            <span class="stat-icon" style="background: linear-gradient(135deg, #4A90E2, #5BA8E8);">📝</span>
            <span class="stat-title">Quizzes</span>
          </div>
          <div class="stat-numbers">
            <div class="stat-number">
              <span class="number">12</span>
              <span class="label">Completed</span>
            </div>
            <div class="stat-number">
              <span class="number">88%</span>
              <span class="label">Avg Score</span>
            </div>
          </div>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 88%; background: linear-gradient(135deg, #4A90E2, #5BA8E8);"></div>
          </div>
        </div>

        <div class="stat-detail-card">
          <div class="stat-header">
            <span class="stat-icon" style="background: linear-gradient(135deg, #28A745, #34CE57);">📊</span>
            <span class="stat-title">Polls</span>
          </div>
          <div class="stat-numbers">
            <div class="stat-number">
              <span class="number">8</span>
              <span class="label">Completed</span>
            </div>
            <div class="stat-number">
              <span class="number">100%</span>
              <span class="label">Participation</span>
            </div>
          </div>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 100%; background: linear-gradient(135deg, #28A745, #34CE57);"></div>
          </div>
        </div>

        <div class="stat-detail-card">
          <div class="stat-header">
            <span class="stat-icon" style="background: linear-gradient(135deg, #9C27B0, #BA68C8);">☁️</span>
            <span class="stat-title">Word Clouds</span>
          </div>
          <div class="stat-numbers">
            <div class="stat-number">
              <span class="number">5</span>
              <span class="label">Completed</span>
            </div>
            <div class="stat-number">
              <span class="number">100%</span>
              <span class="label">Participation</span>
            </div>
          </div>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 100%; background: linear-gradient(135deg, #9C27B0, #BA68C8);"></div>
          </div>
        </div>

        <div class="stat-detail-card">
          <div class="stat-header">
            <span class="stat-icon" style="background: linear-gradient(135deg, #FFC107, #FFD54F);">✍️</span>
            <span class="stat-title">Short Answer</span>
          </div>
          <div class="stat-numbers">
            <div class="stat-number">
              <span class="number">6</span>
              <span class="label">Completed</span>
            </div>
            <div class="stat-number">
              <span class="number">92%</span>
              <span class="label">Avg Score</span>
            </div>
          </div>
          <div class="progress-bar">
            <div class="progress-fill" style="width: 92%; background: linear-gradient(135deg, #FFC107, #FFD54F);"></div>
          </div>
        </div>
      </div>
    </div>

    <div class="activity-history">
      <h2>Recent Activity</h2>
      <div class="timeline">
        <div class="timeline-item" v-for="item in activityHistory" :key="item.id">
          <div class="timeline-marker" :style="{ background: item.color }"></div>
          <div class="timeline-content">
            <div class="timeline-header">
              <h4>{{ item.title }}</h4>
              <span class="timeline-score" v-if="item.score">{{ item.score }}%</span>
            </div>
            <p>{{ item.description }}</p>
            <span class="timeline-date">{{ item.date }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const activityHistory = ref([
  { id: 1, title: 'React Basics Quiz', description: 'Completed with excellent score', score: 92, date: '2 hours ago', color: 'linear-gradient(135deg, #28A745, #34CE57)' },
  { id: 2, title: 'CSS Flexbox Challenge', description: 'Completed successfully', score: 88, date: 'Yesterday', color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)' },
  { id: 3, title: 'Course Feedback Poll', description: 'Participated in feedback', score: null, date: '2 days ago', color: 'linear-gradient(135deg, #9C27B0, #BA68C8)' },
  { id: 4, title: 'JavaScript Arrays Quiz', description: 'Perfect score achieved!', score: 95, date: '3 days ago', color: 'linear-gradient(135deg, #28A745, #34CE57)' },
])
</script>

<style scoped>
.student-progress {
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
}

.progress-overview {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 24px;
  margin-bottom: 32px;
}

.overview-card {
  background: white;
  border-radius: 16px;
  padding: 32px;
  box-shadow: 0 2px 8px var(--shadow);
  text-align: center;
  animation: fadeIn 0.5s ease;
}

.overview-card h3 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 24px;
}

.circular-progress {
  position: relative;
  display: inline-block;
}

.progress-text {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
}

.progress-value {
  font-size: 32px;
  font-weight: 700;
  color: var(--text-dark);
}

.progress-label {
  font-size: 13px;
  color: var(--text-light);
}

.achievements-summary {
  background: white;
  border-radius: 16px;
  padding: 32px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.achievements-summary h3 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 24px;
}

.achievement-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}

.achievement-badge {
  text-align: center;
  padding: 20px;
  border-radius: 12px;
  background: var(--lighter-blue);
  transition: all 0.3s ease;
}

.achievement-badge.earned {
  background: linear-gradient(135deg, #FFF3E0, #FFE0B2);
  cursor: pointer;
}

.achievement-badge.earned:hover {
  transform: translateY(-4px);
}

.achievement-badge.locked {
  opacity: 0.4;
}

.badge-icon {
  font-size: 40px;
  margin-bottom: 8px;
}

.badge-name {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-dark);
}

.stats-detail {
  margin-bottom: 32px;
  animation: fadeIn 0.5s ease;
}

.stats-detail h2 {
  font-size: 22px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 20px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 24px;
}

.stat-detail-card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 2px 8px var(--shadow);
  transition: all 0.3s ease;
}

.stat-detail-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px var(--shadow-md);
}

.stat-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
}

.stat-icon {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
}

.stat-title {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
}

.stat-numbers {
  display: flex;
  justify-content: space-between;
  margin-bottom: 16px;
}

.stat-number {
  display: flex;
  flex-direction: column;
}

.stat-number .number {
  font-size: 24px;
  font-weight: 700;
  color: var(--text-dark);
}

.stat-number .label {
  font-size: 12px;
  color: var(--text-light);
}

.progress-bar {
  height: 8px;
  background: var(--gray);
  border-radius: 4px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  border-radius: 4px;
  transition: width 0.5s ease;
}

.activity-history {
  background: white;
  border-radius: 16px;
  padding: 32px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.activity-history h2 {
  font-size: 22px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 24px;
}

.timeline {
  position: relative;
  padding-left: 40px;
}

.timeline::before {
  content: '';
  position: absolute;
  left: 15px;
  top: 0;
  bottom: 0;
  width: 2px;
  background: var(--gray);
}

.timeline-item {
  position: relative;
  margin-bottom: 24px;
}

.timeline-marker {
  position: absolute;
  left: -32px;
  top: 0;
  width: 16px;
  height: 16px;
  border-radius: 50%;
  border: 3px solid white;
  box-shadow: 0 0 0 2px var(--gray);
}

.timeline-content {
  background: var(--lighter-blue);
  padding: 20px;
  border-radius: 12px;
}

.timeline-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.timeline-content h4 {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
}

.timeline-score {
  padding: 4px 12px;
  background: #D4EDDA;
  color: var(--success);
  border-radius: 12px;
  font-size: 13px;
  font-weight: 600;
}

.timeline-content p {
  font-size: 14px;
  color: var(--text-light);
  margin-bottom: 8px;
}

.timeline-date {
  font-size: 12px;
  color: var(--text-light);
  font-weight: 500;
}

@media (max-width: 1024px) {
  .progress-overview {
    grid-template-columns: 1fr;
  }

  .achievement-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .stats-grid {
    grid-template-columns: 1fr;
  }

  .achievement-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>

