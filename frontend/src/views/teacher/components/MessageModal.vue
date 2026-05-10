<template>
  <Transition name="modal">
    <div v-if="isVisible" class="modal-overlay" @click="close">
      <div class="modal-container" @click.stop>
        <div class="modal-header" :class="typeClass">
          <div class="modal-icon">
            <svg v-if="type === 'success'" width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
              <circle cx="24" cy="24" r="22" stroke="currentColor" stroke-width="3"/>
              <path d="M14 24L20 30L34 16" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <svg v-else-if="type === 'error'" width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
              <circle cx="24" cy="24" r="22" stroke="currentColor" stroke-width="3"/>
              <path d="M16 16L32 32M32 16L16 32" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>
            </svg>
            <svg v-else-if="type === 'warning'" width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M24 4L44 40H4L24 4Z" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/>
              <path d="M24 18V28M24 32V34" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>
            </svg>
            <svg v-else width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
              <circle cx="24" cy="24" r="22" stroke="currentColor" stroke-width="3"/>
              <path d="M24 14V26M24 30V34" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>
            </svg>
          </div>
          <h3 class="modal-title">{{ title }}</h3>
        </div>
        
        <div class="modal-body">
          <p class="modal-message">{{ message }}</p>
        </div>
        
        <div class="modal-footer">
          <button v-if="showCancel" class="btn btn-secondary" @click="handleCancel">
            {{ cancelText }}
          </button>
          <button class="btn btn-primary" @click="handleConfirm">
            {{ confirmText }}
          </button>
        </div>
      </div>
    </div>
  </Transition>
</template>

<script setup>
import { ref, computed } from 'vue'

const props = defineProps({
  type: {
    type: String,
    default: 'info', // 'success', 'error', 'warning', 'info'
    validator: (value) => ['success', 'error', 'warning', 'info'].includes(value)
  },
  title: {
    type: String,
    default: 'Message'
  },
  message: {
    type: String,
    required: true
  },
  confirmText: {
    type: String,
    default: 'OK'
  },
  showCancel: {
    type: Boolean,
    default: false
  },
  cancelText: {
    type: String,
    default: 'Cancel'
  }
})

const isVisible = ref(false)
const onConfirmCallback = ref(null)
const onCancelCallback = ref(null)

const typeClass = computed(() => {
  return `modal-${props.type}`
})

const show = (onConfirm = null, onCancel = null) => {
  isVisible.value = true
  onConfirmCallback.value = onConfirm
  onCancelCallback.value = onCancel
}

const close = () => {
  isVisible.value = false
  onConfirmCallback.value = null
  onCancelCallback.value = null
}

const handleConfirm = () => {
  if (onConfirmCallback.value) {
    onConfirmCallback.value()
  }
  close()
}

const handleCancel = () => {
  if (onCancelCallback.value) {
    onCancelCallback.value()
  }
  close()
}

defineExpose({
  show,
  close
})
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
  padding: 20px;
}

.modal-container {
  background: white;
  border-radius: 16px;
  max-width: 500px;
  width: 100%;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
  overflow: hidden;
}

.modal-header {
  padding: 32px 32px 24px;
  text-align: center;
}

.modal-icon {
  display: flex;
  justify-content: center;
  margin-bottom: 16px;
}

.modal-success .modal-icon {
  color: #28A745;
}

.modal-error .modal-icon {
  color: #DC3545;
}

.modal-warning .modal-icon {
  color: #FFC107;
}

.modal-info .modal-icon {
  color: #4A90E2;
}

.modal-title {
  font-size: 24px;
  font-weight: 700;
  color: var(--text-dark);
  margin: 0;
}

.modal-body {
  padding: 0 32px 24px;
  text-align: center;
}

.modal-message {
  font-size: 16px;
  color: var(--text-light);
  line-height: 1.6;
  margin: 0;
}

.modal-footer {
  padding: 24px 32px 32px;
  display: flex;
  justify-content: center;
  gap: 12px;
}

.btn {
  padding: 12px 32px;
  border: none;
  border-radius: 8px;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  min-width: 120px;
}

.btn-primary {
  background: var(--primary-blue);
  color: white;
}

.btn-primary:hover {
  background: #3a7bc8;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(74, 144, 226, 0.4);
}

.modal-warning .btn-primary {
  background: #DC3545;
}

.modal-warning .btn-primary:hover {
  background: #c82333;
  box-shadow: 0 4px 12px rgba(220, 53, 69, 0.4);
}

.btn-secondary {
  background: #e9ecef;
  color: var(--text-dark);
}

.btn-secondary:hover {
  background: #d3d6d9;
  transform: translateY(-1px);
}

/* Transition animations */
.modal-enter-active {
  animation: fadeIn 0.3s ease;
}

.modal-leave-active {
  animation: fadeOut 0.3s ease;
}

.modal-enter-active .modal-container {
  animation: slideUp 0.3s ease;
}

.modal-leave-active .modal-container {
  animation: slideDown 0.3s ease;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

@keyframes fadeOut {
  from {
    opacity: 1;
  }
  to {
    opacity: 0;
  }
}

@keyframes slideUp {
  from {
    transform: translateY(20px) scale(0.95);
    opacity: 0;
  }
  to {
    transform: translateY(0) scale(1);
    opacity: 1;
  }
}

@keyframes slideDown {
  from {
    transform: translateY(0) scale(1);
    opacity: 1;
  }
  to {
    transform: translateY(20px) scale(0.95);
    opacity: 0;
  }
}

/* Responsive */
@media (max-width: 600px) {
  .modal-container {
    max-width: 100%;
    margin: 0 16px;
  }

  .modal-header,
  .modal-body,
  .modal-footer {
    padding-left: 24px;
    padding-right: 24px;
  }
}
</style>

