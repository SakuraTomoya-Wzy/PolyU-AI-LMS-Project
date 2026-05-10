<template>
  <div class="admin-home">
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
const recentActions = ref([
  { id: 1, text: 'New course "Advanced React" approved', time: '5 minutes ago', color: 'linear-gradient(135deg, #28A745, #34CE57)' },
  { id: 2, text: 'User permissions updated for 3 teachers', time: '15 minutes ago', color: 'linear-gradient(135deg, #4A90E2, #5BA8E8)' },
  { id: 3, text: 'System backup completed successfully', time: '1 hour ago', color: 'linear-gradient(135deg, #9C27B0, #BA68C8)' },
  { id: 4, text: 'Email notifications enabled system-wide', time: '2 hours ago', color: 'linear-gradient(135deg, #FFC107, #FFD54F)' },
  { id: 5, text: '24 new user accounts created', time: '3 hours ago', color: 'linear-gradient(135deg, #28A745, #34CE57)' },
])
</script>

<style scoped>
.admin-home {
  max-width: 1600px;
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

.system-status {
  display: flex;
  align-items: center;
  gap: 12px;
}

.status-indicator {
  width: 16px;
  height: 16px;
  border-radius: 50%;
  position: relative;
}

.status-indicator.online {
  background: var(--success);
  box-shadow: 0 0 0 3px rgba(40, 167, 69, 0.2);
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

.status-text {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
}

.status-uptime {
  font-size: 13px;
  color: var(--text-light);
}

.metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 24px;
  margin-bottom: 32px;
}

.metric-card {
  background: white;
  border-radius: 16px;
  padding: 28px;
  box-shadow: 0 2px 8px var(--shadow);
  display: flex;
  gap: 20px;
  transition: all 0.3s ease;
  animation: fadeIn 0.5s ease;
}

.metric-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px var(--shadow-md);
}

.metric-icon {
  width: 64px;
  height: 64px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.metric-value {
  font-size: 32px;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 4px;
}

.metric-label {
  font-size: 14px;
  color: var(--text-light);
  margin-bottom: 8px;
}

.metric-change {
  font-size: 12px;
  font-weight: 600;
}

.metric-change.positive {
  color: var(--success);
}

.content-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 24px;
  margin-bottom: 32px;
}

.chart-section, .activity-section {
  background: white;
  border-radius: 16px;
  padding: 28px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.section-header h2 {
  font-size: 20px;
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

.activity-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.activity-item {
  display: flex;
  gap: 12px;
  padding: 12px;
  border-radius: 8px;
  background: var(--lighter-blue);
}

.activity-icon-small {
  width: 32px;
  height: 32px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.activity-content {
  flex: 1;
}

.activity-text {
  font-size: 13px;
  font-weight: 500;
  color: var(--text-dark);
  margin-bottom: 4px;
}

.activity-time {
  font-size: 11px;
  color: var(--text-light);
}

.system-health {
  background: white;
  border-radius: 16px;
  padding: 32px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.system-health h2 {
  font-size: 22px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 24px;
}

.health-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}

.health-card {
  padding: 20px;
  border-radius: 12px;
  background: var(--lighter-blue);
}

.health-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.health-title {
  font-size: 14px;
  font-weight: 600;
  color: var(--text-dark);
}

.health-badge {
  padding: 4px 10px;
  border-radius: 12px;
  font-size: 11px;
  font-weight: 600;
}

.health-badge.healthy {
  background: #D4EDDA;
  color: var(--success);
}

.health-badge.warning {
  background: #FFF3CD;
  color: #856404;
}

.health-bar {
  height: 8px;
  background: var(--gray);
  border-radius: 4px;
  overflow: hidden;
  margin-bottom: 8px;
}

.health-fill {
  height: 100%;
  background: linear-gradient(135deg, var(--success), #34CE57);
  border-radius: 4px;
  transition: width 0.5s ease;
}

.health-fill.warning {
  background: linear-gradient(135deg, #FFC107, #FFD54F);
}

.health-text {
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
    gap: 20px;
  }

  .metrics-grid {
    grid-template-columns: 1fr;
  }

  .health-grid {
    grid-template-columns: 1fr;
  }
}
</style>

