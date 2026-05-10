<template>
  <div class="admin-settings">
    <div class="page-header">
      <div>
        <h1>System Settings</h1>
        <p>Configure system-wide settings and preferences</p>
      </div>
    </div>

    <div class="settings-grid">
      <div class="settings-section">
        <h2>General Settings</h2>
        <div class="setting-item">
          <div class="setting-info">
            <label>System Name</label>
            <p>The name of your LMS platform</p>
          </div>
          <input type="text" value="Learning Management System" class="setting-input">
        </div>
        <div class="setting-item">
          <div class="setting-info">
            <label>Time Zone</label>
            <p>Default timezone for the system</p>
          </div>
          <select class="setting-input">
            <option>UTC</option>
            <option>America/New_York</option>
            <option>Europe/London</option>
          </select>
        </div>
        <div class="setting-item">
          <div class="setting-info">
            <label>Language</label>
            <p>Default system language</p>
          </div>
          <select class="setting-input">
            <option>English</option>
            <option>Spanish</option>
            <option>French</option>
          </select>
        </div>
      </div>

      <div class="settings-section">
        <h2>Notification Settings</h2>
        <div class="setting-toggle">
          <div class="setting-info">
            <label>Email Notifications</label>
            <p>Send email notifications to users</p>
          </div>
          <label class="toggle">
            <input type="checkbox" checked>
            <span class="toggle-slider"></span>
          </label>
        </div>
        <div class="setting-toggle">
          <div class="setting-info">
            <label>Push Notifications</label>
            <p>Enable browser push notifications</p>
          </div>
          <label class="toggle">
            <input type="checkbox" checked>
            <span class="toggle-slider"></span>
          </label>
        </div>
        <div class="setting-toggle">
          <div class="setting-info">
            <label>Weekly Reports</label>
            <p>Send weekly activity reports</p>
          </div>
          <label class="toggle">
            <input type="checkbox">
            <span class="toggle-slider"></span>
          </label>
        </div>
      </div>

      <div class="settings-section">
        <h2>Security Settings</h2>
        <div class="setting-toggle">
          <div class="setting-info">
            <label>Two-Factor Authentication</label>
            <p>Require 2FA for all users</p>
          </div>
          <label class="toggle">
            <input type="checkbox">
            <span class="toggle-slider"></span>
          </label>
        </div>
        <div class="setting-item">
          <div class="setting-info">
            <label>Session Timeout</label>
            <p>Auto logout after inactivity (minutes)</p>
          </div>
          <input type="number" value="30" class="setting-input">
        </div>
      </div>
    </div>

    <div class="settings-actions">
      <button class="btn btn-secondary">Reset to Defaults</button>
      <button class="btn btn-primary">Save Changes</button>
    </div>
  </div>
</template>

<script setup>
</script>

<style scoped>
.admin-settings {
  max-width: 1200px;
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

.settings-grid {
  display: flex;
  flex-direction: column;
  gap: 24px;
  margin-bottom: 32px;
}

.settings-section {
  background: white;
  border-radius: 16px;
  padding: 32px;
  box-shadow: 0 2px 8px var(--shadow);
  animation: fadeIn 0.5s ease;
}

.settings-section h2 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 24px;
}

.setting-item, .setting-toggle {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 0;
  border-bottom: 1px solid var(--gray);
}

.setting-item:last-child, .setting-toggle:last-child {
  border-bottom: none;
}

.setting-info {
  flex: 1;
}

.setting-info label {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
  display: block;
  margin-bottom: 4px;
}

.setting-info p {
  font-size: 13px;
  color: var(--text-light);
}

.setting-input {
  width: 300px;
  padding: 10px 14px;
  border: 2px solid var(--gray);
  border-radius: 8px;
  font-size: 14px;
}

.toggle {
  position: relative;
  display: inline-block;
  width: 52px;
  height: 28px;
}

.toggle input {
  opacity: 0;
  width: 0;
  height: 0;
}

.toggle-slider {
  position: absolute;
  cursor: pointer;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: var(--gray);
  transition: .4s;
  border-radius: 34px;
}

.toggle-slider:before {
  position: absolute;
  content: "";
  height: 20px;
  width: 20px;
  left: 4px;
  bottom: 4px;
  background-color: white;
  transition: .4s;
  border-radius: 50%;
}

.toggle input:checked + .toggle-slider {
  background-color: var(--primary-blue);
}

.toggle input:checked + .toggle-slider:before {
  transform: translateX(24px);
}

.settings-actions {
  display: flex;
  justify-content: flex-end;
  gap: 16px;
  animation: fadeIn 0.5s ease;
}
</style>

