<template>
  <div class="course-management">
    <!-- Week Selection -->
    <div class="week-selector">
      <div class="week-selector-header">
        <h3>Select Week</h3>
        <span class="week-count">{{ totalWeeks }} weeks total</span>
      </div>
      <div class="week-buttons">
        <button
          v-for="week in totalWeeks"
          :key="week"
          class="week-btn"
          :class="{ active: selectedWeek === week }"
          @click="selectWeek(week)"
        >
          <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="2" y="2" width="12" height="12" rx="1" stroke="currentColor" stroke-width="1.5"/>
            <path d="M2 6H14M6 2V6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
          Week {{ week }}
        </button>
      </div>
    </div>

    <!-- Courseware Upload Section -->
    <div class="content-area">
      <div class="upload-container">
        <div class="upload-header">
          <h3>Upload Courseware Materials</h3>
          <p class="upload-description">Add course materials, slides, documents, and videos for this week</p>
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

        <!-- Selected Files List -->
        <div v-if="selectedFiles.length > 0" class="selected-files-section">
          <h4>Selected Files <span class="file-count">({{ selectedFiles.length }})</span></h4>
          <div class="selected-files-list">
            <div v-for="(file, index) in selectedFiles" :key="index" class="selected-file-item">
              <div class="file-icon" :class="`file-type-${getFileType(file.name)}`">
                <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M6 2H14L18 6V18H2V2H6Z" stroke="currentColor" stroke-width="1.5"/>
                </svg>
              </div>
              <div class="file-info">
                <span class="file-name">{{ file.name }}</span>
                <span class="file-size">{{ formatFileSize(file.size) }}</span>
              </div>
              <button class="btn-remove" @click="removeFile(index)" title="Remove">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M12 4L4 12M4 4L12 12" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                </svg>
              </button>
            </div>
          </div>
        </div>

        <!-- Upload Button -->
        <div class="upload-actions">
          <button 
            class="btn btn-primary btn-upload"
            :disabled="selectedFiles.length === 0 || isUploading"
            @click="uploadMaterials"
          >
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M10 14V6M10 6L7 9M10 6L13 9" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M4 14V16C4 17.1046 4.89543 18 6 18H14C15.1046 18 16 17.1046 16 16V14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
            <span v-if="!isUploading">Upload Courseware</span>
            <span v-else>Uploading...</span>
          </button>
        </div>

        <!-- Upload Progress -->
        <div v-if="isUploading" class="upload-progress">
          <div class="progress-bar">
            <div class="progress-fill" :style="{ width: `${uploadProgress}%` }"></div>
          </div>
          <span class="progress-text">Uploading... {{ uploadProgress }}%</span>
        </div>

        <!-- Uploaded Materials List -->
        <div class="uploaded-materials-section">
          <h4>Uploaded Materials for Week {{ selectedWeek }} <span class="file-count">({{ uploadedMaterials.length + uploadedNotes.length }})</span></h4>
          
          <div v-if="uploadedMaterials.length === 0 && uploadedNotes.length === 0" class="empty-materials">
            <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M16 8H48L56 16V56H8V8H16Z" stroke="var(--gray)" stroke-width="2"/>
              <path d="M20 20H44M20 28H44M20 36H32" stroke="var(--gray)" stroke-width="2" stroke-linecap="round"/>
            </svg>
            <p>No materials uploaded yet for this week</p>
          </div>

          <div v-else class="materials-list">
            <!-- Regular Materials -->
            <div v-for="(material, index) in uploadedMaterials" :key="`material-${material.url}-${index}`" class="material-item">
              <div class="file-icon-large" :class="`file-type-${material.type}`">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M8 3H16L20 7V21H4V3H8Z" stroke="currentColor" stroke-width="1.5"/>
                  <path d="M12 11V17M9 14L12 17L15 14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
              </div>
              <div class="material-info">
                <h5 class="material-name">{{ material.title }}</h5>
                <span class="material-type-badge">{{ material.type.toUpperCase() }}</span>
              </div>
              <div class="material-actions">
                <button class="btn-action btn-ai-note" @click="openAiNoteGenerator(material)" title="AI Note">
                  <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M9 2L11 7H16L12 11L13 16L9 13L5 16L6 11L2 7H7L9 2Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
                  </svg>
                  AI Note
                </button>
                <button class="btn-action btn-view" @click="downloadMaterial(material)" title="View">
                  <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M1 9C1 9 4 3 9 3C14 3 17 9 17 9C17 9 14 15 9 15C4 15 1 9 1 9Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                    <circle cx="9" cy="9" r="2.5" stroke="currentColor" stroke-width="1.5"/>
                  </svg>
                  View
                </button>
                <button class="btn-action btn-delete-action" @click="deleteMaterial(material)" title="Delete">
                  <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M3 4H15M6 7V13M12 7V13M4 4L5 15C5 15.5523 5.44772 16 6 16H12C12.5523 16 13 15.5523 13 15L14 4M7 4V3H11V4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                  </svg>
                  Delete
                </button>
              </div>
            </div>

            <!-- Notes (displayed as Word files) -->
            <div v-for="(note, index) in uploadedNotes" :key="`note-${note.note_uuid}-${index}`" class="material-item note-item">
              <div class="file-icon-large file-type-word">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M8 3H16L20 7V21H4V3H8Z" stroke="currentColor" stroke-width="1.5"/>
                  <path d="M8 10H16M8 14H16M8 18H12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                </svg>
              </div>
              <div class="material-info">
                <h5 class="material-name">{{ note.title }}</h5>
                <span class="material-type-badge note-badge">NOTE</span>
              </div>
              <div class="material-actions">
                <button class="btn-action btn-view-note" @click="viewNote(note)" title="View Note">
                  <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M1 9C1 9 4 3 9 3C14 3 17 9 17 9C17 9 14 15 9 15C4 15 1 9 1 9Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                    <circle cx="9" cy="9" r="2.5" stroke="currentColor" stroke-width="1.5"/>
                  </svg>
                  View
                </button>
                <button class="btn-action btn-delete-action" @click="deleteNote(note)" title="Delete Note">
                  <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M3 4H15M6 7V13M12 7V13M4 4L5 15C5 15.5523 5.44772 16 6 16H12C12.5523 16 13 15.5523 13 15L14 4M7 4V3H11V4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                  </svg>
                  Delete
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Message Modal -->
    <MessageModal
      ref="messageModal"
      :type="modalType"
      :title="modalTitle"
      :message="modalMessage"
      :show-cancel="showCancelButton"
      :confirm-text="confirmText"
      :cancel-text="cancelText"
    />

    <!-- AI Note Generator Modal -->
    <div v-if="showAiNoteModal" class="preview-modal-overlay" @click="closeAiNoteModal">
      <div class="preview-modal-container ai-note-container" @click.stop>
        <div class="preview-modal-header">
          <div class="preview-file-info">
            <div class="preview-file-icon file-type-ai">
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M10 2L12 7H17L13 11L14 16L10 13L6 16L7 11L3 7H8L10 2Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
              </svg>
            </div>
            <div>
              <h3 class="preview-file-title">AI Note Generator</h3>
              <span class="preview-file-type">{{ aiNoteMaterial.title }}</span>
            </div>
          </div>
          <button class="btn-close-preview" @click="closeAiNoteModal" title="Close">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M18 6L6 18M6 6L18 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </button>
        </div>
        <div class="ai-note-body">
          <!-- Input Section -->
          <div v-if="!aiNoteGenerated" class="ai-note-input-section">
            <div class="ai-note-prompt">
              <label for="ai-prompt">Enter your prompt to generate notes:</label>
              <textarea
                id="ai-prompt"
                v-model="aiPrompt"
                placeholder="E.g., Give me a brief summary of this document, Create study notes from this material, Summarize key points..."
                rows="6"
                :disabled="isGeneratingNote"
              ></textarea>
            </div>
            <button 
              class="btn btn-primary btn-generate" 
              @click="generateAiNote"
              :disabled="!aiPrompt.trim() || isGeneratingNote"
            >
              <svg v-if="!isGeneratingNote" width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M10 2L12 7H17L13 11L14 16L10 13L6 16L7 11L3 7H8L10 2Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
              </svg>
              <svg v-else class="spinner" width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <circle cx="10" cy="10" r="8" stroke="currentColor" stroke-width="2" stroke-dasharray="50" stroke-dashoffset="25"/>
              </svg>
              <span v-if="!isGeneratingNote">Generate AI Note</span>
              <span v-else>Generating...</span>
            </button>
          </div>

          <!-- Result Section -->
          <div v-else class="ai-note-result-section">
            <div class="ai-note-content">
              <!-- Editable Title -->
              <div class="note-title-section">
                <label for="note-title">Title:</label>
                <input
                  id="note-title"
                  v-model="generatedNote.title"
                  type="text"
                  class="note-title-input"
                  placeholder="Enter note title..."
                />
              </div>

              <!-- Editable Content -->
              <div class="note-content-section">
                <label for="note-content">Content:</label>
                <textarea
                  id="note-content"
                  v-model="generatedNote.content"
                  class="note-content-textarea"
                  rows="12"
                  placeholder="Enter note content..."
                ></textarea>
              </div>

              <!-- Editable Tags -->
              <div class="note-tags-section">
                <label>Tags:</label>
                <div class="tags-editor">
                  <div class="tags-list">
                    <div v-for="(tag, index) in generatedNote.tags" :key="index" class="tag-item-editable">
                      <input
                        v-model="generatedNote.tags[index]"
                        type="text"
                        class="tag-input"
                        placeholder="Tag..."
                      />
                      <button class="btn-remove-tag" @click="removeTag(index)" title="Remove tag">
                        <svg width="14" height="14" viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg">
                          <path d="M10.5 3.5L3.5 10.5M3.5 3.5L10.5 10.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                        </svg>
                      </button>
                    </div>
                  </div>
                  <button class="btn-add-tag" @click="addTag">
                    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M8 3V13M3 8H13" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    </svg>
                    Add Tag
                  </button>
                </div>
              </div>
            </div>
            <div class="ai-note-actions">
              <button class="btn btn-primary" @click="downloadNote" :disabled="isSavingNote">
                <svg v-if="!isSavingNote" width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M9 2V12M9 12L6 9M9 12L12 9" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                  <path d="M2 12V14C2 15.1046 2.89543 16 4 16H14C15.1046 16 16 15.1046 16 14V12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                </svg>
                <svg v-else class="spinner" width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <circle cx="9" cy="9" r="7" stroke="currentColor" stroke-width="2" stroke-dasharray="44" stroke-dashoffset="22"/>
                </svg>
                <span v-if="!isSavingNote">Download Note</span>
                <span v-else>Saving...</span>
              </button>
              <button class="btn btn-secondary" @click="resetAiNote">
                <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M2 9C2 5.13401 5.13401 2 9 2C12.866 2 16 5.13401 16 9C16 12.866 12.866 16 9 16" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                  <path d="M2 9L4 7M2 9L4 11" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
                Generate New Note
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- File Preview Modal -->
    <div v-if="showPreviewModal" class="preview-modal-overlay" @click="closePreviewModal">
      <div class="preview-modal-container" @click.stop>
        <div class="preview-modal-header">
          <div class="preview-file-info">
            <div class="preview-file-icon" :class="`file-type-${previewFile.type}`">
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M6 2H14L18 6V18H2V2H6Z" stroke="currentColor" stroke-width="1.5"/>
              </svg>
            </div>
            <div>
              <h3 class="preview-file-title">{{ previewFile.title }}</h3>
              <span class="preview-file-type">{{ previewFile.type.toUpperCase() }}</span>
            </div>
          </div>
          <button class="btn-close-preview" @click="closePreviewModal" title="Close">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M18 6L6 18M6 6L18 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </button>
        </div>
        <div class="preview-modal-body">
          <div v-if="previewFile.type === 'pdf'" class="preview-content">
            <iframe :src="previewFile.url" class="preview-iframe"></iframe>
          </div>
          <div v-else-if="['image', 'jpg', 'jpeg', 'png'].includes(previewFile.type)" class="preview-content preview-image">
            <img :src="previewFile.url" :alt="previewFile.title" />
          </div>
          <div v-else class="preview-content preview-unsupported">
            <svg width="80" height="80" viewBox="0 0 80 80" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M20 10H60L70 20V70H10V10H20Z" stroke="var(--gray)" stroke-width="2.5"/>
              <path d="M25 25H55M25 35H55M25 45H40" stroke="var(--gray)" stroke-width="2.5" stroke-linecap="round"/>
            </svg>
            <h4>Preview Not Available</h4>
            <p>This file type cannot be previewed in the browser.</p>
            <p>Please download the file to view it.</p>
            <button class="btn btn-primary" @click="downloadMaterial(previewFile)">
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M10 2V14M10 14L6 10M10 14L14 10" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                <path d="M3 14V16C3 17.6569 4.34315 19 6 19H14C15.6569 19 17 17.6569 17 16V14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
              </svg>
              Download File
            </button>
          </div>
        </div>
        <div class="preview-modal-footer">
          <!-- <button class="btn btn-secondary" @click="downloadMaterial(previewFile)">
            <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M9 2V12M9 12L6 9M9 12L12 9" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M2 12V14C2 15.1046 2.89543 16 4 16H14C15.1046 16 16 15.1046 16 14V12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
            </svg>
            Download
          </button> -->
          <button class="btn btn-secondary" @click="closePreviewModal">Close</button>
        </div>
      </div>
    </div>

    <!-- Note View Modal -->
    <div v-if="showNoteViewModal" class="preview-modal-overlay" @click="closeNoteViewModal">
      <div class="preview-modal-container note-view-container" @click.stop>
        <div class="preview-modal-header">
          <div class="preview-file-info">
            <div class="preview-file-icon file-type-word">
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M6 2H14L18 6V18H2V2H6Z" stroke="currentColor" stroke-width="1.5"/>
                <path d="M6 8H14M6 11H14M6 14H10" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
            </div>
            <div>
              <h3 class="preview-file-title">{{ viewingNote.title }}</h3>
              <span class="preview-file-type">NOTE</span>
            </div>
          </div>
          <button class="btn-close-preview" @click="closeNoteViewModal" title="Close">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M18 6L6 18M6 6L18 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </button>
        </div>
        <div class="note-view-body">
          <!-- View Mode -->
          <div v-if="!isEditingNote" class="note-view-mode">
            <div class="note-view-content">
              <div class="note-content-markdown" v-html="renderMarkdown(viewingNote.content)"></div>
            </div>
            <div v-if="viewingNote.tags && viewingNote.tags.length > 0" class="note-view-tags">
              <span class="tags-label">Tags:</span>
              <span v-for="(tag, index) in viewingNote.tags" :key="index" class="tag-item-view">{{ tag }}</span>
            </div>
          </div>

          <!-- Edit Mode -->
          <div v-else class="note-edit-mode">
            <!-- Editable Title -->
            <div class="note-title-section">
              <label for="note-view-title">Title:</label>
              <input
                id="note-view-title"
                v-model="viewingNote.title"
                type="text"
                class="note-title-input"
                placeholder="Enter note title..."
              />
            </div>

            <!-- Editable Content -->
            <div class="note-content-section">
              <label for="note-view-content">Content:</label>
              <textarea
                id="note-view-content"
                v-model="viewingNote.content"
                class="note-content-textarea"
                rows="15"
                placeholder="Enter note content..."
              ></textarea>
            </div>

            <!-- Editable Tags -->
            <div class="note-tags-section">
              <label>Tags:</label>
              <div class="tags-editor">
                <div class="tags-list">
                  <div v-for="(tag, index) in viewingNote.tags" :key="index" class="tag-item-editable">
                    <input
                      v-model="viewingNote.tags[index]"
                      type="text"
                      class="tag-input"
                      placeholder="Tag..."
                    />
                    <button class="btn-remove-tag" @click="removeNoteTag(index)" title="Remove tag">
                      <svg width="14" height="14" viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <path d="M10.5 3.5L3.5 10.5M3.5 3.5L10.5 10.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                      </svg>
                    </button>
                  </div>
                </div>
                <button class="btn-add-tag" @click="addNoteTag">
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M8 3V13M3 8H13" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                  </svg>
                  Add Tag
                </button>
              </div>
            </div>
          </div>
        </div>
        <div class="preview-modal-footer">
          <button v-if="!isEditingNote" class="btn btn-primary" @click="toggleEditNote">
            <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M13 2L16 5L6 15H3V12L13 2Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            Edit
          </button>
          <button v-if="isEditingNote" class="btn btn-primary" @click="saveNoteChanges" :disabled="isSavingNoteChanges">
            <svg v-if="!isSavingNoteChanges" width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M14 2H4C2.89543 2 2 2.89543 2 4V14C2 15.1046 2.89543 16 4 16H14C15.1046 16 16 15.1046 16 14V4C16 2.89543 15.1046 2 14 2Z" stroke="currentColor" stroke-width="1.5"/>
              <path d="M12 2V6H6V2M6 16V10H12V16" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
            </svg>
            <svg v-else class="spinner" width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
              <circle cx="9" cy="9" r="7" stroke="currentColor" stroke-width="2" stroke-dasharray="44" stroke-dashoffset="22"/>
            </svg>
            <span v-if="!isSavingNoteChanges">Save Changes</span>
            <span v-else>Saving...</span>
          </button>
          <button class="btn btn-secondary" @click="closeNoteViewModal">Close</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onMounted } from 'vue'
import axios from 'axios'
import MessageModal from './MessageModal.vue'

const props = defineProps({
  courseId: {
    type: String,
    required: true
  },
  courseName: {
    type: String,
    required: true
  },
  totalWeeks: {
    type: Number,
    required: true
  }
})

// State
const selectedWeek = ref(1)
const selectedFiles = ref([])
const fileInput = ref(null)
const isDragging = ref(false)
const isUploading = ref(false)
const uploadProgress = ref(0)
const uploadedMaterials = ref([])
const allWeeksMaterials = ref([])
const uploadError = ref('')
const allWeeksNotes = ref([])
const uploadedNotes = ref([])

// Modal state
const messageModal = ref(null)
const modalType = ref('success')
const modalTitle = ref('Success')
const modalMessage = ref('')
const showCancelButton = ref(false)
const confirmText = ref('OK')
const cancelText = ref('Cancel')

// Preview modal state
const showPreviewModal = ref(false)
const previewFile = ref({
  title: '',
  type: '',
  url: ''
})

// Note view modal state
const showNoteViewModal = ref(false)
const isEditingNote = ref(false)
const isSavingNoteChanges = ref(false)
const viewingNote = ref({
  note_uuid: '',
  title: '',
  content: '',
  tags: [],
  url_file_name: ''
})

// AI Note modal state
const showAiNoteModal = ref(false)
const aiNoteMaterial = ref({
  title: '',
  type: '',
  url: '',
  week_id: ''
})
const aiPrompt = ref('')
const isGeneratingNote = ref(false)
const aiNoteGenerated = ref(false)
const isSavingNote = ref(false)
const generatedNote = ref({
  title: '',
  content: '',
  tags: []
})

// Load materials on mount
onMounted(() => {
  loadMaterials()
})

// Methods
const showMessage = (type, title, message, onConfirm = null, onCancel = null, showCancel = false) => {
  modalType.value = type
  modalTitle.value = title
  modalMessage.value = message
  showCancelButton.value = showCancel
  
  if (type === 'warning' && showCancel) {
    confirmText.value = 'Confirm'
    cancelText.value = 'Cancel'
  } else {
    confirmText.value = 'OK'
    cancelText.value = 'Cancel'
  }
  
  messageModal.value.show(onConfirm, onCancel)
}

const selectWeek = (week) => {
  selectedWeek.value = week
  console.log('Selected week changed to:', week)
  // Filter materials for the selected week
  filterMaterialsForWeek(week)
  // Load notes for the selected week
  loadNotes()
}

const triggerFileUpload = () => {
  fileInput.value.click()
}

const handleFileSelect = (event) => {
  const files = Array.from(event.target.files)
  addFiles(files)
  event.target.value = '' // Reset input
}

const handleDrop = (event) => {
  isDragging.value = false
  const files = Array.from(event.dataTransfer.files)
  addFiles(files)
}

const addFiles = (files) => {
  files.forEach(file => {
    // Validate file size (100MB max)
    if (file.size > 100 * 1024 * 1024) {
      alert(`File ${file.name} is too large. Maximum size is 100MB.`)
      return
    }

    selectedFiles.value.push(file)
  })
}

const removeFile = (index) => {
  selectedFiles.value.splice(index, 1)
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

const uploadMaterials = async () => {
  if (selectedFiles.value.length === 0) {
    return
  }

  isUploading.value = true
  uploadProgress.value = 0
  uploadError.value = ''

  try {
    const token = localStorage.getItem('token')

    if (!token) {
      throw new Error('Please login first')
    }

    // Decode JWT token to get user_id
    const payload = JSON.parse(atob(token.split('.')[1]))
    const userId = payload.sub || payload.user_id || payload.id
    
    if (!userId) {
      throw new Error('Unable to retrieve user ID from token')
    }

    // Prepare materials array
    const materials = []
    const totalFiles = selectedFiles.value.length

    // Upload each file
    for (let i = 0; i < selectedFiles.value.length; i++) {
      const file = selectedFiles.value[i]
      
      // Update progress (each file takes a portion of total progress)
      const baseProgress = (i / totalFiles) * 90 // First 90% for file uploads
      uploadProgress.value = Math.floor(baseProgress)

      console.log(`Uploading file ${i + 1}/${totalFiles}: ${file.name}`)

      try {
        // Step 1: Get upload URL
        const res = await axios.post("/api/file_upload", {
          file_name: file.name,
          class_id: props.courseId.toString(),
          user_id: userId.toString(),
          description: "courseware",
        }, {
          headers: { Authorization: `Bearer ${token}` }
        })

        console.log('Upload URL obtained successfully:', res.data.file_upload_url)
        const uploadUrl = res.data.file_upload_url

        console.log("res data", res.data)

        // Step 2: Upload file to the URL using PUT method
        await axios.put(uploadUrl, file, {
          headers: {
            'Content-Type': file.type || 'application/octet-stream'
          }
        })

        console.log(`File ${file.name} uploaded successfully`)

        // Extract actual file URL from upload URL (remove query parameters)
        const fileUrl = uploadUrl.split('/')[0]

        // Get file name (without extension) and file type
        const fileName = file.name.substring(0, file.name.lastIndexOf('.')) || file.name
        const fileType = getFileType(file.name)

        // Add to materials array
        materials.push({
          url: res.data.file_name,
          title: fileName,
          type: fileType
        })

        console.log("materials", materials)

        // Update progress
        uploadProgress.value = Math.floor(((i + 1) / totalFiles) * 90)

      } catch (error) {
        console.error(`Failed to upload file ${file.name}:`, error)
        throw new Error(`Failed to upload file "${file.name}": ${error.message}`)
      }
    }

    // Step 3: Call insert material API
    uploadProgress.value = 95
    console.log('Calling insert_material_to_week API')

    const insertRes = await axios.post("/api/insert_material_to_week", {
      course_id: props.courseId.toString(),
      week_id: selectedWeek.value.toString(),
      week_title: "",
      material: materials
    }, {
      headers: { 
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    console.log('Materials inserted successfully:', insertRes.data)

    // Upload complete
    uploadProgress.value = 100

    // Reload materials from API
    await loadMaterials()

    // Reset form
    selectedFiles.value = []
    uploadProgress.value = 0

    // Show success message
    showMessage(
      'success',
      'Upload Successful',
      `Successfully uploaded ${materials.length} file${materials.length > 1 ? 's' : ''} to Week ${selectedWeek.value}.`
    )
    console.log('Materials uploaded successfully for Week', selectedWeek.value)

  } catch (error) {
    console.error('Upload failed:', error)
    uploadError.value = error.message || 'Upload failed, please try again'
    
    // Show error message
    showMessage(
      'error',
      'Upload Failed',
      uploadError.value
    )
  } finally {
    isUploading.value = false
    // If there's an error, keep progress displayed, otherwise reset to zero
    if (!uploadError.value) {
      setTimeout(() => {
        uploadProgress.value = 0
      }, 1000)
    }
  }
}

// Load all materials from API
const loadMaterials = async () => {
  try {
    const token = localStorage.getItem('token')
    
    if (!token) {
      console.error('No token found')
      return
    }

    const response = await axios.post('/api/select_materials_by_course_id', {
      course_id: props.courseId
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    if (response.data.code === '20000') {
      allWeeksMaterials.value = response.data.weeks || []
      console.log('Materials loaded successfully:', allWeeksMaterials.value)
      // Filter materials for the currently selected week
      filterMaterialsForWeek(selectedWeek.value)
    }

    // Also load notes
    await loadNotes()
  } catch (error) {
    console.error('Failed to load materials:', error)
  }
}

// Load all notes from API
const loadNotes = async () => {
  try {
    const token = localStorage.getItem('token')
    
    if (!token) {
      console.error('No token found')
      return
    }

    // Decode JWT token to get user_id
    const payload = JSON.parse(atob(token.split('.')[1]))
    const userId = payload.sub || payload.user_id || payload.id
    
    if (!userId) {
      console.error('Unable to retrieve user ID from token')
      return
    }

    const response = await axios.post('/api/select_note_by_course_week_id', {
      user_id: userId.toString(),
      course_id: props.courseId,
      week_id: selectedWeek.value.toString()
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    if (response.data.code === '20000') {
      uploadedNotes.value = response.data.data || []
      console.log('Notes loaded successfully:', uploadedNotes.value)
    }
  } catch (error) {
    console.error('Failed to load notes:', error)
  }
}

// Filter materials for the selected week
const filterMaterialsForWeek = (week) => {
  const weekData = allWeeksMaterials.value.find(w => w.week_id === week.toString())
  
  if (!weekData || !weekData.materials) {
    uploadedMaterials.value = []
    return
  }

  // materials is now a direct array of objects, not nested arrays
  uploadedMaterials.value = weekData.materials.map(file => ({
    ...file,
    week_id: weekData.week_id
  }))

  console.log('Filtered materials for week', week, ':', uploadedMaterials.value)
}

const deleteMaterial = (material) => {
  // Show confirmation dialog
  const confirmDelete = async () => {
    try {
      const token = localStorage.getItem('token')
      
      if (!token) {
        throw new Error('Please login first')
      }

      // Call delete API
      const response = await axios.post('/api/delete_material_from_week', {
        course_id: props.courseId,
        week_id: material.week_id,
        url: material.url
      }, {
        headers: {
          Authorization: `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      })

      console.log('Delete response:', response.data)

      // Reload materials after deletion
      await loadMaterials()

      // Show success message
      showMessage(
        'success',
        'Delete Successful',
        `Successfully deleted "${material.title}".`
      )
    } catch (error) {
      console.error('Failed to delete material:', error)
      showMessage(
        'error',
        'Delete Failed',
        error.message || 'Failed to delete material, please try again'
      )
    }
  }

  // Show warning modal with confirm and cancel buttons
  showMessage(
    'warning',
    'Confirm Delete',
    `Are you sure you want to delete "${material.title}"? This action cannot be undone.`,
    confirmDelete,
    null,
    true
  )
}

// Open AI Note Generator
const openAiNoteGenerator = (material) => {
  aiNoteMaterial.value = {
    title: material.title,
    type: material.type,
    url: material.url,
    week_id: material.week_id
  }
  aiPrompt.value = ''
  aiNoteGenerated.value = false
  generatedNote.value = {
    title: '',
    content: '',
    tags: []
  }
  showAiNoteModal.value = true
  console.log('Opening AI Note Generator for:', material)
}

// Generate AI Note
const generateAiNote = async () => {
  if (!aiPrompt.value.trim()) {
    return
  }

  isGeneratingNote.value = true

  try {
    const token = localStorage.getItem('token')
    
    if (!token) {
      throw new Error('Please login first')
    }

    // Decode JWT token to get user_id
    const payload = JSON.parse(atob(token.split('.')[1]))
    const userId = payload.sub || payload.user_id || payload.id
    
    if (!userId) {
      throw new Error('Unable to retrieve user ID from token')
    }

    // Call AI generate note API
    const response = await axios.post('/api/ai_generate_note', {
      user_id: userId.toString(),
      course_id: props.courseId.toString(),
      week_id: aiNoteMaterial.value.week_id.toString(),
      url: aiNoteMaterial.value.url,
      content: aiPrompt.value
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    console.log('AI Note generated:', response.data)

    // Extract note from response
    if (response.data && response.data.note) {
      generatedNote.value = {
        title: response.data.note.title || 'Generated Note',
        content: response.data.note.content || '',
        tags: response.data.note.tags || []
      }
      aiNoteGenerated.value = true
    } else {
      throw new Error('Invalid response format from AI')
    }

  } catch (error) {
    console.error('Failed to generate AI note:', error)
    showMessage(
      'error',
      'Generation Failed',
      error.message || 'Failed to generate AI note, please try again'
    )
  } finally {
    isGeneratingNote.value = false
  }
}

// Reset AI Note (generate new)
const resetAiNote = () => {
  aiPrompt.value = ''
  aiNoteGenerated.value = false
  generatedNote.value = {
    title: '',
    content: '',
    tags: []
  }
}

// Add a new tag
const addTag = () => {
  generatedNote.value.tags.push('')
}

// Remove a tag
const removeTag = (index) => {
  generatedNote.value.tags.splice(index, 1)
}

// Close AI Note Modal
const closeAiNoteModal = () => {
  showAiNoteModal.value = false
  // Reset after a short delay to avoid visual glitch
  setTimeout(() => {
    aiPrompt.value = ''
    aiNoteGenerated.value = false
    generatedNote.value = {
      title: '',
      content: '',
      tags: []
    }
  }, 300)
}

// Download Note (Save to database)
const downloadNote = async () => {
  // Validate required fields
  if (!generatedNote.value.title.trim()) {
    showMessage(
      'error',
      'Validation Error',
      'Please enter a title for the note'
    )
    return
  }

  if (!generatedNote.value.content.trim()) {
    showMessage(
      'error',
      'Validation Error',
      'Please enter content for the note'
    )
    return
  }

  isSavingNote.value = true

  try {
    const token = localStorage.getItem('token')
    
    if (!token) {
      throw new Error('Please login first')
    }

    // Decode JWT token to get user_id
    const payload = JSON.parse(atob(token.split('.')[1]))
    const userId = payload.sub || payload.user_id || payload.id
    
    if (!userId) {
      throw new Error('Unable to retrieve user ID from token')
    }

    // Filter out empty tags
    const filteredTags = generatedNote.value.tags.filter(tag => tag.trim() !== '')

    // Call insert note API
    const response = await axios.post('/api/insert_note', {
      note_uuid: '',  // Empty for insert
      title: generatedNote.value.title.trim(),
      content: generatedNote.value.content.trim(),
      tags: filteredTags,
      user_id: userId.toString(),
      course_id: props.courseId.toString(),
      week_id: aiNoteMaterial.value.week_id.toString(),
      url_file_name: aiNoteMaterial.value.url
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    console.log("dataaaaaaaa", response)

    console.log('Note saved successfully:', response.data)

    // Reload notes to update the uploaded materials section
    await loadNotes()

    // Show success message
    showMessage(
      'success',
      'Note Saved',
      'Your AI-generated note has been saved successfully!'
    )

    // Close modal after short delay
    setTimeout(() => {
      closeAiNoteModal()
    }, 1500)

  } catch (error) {
    console.error('Failed to save note:', error)
    showMessage(
      'error',
      'Save Failed',
      error.message || 'Failed to save the note, please try again'
    )
  } finally {
    isSavingNote.value = false
  }
}


// Close preview modal
const closePreviewModal = () => {
  showPreviewModal.value = false
}

// View note in modal
const viewNote = (note) => {
  viewingNote.value = {
    note_uuid: note.note_uuid,
    title: note.title,
    content: note.content,
    tags: note.tags || [],
    url_file_name: note.url_file_name
  }
  isEditingNote.value = false
  showNoteViewModal.value = true
  console.log('Viewing note:', note)
}

// Delete note
const deleteNote = (note) => {
  // Show confirmation dialog
  const confirmDelete = async () => {
    try {
      const token = localStorage.getItem('token')
      
      if (!token) {
        throw new Error('Please login first')
      }

      // Call delete note API
      const response = await axios.post('/api/delete_note_by_uuid', {
        note_uuid: note.note_uuid
      }, {
        headers: {
          Authorization: `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      })

      console.log('Delete note response:', response.data)

      // Reload notes after deletion
      await loadNotes()

      // Show success message
      showMessage(
        'success',
        'Delete Successful',
        `Successfully deleted "${note.title}".`
      )
    } catch (error) {
      console.error('Failed to delete note:', error)
      showMessage(
        'error',
        'Delete Failed',
        error.message || 'Failed to delete note, please try again'
      )
    }
  }

  // Show warning modal with confirm and cancel buttons
  showMessage(
    'warning',
    'Confirm Delete',
    `Are you sure you want to delete "${note.title}"? This action cannot be undone.`,
    confirmDelete,
    null,
    true
  )
}

// Toggle edit mode for note
const toggleEditNote = () => {
  isEditingNote.value = !isEditingNote.value
}

// Add a tag to viewing note
const addNoteTag = () => {
  viewingNote.value.tags.push('')
}

// Remove a tag from viewing note
const removeNoteTag = (index) => {
  viewingNote.value.tags.splice(index, 1)
}

// Save note changes
const saveNoteChanges = async () => {
  // Validate required fields
  if (!viewingNote.value.title.trim()) {
    showMessage(
      'error',
      'Validation Error',
      'Please enter a title for the note'
    )
    return
  }

  if (!viewingNote.value.content.trim()) {
    showMessage(
      'error',
      'Validation Error',
      'Please enter content for the note'
    )
    return
  }

  isSavingNoteChanges.value = true

  try {
    const token = localStorage.getItem('token')
    
    if (!token) {
      throw new Error('Please login first')
    }

    // Decode JWT token to get user_id
    const payload = JSON.parse(atob(token.split('.')[1]))
    const userId = payload.sub || payload.user_id || payload.id
    
    if (!userId) {
      throw new Error('Unable to retrieve user ID from token')
    }

    // Filter out empty tags
    const filteredTags = viewingNote.value.tags.filter(tag => tag.trim() !== '')

    // Call insert note API (with note_uuid for update)
    const response = await axios.post('/api/insert_note', {
      note_uuid: viewingNote.value.note_uuid,  // Not empty for update
      title: viewingNote.value.title.trim(),
      content: viewingNote.value.content.trim(),
      tags: filteredTags,
      user_id: userId.toString(),
      course_id: props.courseId.toString(),
      week_id: selectedWeek.value.toString(),
      url_file_name: viewingNote.value.url_file_name
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    console.log("modify the note", response)

    console.log('Note updated successfully:', response.data)

    // Reload notes to get updated data
    await loadNotes()

    // Exit edit mode
    isEditingNote.value = false

    // Show success message
    showMessage(
      'success',
      'Changes Saved',
      'Your note has been updated successfully!'
    )

  } catch (error) {
    console.error('Failed to save note changes:', error)
    showMessage(
      'error',
      'Save Failed',
      error.message || 'Failed to save changes, please try again'
    )
  } finally {
    isSavingNoteChanges.value = false
  }
}

// Close note view modal
const closeNoteViewModal = () => {
  showNoteViewModal.value = false
  isEditingNote.value = false
}

// Render markdown content (simple conversion)
const renderMarkdown = (content) => {
  if (!content) return ''
  
  // Simple markdown rendering
  let html = content
    // Headers
    .replace(/^### (.*$)/gim, '<h3>$1</h3>')
    .replace(/^## (.*$)/gim, '<h2>$1</h2>')
    .replace(/^# (.*$)/gim, '<h1>$1</h1>')
    // Bold
    .replace(/\*\*(.*)\*\*/gim, '<strong>$1</strong>')
    // Italic
    .replace(/\*(.*)\*/gim, '<em>$1</em>')
    // Lists
    .replace(/^\- (.*$)/gim, '<li>$1</li>')
    .replace(/^\* (.*$)/gim, '<li>$1</li>')
    // Line breaks
    .replace(/\n$/gim, '<br />')
  
  return html
}

// Download material
const downloadMaterial = async (material) => {
  try {
    const token = localStorage.getItem('token')
    
    if (!token) {
      throw new Error('Please login first')
    }

    // Call file download API to get the download URL
    const response = await axios.post('/api/file_download', {
      file_name: material.url
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    })

    console.log('Download URL obtained:', response.data)

    // Get the download URL from the response
    const downloadUrl = response.data.file_download_url

    if (!downloadUrl) {
      throw new Error('Download URL not found in response')
    }

    // Create a temporary anchor element to trigger download
    const link = document.createElement('a')
    link.href = downloadUrl
    
    // Extract filename from URL or use title
    const urlParts = material.url.split('/')
    const fileName = urlParts[urlParts.length - 1] || `${material.title}.${material.type}`
    
    link.download = fileName
    link.target = '_blank'
    
    // Append to body, click, and remove
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    
    console.log('Downloading material:', material)
  } catch (error) {
    console.error('Failed to download material:', error)
    showMessage(
      'error',
      'Download Failed',
      error.message || 'Failed to download the file, please try again'
    )
  }
}

</script>

<style scoped>
.course-management {
  display: flex;
  flex-direction: column;
  gap: 24px;
  height: 100%;
  padding: 24px;
}

/* Week Selector */
.week-selector {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.week-selector-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.week-selector-header h3 {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0;
}

.week-count {
  font-size: 13px;
  color: var(--text-light);
  background: var(--lighter-blue);
  padding: 4px 12px;
  border-radius: 12px;
  font-weight: 500;
}

.week-buttons {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.week-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  background: var(--lighter-blue);
  border: 2px solid transparent;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  color: var(--text-dark);
  cursor: pointer;
  transition: all 0.3s ease;
}

.week-btn:hover {
  background: var(--light-blue);
  border-color: var(--primary-blue);
}

.week-btn.active {
  background: var(--primary-blue);
  color: white;
  border-color: var(--primary-blue);
}

.week-btn svg {
  flex-shrink: 0;
}

/* Content Area */
.content-area {
  flex: 1;
  background: white;
  border-radius: 12px;
  overflow-y: auto;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.upload-container {
  padding: 32px;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.upload-header h3 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0 0 8px 0;
}

.upload-description {
  font-size: 14px;
  color: var(--text-light);
  margin: 0;
}

/* Upload Zone */
.upload-zone {
  border: 2px dashed var(--gray);
  border-radius: 12px;
  padding: 48px 20px;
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

/* Selected Files */
.selected-files-section h4 {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0 0 12px 0;
}

.file-count {
  font-size: 13px;
  color: var(--text-light);
  font-weight: 500;
}

.selected-files-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.selected-file-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: var(--lighter-blue);
  border-radius: 8px;
  transition: all 0.3s ease;
}

.selected-file-item:hover {
  background: var(--light-blue);
}

.file-icon {
  width: 40px;
  height: 40px;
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

.file-info {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.file-name {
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

.btn-remove {
  width: 32px;
  height: 32px;
  border: none;
  background: rgba(220, 53, 69, 0.1);
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: var(--danger);
  transition: all 0.3s ease;
  flex-shrink: 0;
}

.btn-remove:hover {
  background: var(--danger);
  color: white;
}

/* Upload Actions */
.upload-actions {
  display: flex;
  justify-content: center;
}

.btn-upload {
  min-width: 200px;
  padding: 14px 28px;
  font-size: 15px;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 8px;
  justify-content: center;
}

.btn-upload:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Upload Progress */
.upload-progress {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 16px;
  background: var(--lighter-blue);
  border-radius: 8px;
}

.progress-bar {
  height: 8px;
  background: var(--gray);
  border-radius: 4px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: var(--primary-blue);
  transition: width 0.3s ease;
}

.progress-text {
  font-size: 13px;
  color: var(--primary-blue);
  font-weight: 600;
  text-align: center;
}

/* Uploaded Materials */
.uploaded-materials-section h4 {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0 0 16px 0;
  padding-top: 24px;
  border-top: 2px solid var(--gray);
}

.empty-materials {
  text-align: center;
  padding: 60px 20px;
  color: var(--text-light);
}

.empty-materials p {
  margin: 16px 0 0;
  font-size: 14px;
}

.materials-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.material-item {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 16px;
  background: var(--lighter-blue);
  border: 2px solid transparent;
  border-radius: 12px;
  transition: all 0.3s ease;
}

.material-item:hover {
  background: white;
  border-color: var(--primary-blue);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.file-icon-large {
  width: 56px;
  height: 56px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.material-info {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.material-name {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.material-type-badge {
  display: inline-block;
  padding: 3px 10px;
  background: var(--primary-blue);
  color: white;
  border-radius: 6px;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.5px;
  width: fit-content;
}

.material-actions {
  display: flex;
  gap: 8px;
  flex-shrink: 0;
}

.btn-action {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 10px 14px;
  border: none;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  white-space: nowrap;
}

.btn-ai-note {
  background: rgba(156, 39, 176, 0.1);
  color: #9C27B0;
}

.btn-ai-note:hover {
  background: #9C27B0;
  color: white;
}

.btn-view {
  background: rgba(76, 175, 80, 0.1);
  color: #4CAF50;
}

.btn-view:hover {
  background: #4CAF50;
  color: white;
}

.btn-delete-action {
  background: rgba(220, 53, 69, 0.1);
  color: var(--danger);
}

.btn-delete-action:hover {
  background: var(--danger);
  color: white;
}

.btn-view-note {
  background: rgba(33, 150, 243, 0.1);
  color: #2196F3;
}

.btn-view-note:hover {
  background: #2196F3;
  color: white;
}

.note-badge {
  background: #2196F3 !important;
}

.note-item {
  border-left: 4px solid #2196F3;
}

/* File Preview Modal */
.preview-modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.75);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
  animation: fadeIn 0.2s ease-out;
}

.preview-modal-container {
  background: white;
  border-radius: 16px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
  width: 90%;
  max-width: 1200px;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  animation: slideIn 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

.preview-modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 24px;
  border-bottom: 2px solid var(--gray);
  background: var(--lighter-blue);
}

.preview-file-info {
  display: flex;
  align-items: center;
  gap: 16px;
}

.preview-file-icon {
  width: 48px;
  height: 48px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.preview-file-title {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0 0 4px 0;
}

.preview-file-type {
  display: inline-block;
  padding: 3px 10px;
  background: white;
  color: var(--primary-blue);
  border-radius: 6px;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.5px;
}

.btn-close-preview {
  width: 40px;
  height: 40px;
  border: none;
  background: white;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: var(--text-dark);
  transition: all 0.3s ease;
}

.btn-close-preview:hover {
  background: var(--danger);
  color: white;
}

.preview-modal-body {
  flex: 1;
  overflow: hidden;
  position: relative;
  background: #f5f5f5;
}

.preview-content {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.preview-iframe {
  width: 100%;
  height: 100%;
  border: none;
}

.preview-image {
  padding: 20px;
}

.preview-image img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.preview-unsupported {
  flex-direction: column;
  gap: 16px;
  padding: 60px 20px;
  text-align: center;
}

.preview-unsupported h4 {
  font-size: 20px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0;
}

.preview-unsupported p {
  font-size: 14px;
  color: var(--text-light);
  margin: 4px 0;
}

.preview-modal-footer {
  display: flex;
  gap: 12px;
  padding: 20px 24px;
  border-top: 2px solid var(--gray);
  justify-content: flex-end;
  background: white;
}

.btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 24px;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary {
  background: var(--primary-blue);
  color: white;
}

.btn-primary:hover {
  background: var(--dark-blue);
}

.btn-secondary {
  background: var(--lighter-blue);
  color: var(--text-dark);
}

.btn-secondary:hover {
  background: var(--light-blue);
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes slideIn {
  from { opacity: 0; transform: scale(0.95) translateY(-20px); }
  to { opacity: 1; transform: scale(1) translateY(0); }
}

/* AI Note Modal Styles */
.file-type-ai {
  background: #9C27B0;
  color: white;
}

.ai-note-container {
  max-width: 800px;
}

.ai-note-body {
  flex: 1;
  overflow-y: auto;
  padding: 32px;
  background: white;
}

.ai-note-input-section {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.ai-note-prompt {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.ai-note-prompt label {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-dark);
}

.ai-note-prompt textarea {
  width: 100%;
  padding: 16px;
  border: 2px solid var(--gray);
  border-radius: 8px;
  font-size: 14px;
  font-family: inherit;
  resize: vertical;
  transition: border-color 0.3s ease;
}

.ai-note-prompt textarea:focus {
  outline: none;
  border-color: #9C27B0;
}

.ai-note-prompt textarea:disabled {
  background: #f5f5f5;
  cursor: not-allowed;
}

.btn-generate {
  align-self: center;
  min-width: 200px;
  padding: 14px 28px;
  font-size: 15px;
}

.btn-generate:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.spinner {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.ai-note-result-section {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.ai-note-content {
  display: flex;
  flex-direction: column;
  gap: 24px;
  padding: 24px;
  background: white;
  border-radius: 12px;
}

/* Editable Title Section */
.note-title-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.note-title-section label {
  font-size: 14px;
  font-weight: 600;
  color: #9C27B0;
}

.note-title-input {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #9C27B0;
  border-radius: 8px;
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  font-family: inherit;
  transition: border-color 0.3s ease;
}

.note-title-input:focus {
  outline: none;
  border-color: #7B1FA2;
  box-shadow: 0 0 0 3px rgba(156, 39, 176, 0.1);
}

/* Editable Content Section */
.note-content-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.note-content-section label {
  font-size: 14px;
  font-weight: 600;
  color: #9C27B0;
}

.note-content-textarea {
  width: 100%;
  padding: 16px;
  border: 2px solid #9C27B0;
  border-radius: 8px;
  font-size: 15px;
  line-height: 1.8;
  color: var(--text-dark);
  font-family: inherit;
  resize: vertical;
  transition: border-color 0.3s ease;
  min-height: 200px;
}

.note-content-textarea:focus {
  outline: none;
  border-color: #7B1FA2;
  box-shadow: 0 0 0 3px rgba(156, 39, 176, 0.1);
}

/* Editable Tags Section */
.note-tags-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.note-tags-section label {
  font-size: 14px;
  font-weight: 600;
  color: #9C27B0;
}

.tags-editor {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.tags-list {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.tag-item-editable {
  display: flex;
  align-items: center;
  gap: 4px;
  background: rgba(156, 39, 176, 0.1);
  border: 2px solid #9C27B0;
  border-radius: 20px;
  padding: 4px 8px 4px 12px;
  transition: all 0.3s ease;
}

.tag-item-editable:focus-within {
  background: white;
  box-shadow: 0 0 0 3px rgba(156, 39, 176, 0.1);
}

.tag-input {
  border: none;
  background: transparent;
  padding: 4px 8px;
  font-size: 13px;
  font-weight: 600;
  color: #9C27B0;
  font-family: inherit;
  min-width: 60px;
  max-width: 150px;
}

.tag-input:focus {
  outline: none;
}

.tag-input::placeholder {
  color: #9C27B0;
  opacity: 0.5;
}

.btn-remove-tag {
  width: 20px;
  height: 20px;
  border: none;
  background: rgba(220, 53, 69, 0.1);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: var(--danger);
  transition: all 0.3s ease;
  flex-shrink: 0;
}

.btn-remove-tag:hover {
  background: var(--danger);
  color: white;
}

.btn-add-tag {
  align-self: flex-start;
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  border: 2px dashed #9C27B0;
  background: rgba(156, 39, 176, 0.05);
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  color: #9C27B0;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-add-tag:hover {
  background: rgba(156, 39, 176, 0.1);
  border-style: solid;
}

.ai-note-actions {
  display: flex;
  justify-content: center;
  gap: 12px;
  flex-wrap: wrap;
}

.ai-note-actions .btn {
  min-width: 180px;
  flex: 1;
  max-width: 250px;
}

/* Responsive */
@media (max-width: 768px) {
  .course-management {
    padding: 16px;
  }

  .upload-container {
    padding: 20px;
  }

  .material-item {
    flex-direction: column;
    align-items: flex-start;
  }

  .file-icon-large {
    width: 48px;
    height: 48px;
  }

  .material-actions {
    width: 100%;
    flex-direction: column;
  }

  .btn-action {
    width: 100%;
    justify-content: center;
  }

  .btn-upload {
    width: 100%;
  }

  .preview-modal-container {
    width: 95%;
    max-height: 95vh;
  }

  .preview-modal-header {
    padding: 16px;
  }

  .preview-file-info {
    gap: 12px;
  }

  .preview-file-icon {
    width: 40px;
    height: 40px;
  }

  .preview-file-title {
    font-size: 16px;
  }

  .preview-modal-footer {
    padding: 16px;
    flex-direction: column;
  }

  .preview-modal-footer .btn {
    width: 100%;
    justify-content: center;
  }

  .ai-note-container {
    width: 95%;
  }

  .ai-note-body {
    padding: 20px;
  }

  .btn-generate {
    width: 100%;
  }

  .ai-note-actions {
    flex-direction: column;
  }

  .ai-note-actions .btn {
    width: 100%;
    max-width: none;
  }

  .tags-list {
    flex-direction: column;
  }

  .tag-item-editable {
    width: 100%;
  }

  .tag-input {
    flex: 1;
    max-width: none;
  }

  .btn-add-tag {
    width: 100%;
    justify-content: center;
  }
}

/* Note View Modal Styles */
.note-view-container {
  max-width: 900px;
}

.note-view-body {
  flex: 1;
  overflow-y: auto;
  padding: 32px;
  background: white;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.note-view-mode {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.note-edit-mode {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.note-view-content {
  flex: 1;
}

.note-content-markdown {
  line-height: 1.8;
  color: var(--text-dark);
}

.note-content-markdown h1 {
  font-size: 28px;
  font-weight: 700;
  color: var(--text-dark);
  margin: 24px 0 16px 0;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--primary-blue);
}

.note-content-markdown h2 {
  font-size: 22px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 20px 0 12px 0;
}

.note-content-markdown h3 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  margin: 16px 0 8px 0;
}

.note-content-markdown strong {
  font-weight: 600;
  color: var(--text-dark);
}

.note-content-markdown em {
  font-style: italic;
}

.note-content-markdown li {
  margin-left: 24px;
  margin-bottom: 8px;
}

.note-content-markdown p {
  margin-bottom: 12px;
}

.note-view-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  padding-top: 16px;
  border-top: 2px solid var(--gray);
}

.tag-item-view {
  display: inline-block;
  padding: 6px 12px;
  background: #2196F3;
  color: white;
  border-radius: 16px;
  font-size: 12px;
  font-weight: 600;
}

/* Edit mode styles in note view */
.note-view-body .note-title-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.note-view-body .note-title-section label {
  font-size: 14px;
  font-weight: 600;
  color: #2196F3;
}

.note-view-body .note-title-input {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #2196F3;
  border-radius: 8px;
  font-size: 18px;
  font-weight: 600;
  color: var(--text-dark);
  font-family: inherit;
  transition: border-color 0.3s ease;
}

.note-view-body .note-title-input:focus {
  outline: none;
  border-color: #1976D2;
  box-shadow: 0 0 0 3px rgba(33, 150, 243, 0.1);
}

.note-view-body .note-content-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.note-view-body .note-content-section label {
  font-size: 14px;
  font-weight: 600;
  color: #2196F3;
}

.note-view-body .note-content-textarea {
  width: 100%;
  padding: 16px;
  border: 2px solid #2196F3;
  border-radius: 8px;
  font-size: 15px;
  line-height: 1.8;
  color: var(--text-dark);
  font-family: inherit;
  resize: vertical;
  transition: border-color 0.3s ease;
  min-height: 300px;
}

.note-view-body .note-content-textarea:focus {
  outline: none;
  border-color: #1976D2;
  box-shadow: 0 0 0 3px rgba(33, 150, 243, 0.1);
}

.note-view-body .note-tags-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.note-view-body .note-tags-section label {
  font-size: 14px;
  font-weight: 600;
  color: #2196F3;
}

.note-view-body .tags-editor {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.note-view-body .tags-list {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.note-view-body .tag-item-editable {
  display: flex;
  align-items: center;
  gap: 4px;
  background: rgba(33, 150, 243, 0.1);
  border: 2px solid #2196F3;
  border-radius: 20px;
  padding: 4px 8px 4px 12px;
  transition: all 0.3s ease;
}

.note-view-body .tag-item-editable:focus-within {
  background: white;
  box-shadow: 0 0 0 3px rgba(33, 150, 243, 0.1);
}

.note-view-body .tag-input {
  border: none;
  background: transparent;
  padding: 4px 8px;
  font-size: 13px;
  font-weight: 600;
  color: #2196F3;
  font-family: inherit;
  min-width: 60px;
  max-width: 150px;
}

.note-view-body .tag-input:focus {
  outline: none;
}

.note-view-body .tag-input::placeholder {
  color: #2196F3;
  opacity: 0.5;
}

.note-view-body .btn-remove-tag {
  width: 20px;
  height: 20px;
  border: none;
  background: rgba(220, 53, 69, 0.1);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: var(--danger);
  transition: all 0.3s ease;
  flex-shrink: 0;
}

.note-view-body .btn-remove-tag:hover {
  background: var(--danger);
  color: white;
}

.note-view-body .btn-add-tag {
  align-self: flex-start;
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  border: 2px dashed #2196F3;
  background: rgba(33, 150, 243, 0.05);
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  color: #2196F3;
  cursor: pointer;
  transition: all 0.3s ease;
}

.note-view-body .btn-add-tag:hover {
  background: rgba(33, 150, 243, 0.1);
  border-style: solid;
}

@media (max-width: 768px) {
  .note-view-container {
    width: 95%;
    max-height: 95vh;
  }

  .note-view-body {
    padding: 20px;
  }

  .note-view-body .tags-list {
    flex-direction: column;
  }

  .note-view-body .tag-item-editable {
    width: 100%;
  }

  .note-view-body .tag-input {
    flex: 1;
    max-width: none;
  }

  .note-view-body .btn-add-tag {
    width: 100%;
    justify-content: center;
  }
}
</style>

