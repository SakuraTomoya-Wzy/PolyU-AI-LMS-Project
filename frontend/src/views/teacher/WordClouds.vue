<template>
  <div class="wordclouds-page">
    <div class="page-header">
      <div>
        <h1>Word Clouds</h1>
        <p>Visualize student ideas and responses in real-time</p>
      </div>
      <button class="btn btn-primary">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M10 4V16M4 10H16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
        Create Word Cloud
      </button>
    </div>

    <div class="content-card">
      <div class="empty-state">
        <div class="empty-icon">
          <svg width="80" height="80" viewBox="0 0 80 80" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M20 30C20 26.6863 22.6863 24 26 24H46C49.3137 24 52 26.6863 52 30V50C52 53.3137 49.3137 56 46 56H20C16.6863 56 14 53.3137 14 50V20C14 16.6863 16.6863 14 20 14H36C39.3137 14 42 16.6863 42 20" stroke="var(--warning)" stroke-width="3" stroke-linecap="round"/>
          </svg>
        </div>
        <h2>Create Interactive Word Clouds</h2>
        <p>Word clouds are perfect for brainstorming sessions and collecting diverse ideas. Watch as student responses appear in real-time, with popular terms growing larger.</p>
        <button class="btn btn-primary">Start Creating</button>
      </div>
    </div>

    <div class="features-grid">
      <div class="feature-card">
        <div class="feature-icon">☁️</div>
        <h3>Live Visualization</h3>
        <p>See words appear and grow in real-time</p>
      </div>
      <div class="feature-card">
        <div class="feature-icon">🎨</div>
        <h3>Customizable Design</h3>
        <p>Choose colors and styles that match your theme</p>
      </div>
      <div class="feature-card">
        <div class="feature-icon">💡</div>
        <h3>Brainstorming</h3>
        <p>Perfect for collecting ideas and feedback</p>
      </div>
      <div class="feature-card">
        <div class="feature-icon">📥</div>
        <h3>Export & Share</h3>
        <p>Download word clouds as images</p>
      </div>
    </div>
  </div>
</template>

<script setup>
</script>

<style scoped>
.wordclouds-page {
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

