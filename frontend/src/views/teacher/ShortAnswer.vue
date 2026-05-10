<template>
  <div class="shortanswer-page">
    <div class="page-header">
      <div>
        <h1>Short Answer Questions</h1>
        <p>Collect detailed responses from students with open-ended questions</p>
      </div>
      <button class="btn btn-primary">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M10 4V16M4 10H16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
        Create Question
      </button>
    </div>

    <div class="content-card">
      <div class="empty-state">
        <div class="empty-icon">
          <svg width="80" height="80" viewBox="0 0 80 80" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="10" y="10" width="60" height="60" rx="6" stroke="var(--warning)" stroke-width="3"/>
            <path d="M20 20H60M20 30H60M20 40H50M20 50H55" stroke="var(--warning)" stroke-width="3" stroke-linecap="round"/>
          </svg>
        </div>
        <h2>Ask Open-Ended Questions</h2>
        <p>Short answer questions allow students to provide detailed, thoughtful responses. Perfect for reflection, critical thinking, and gathering qualitative feedback.</p>
        <button class="btn btn-primary">Get Started</button>
      </div>
    </div>

    <div class="features-grid">
      <div class="feature-card">
        <div class="feature-icon">✍️</div>
        <h3>Free Response</h3>
        <p>Students can express ideas in their own words</p>
      </div>
      <div class="feature-card">
        <div class="feature-icon">🔍</div>
        <h3>Deep Insights</h3>
        <p>Gain detailed understanding of student thinking</p>
      </div>
      <div class="feature-card">
        <div class="feature-icon">💬</div>
        <h3>Easy Review</h3>
        <p>Organize and review responses efficiently</p>
      </div>
      <div class="feature-card">
        <div class="feature-icon">📊</div>
        <h3>Keyword Analysis</h3>
        <p>Identify common themes and patterns</p>
      </div>
    </div>
  </div>
</template>

<script setup>
</script>

<style scoped>
.shortanswer-page {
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
  padding: 60px 40px;
  box-shadow: 0 2px 8px var(--shadow);
  margin-bottom: 32px;
  animation: fadeIn 0.5s ease;
}

.empty-state {
  text-align: center;
  max-width: 500px;
  margin: 0 auto;
}

.empty-icon {
  margin-bottom: 24px;
  opacity: 0.8;
}

.empty-state h2 {
  font-size: 24px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 12px;
}

.empty-state p {
  font-size: 15px;
  color: var(--text-light);
  line-height: 1.6;
  margin-bottom: 24px;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 24px;
  animation: fadeIn 0.5s ease 0.2s;
  animation-fill-mode: both;
}

.feature-card {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 8px var(--shadow);
  text-align: center;
  transition: all 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px var(--shadow-md);
}

.feature-icon {
  font-size: 40px;
  margin-bottom: 16px;
}

.feature-card h3 {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.feature-card p {
  font-size: 14px;
  color: var(--text-light);
  line-height: 1.5;
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }

  .content-card {
    padding: 40px 24px;
  }

  .features-grid {
    grid-template-columns: 1fr;
  }
}
</style>

