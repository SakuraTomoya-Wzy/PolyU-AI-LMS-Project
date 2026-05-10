<template>
  <div class="content-upload">
    <div class="upload-header">
      <div>
        <h3>{{ title }}</h3>
        <p class="upload-description">{{ description }}</p>
      </div>
      <button class="btn btn-primary" @click="triggerFileUpload">
        <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M9 13V5M9 5L6 8M9 5L12 8" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          <path d="M3 13V14C3 15.1046 3.89543 16 5 16H13C14.1046 16 15 15.1046 15 14V13" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
        Upload File
      </button>
    </div>

    <!-- File Upload Zone -->
    <div
      class="upload-zone"
      :class="{ 'drag-over': isDragging }"
      @dragover.prevent="isDragging = true"
      @dragleave.prevent="isDragging = false"
      @drop.prevent="handleDrop"
      @click="triggerFileUpload"
    >
      <input
        ref="fileInput"
        type="file"
        multiple
        style="display: none"
        @change="handleFileSelect"
        accept=".pdf,.doc,.docx,.ppt,.pptx,.txt,.zip,.mp4,.avi,.mov,.jpg,.jpeg,.png"
      />
      <svg width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M24 32V16M24 16L18 22M24 16L30 22" stroke="var(--primary-blue)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M8 32V36C8 38.2091 9.79086 40 12 40H36C38.2091 40 40 38.2091 40 36V32" stroke="var(--primary-blue)" stroke-width="3" stroke-linecap="round"/>
      </svg>
      <h4>Drop files here or click to browse</h4>
      <p>Supported: PDF, Word, PowerPoint, Text, ZIP, Videos, Images</p>
      <p class="file-size-info">Max file size: 100MB</p>
    </div>

    <!-- Upload Progress -->
    <div v-if="uploadingFiles.length > 0" class="upload-progress-section">
      <h4>Uploading Files</h4>
      <div class="upload-progress-list">
        <div v-for="file in uploadingFiles" :key="file.name" class="upload-progress-item">
          <div class="file-info">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M6 2H14L18 6V18H2V2H6Z" stroke="currentColor" stroke-width="1.5"/>
            </svg>
            <span class="file-name">{{ file.name }}</span>
            <span class="file-size">{{ formatFileSize(file.size) }}</span>
          </div>
          <div class="progress-bar">
            <div class="progress-fill" :style="{ width: `${file.progress}%` }"></div>
          </div>
          <span class="progress-text">{{ file.progress }}%</span>
        </div>
      </div>
    </div>

    <!-- Uploaded Files List -->
    <div class="uploaded-files-section">
      <h4>
        Uploaded Files
        <span class="file-count">({{ uploadedFiles.length }})</span>
      </h4>
      
      <div v-if="uploadedFiles.length === 0" class="empty-files">
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M16 8H48L56 16V56H8V8H16Z" stroke="var(--gray)" stroke-width="2"/>
          <path d="M20 20H44M20 28H44M20 36H32" stroke="var(--gray)" stroke-width="2" stroke-linecap="round"/>
        </svg>
        <p>No files uploaded yet</p>
      </div>

      <div v-else class="files-grid">
        <div v-for="file in uploadedFiles" :key="file.id" class="file-card">
          <div class="file-icon" :class="`file-type-${file.type}`">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M7 2H17L21 6V22H3V2H7Z" stroke="currentColor" stroke-width="2"/>
              <path d="M7 2V6H17" stroke="currentColor" stroke-width="2"/>
            </svg>
          </div>
          <div class="file-details">
            <h5 class="file-title">{{ file.name }}</h5>
            <div class="file-meta">
              <span class="file-size">{{ formatFileSize(file.size) }}</span>
              <span class="file-date">{{ formatDate(file.uploadedAt) }}</span>
            </div>
          </div>
          <div class="file-actions">
            <button class="btn-icon" @click="downloadFile(file)" title="Download">
              <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M9 3V11M9 11L6 8M9 11L12 8" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                <path d="M3 13V14C3 15.1046 3.89543 16 5 16H13C14.1046 16 15 15.1046 15 14V13" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
            </button>
            <button class="btn-icon btn-danger" @click="deleteFile(file)" title="Delete">
              <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M4 5H14M7 8V12M11 8V12M5 5L6 14C6 15.1046 6.89543 16 8 16H10C11.1046 16 12 15.1046 12 14L13 5M7 5V3H11V5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const props = defineProps({
  courseId: {
    type: String,
    required: true
  },
  week: {
    type: Number,
    required: true
  },
  type: {
    type: String,
    required: true,
    validator: (value) => ['courseware', 'assignments'].includes(value)
  },
  title: {
    type: String,
    required: true
  },
  description: {
    type: String,
    required: true
  }
})

// State
const fileInput = ref(null)
const isDragging = ref(false)
const uploadingFiles = ref([])
const uploadedFiles = ref([])

// Methods
const triggerFileUpload = () => {
  fileInput.value.click()
}

const handleFileSelect = (event) => {
  const files = Array.from(event.target.files)
  uploadFiles(files)
  event.target.value = '' // Reset input
}

const handleDrop = (event) => {
  isDragging.value = false
  const files = Array.from(event.dataTransfer.files)
  uploadFiles(files)
}

const uploadFiles = (files) => {
  files.forEach(file => {
    // Validate file size (100MB max)
    if (file.size > 100 * 1024 * 1024) {
      alert(`File ${file.name} is too large. Maximum size is 100MB.`)
      return
    }

    // Add to uploading list
    const uploadFile = {
      name: file.name,
      size: file.size,
      progress: 0,
      file: file
    }
    uploadingFiles.value.push(uploadFile)

    // Simulate upload progress
    simulateUpload(uploadFile)
  })
}

const simulateUpload = (uploadFile) => {
  // TODO: Replace with actual API upload
  const interval = setInterval(() => {
    uploadFile.progress += 10
    if (uploadFile.progress >= 100) {
      clearInterval(interval)
      
      // Move to uploaded files
      setTimeout(() => {
        uploadingFiles.value = uploadingFiles.value.filter(f => f !== uploadFile)
        uploadedFiles.value.unshift({
          id: Date.now() + Math.random(),
          name: uploadFile.name,
          size: uploadFile.size,
          type: getFileType(uploadFile.name),
          uploadedAt: new Date(),
          url: '#' // TODO: Get from API
        })
      }, 500)
    }
  }, 200)
}

const getFileType = (filename) => {
  const ext = filename.split('.').pop().toLowerCase()
  const typeMap = {
    pdf: 'pdf',
    doc: 'word',
    docx: 'word',
    ppt: 'powerpoint',
    pptx: 'powerpoint',
    txt: 'text',
    zip: 'archive',
    mp4: 'video',
    avi: 'video',
    mov: 'video',
    jpg: 'image',
    jpeg: 'image',
    png: 'image'
  }
  return typeMap[ext] || 'file'
}

const formatFileSize = (bytes) => {
  if (bytes === 0) return '0 Bytes'
  const k = 1024
  const sizes = ['Bytes', 'KB', 'MB', 'GB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i]
}

const formatDate = (date) => {
  return new Date(date).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

const downloadFile = (file) => {
  // TODO: Implement download
  console.log('Download file:', file)
  alert('Download functionality will be implemented')
}

const deleteFile = (file) => {
  if (confirm(`Are you sure you want to delete "${file.name}"?`)) {
    uploadedFiles.value = uploadedFiles.value.filter(f => f.id !== file.id)
    // TODO: Call API to delete file
    console.log('Delete file:', file)
  }
}

// Load existing files on mount
onMounted(() => {
  // TODO: Load files from API
  console.log('Loading files for:', props.courseId, 'Week:', props.week, 'Type:', props.type)
})
</script>

<style scoped>
.content-upload {
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.upload-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 16px;
}

.upload-header h3 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0 0 4px 0;
}

.upload-description {
  font-size: 13px;
  color: var(--text-light);
  margin: 0;
}

/* Upload Zone */
.upload-zone {
  border: 2px dashed var(--gray);
  border-radius: 12px;
  padding: 40px 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  background: var(--lighter-blue);
}

.upload-zone:hover {
  border-color: var(--primary-blue);
  background: white;
}

.upload-zone.drag-over {
  border-color: var(--primary-blue);
  background: var(--light-blue);
  transform: scale(1.02);
}

.upload-zone h4 {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 16px 0 8px;
}

.upload-zone p {
  font-size: 13px;
  color: var(--text-light);
  margin: 4px 0;
}

.file-size-info {
  font-size: 12px;
  color: var(--warning);
  font-weight: 500;
}

/* Upload Progress */
.upload-progress-section h4 {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0 0 16px 0;
}

.upload-progress-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.upload-progress-item {
  background: white;
  border: 1px solid var(--gray);
  border-radius: 8px;
  padding: 12px;
}

.file-info {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
}

.file-name {
  flex: 1;
  font-size: 14px;
  font-weight: 500;
  color: var(--text-dark);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.file-size {
  font-size: 12px;
  color: var(--text-light);
}

.progress-bar {
  height: 4px;
  background: var(--gray);
  border-radius: 2px;
  overflow: hidden;
  margin-bottom: 4px;
}

.progress-fill {
  height: 100%;
  background: var(--primary-blue);
  transition: width 0.3s ease;
}

.progress-text {
  font-size: 12px;
  color: var(--primary-blue);
  font-weight: 600;
}

/* Uploaded Files */
.uploaded-files-section h4 {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0 0 16px 0;
  display: flex;
  align-items: center;
  gap: 8px;
}

.file-count {
  font-size: 13px;
  color: var(--text-light);
  font-weight: 500;
}

.empty-files {
  text-align: center;
  padding: 60px 20px;
  color: var(--text-light);
}

.empty-files p {
  margin: 16px 0 0;
  font-size: 14px;
}

.files-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
}

.file-card {
  background: white;
  border: 1px solid var(--gray);
  border-radius: 8px;
  padding: 16px;
  display: flex;
  gap: 12px;
  transition: all 0.3s ease;
}

.file-card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  transform: translateY(-2px);
}

.file-icon {
  width: 48px;
  height: 48px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.file-type-pdf { background: #FF5252; color: white; }
.file-type-word { background: #2196F3; color: white; }
.file-type-powerpoint { background: #FF9800; color: white; }
.file-type-text { background: #9E9E9E; color: white; }
.file-type-archive { background: #795548; color: white; }
.file-type-video { background: #E91E63; color: white; }
.file-type-image { background: #4CAF50; color: white; }
.file-type-file { background: #607D8B; color: white; }

.file-details {
  flex: 1;
  min-width: 0;
}

.file-title {
  font-size: 14px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0 0 4px 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.file-meta {
  display: flex;
  gap: 8px;
  font-size: 12px;
  color: var(--text-light);
}

.file-actions {
  display: flex;
  gap: 4px;
  flex-shrink: 0;
}

.btn-icon {
  width: 32px;
  height: 32px;
  border: none;
  background: var(--lighter-blue);
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: var(--text-dark);
  transition: all 0.3s ease;
}

.btn-icon:hover {
  background: var(--light-blue);
  color: var(--primary-blue);
}

.btn-icon.btn-danger:hover {
  background: #FFEBEE;
  color: var(--danger);
}
</style>

