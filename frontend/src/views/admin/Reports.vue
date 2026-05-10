<template>
  <div class="admin-reports">
    <div class="page-header">
      <div>
        <h1>System Reports & Analytics</h1>
        <p>Comprehensive analytics across the entire platform</p>
      </div>
      <button class="btn btn-primary">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M17 7L10 14L7 11L3 15" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
        Export Report
      </button>
    </div>

    <div class="report-overview">
      <div class="overview-stat">
        <div class="stat-icon" style="background: linear-gradient(135deg, #4A90E2, #5BA8E8);">📊</div>
        <div>
          <div class="stat-number">1,245</div>
          <div class="stat-text">Total Users</div>
        </div>
      </div>
      <div class="overview-stat">
        <div class="stat-icon" style="background: linear-gradient(135deg, #28A745, #34CE57);">📚</div>
        <div>
          <div class="stat-number">84</div>
          <div class="stat-text">Active Courses</div>
        </div>
      </div>
      <div class="overview-stat">
        <div class="stat-icon" style="background: linear-gradient(135deg, #9C27B0, #BA68C8);">✅</div>
        <div>
          <div class="stat-number">15,842</div>
          <div class="stat-text">Completed Activities</div>
        </div>
      </div>
      <div class="overview-stat">
        <div class="stat-icon" style="background: linear-gradient(135deg, #FFC107, #FFD54F);">⭐</div>
        <div>
          <div class="stat-number">87.3%</div>
          <div class="stat-text">Satisfaction Rate</div>
        </div>
      </div>
    </div>

    <div class="report-card">
      <h2>Platform Usage Over Time</h2>
      <div class="chart-container">
        <svg width="100%" height="300" viewBox="0 0 800 300" fill="none">
          <path d="M50 250L150 220L250 200L350 210L450 180L550 160L750 120" 
                stroke="url(#reportGradient)" stroke-width="3" stroke-linecap="round"/>
          <defs>
            <linearGradient id="reportGradient" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#4A90E2"/>
              <stop offset="100%" stop-color="#5BA8E8"/>
            </linearGradient>
          </defs>
        </svg>
      </div>
    </div>
  </div>
</template>

<script setup>
</script>

<style scoped>
.admin-reports {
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

.report-overview {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 24px;
  margin-bottom: 32px;
}

.overview-stat {
  background: white;
  padding: 24px;
  border-radius: 12px;
  box-shadow: 0 2px 8px var(--shadow);
  display: flex;
  align-items: center;
  gap: 16px;
  animation: fadeIn 0.5s ease;
}

.stat-icon {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}

.stat-number {
  font-size: 28px;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 4px;
}

.stat-text {
  font-size: 13px;
  color: var(--text-light);
}

.report-card {
  background: white;
  padding: 32px;
  border-radius: 16px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.report-card h2 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 24px;
}

.chart-container {
  padding: 20px 0;
}
</style>

