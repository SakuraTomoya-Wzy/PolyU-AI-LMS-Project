<template>
  <div class="auth-container">
    <div class="auth-card">
      <div class="auth-header">
        <div class="logo">
          <svg
            width="50"
            height="50"
            viewBox="0 0 50 50"
            fill="none"
            xmlns="http://www.w3.org/2000/svg"
          >
            <rect width="50" height="50" rx="10" fill="url(#gradient)" />
            <path
              d="M15 20H35M15 25H35M15 30H28"
              stroke="white"
              stroke-width="2.5"
              stroke-linecap="round"
            />
            <defs>
              <linearGradient
                id="gradient"
                x1="0"
                y1="0"
                x2="50"
                y2="50"
                gradientUnits="userSpaceOnUse"
              >
                <stop stop-color="#4A90E2" />
                <stop offset="1" stop-color="#5BA8E8" />
              </linearGradient>
            </defs>
          </svg>
        </div>
        <h1>Create Account</h1>
        <p>Sign up to get started with LMS</p>
      </div>

      <form @submit.prevent="handleRegister" class="auth-form">
        <div class="input-group">
          <label for="name">Full Name</label>
          <input
            type="text"
            id="name"
            v-model="formData.name"
            placeholder="Enter your full name"
            required
            :class="{ invalid: nameError }"
          />
          <p v-if="nameError" class="error-message">{{ nameError }}</p>
        </div>

        <div class="input-group">
          <label for="email">Email Address</label>
          <input
            type="email"
            id="email"
            v-model="formData.email"
            placeholder="Enter your email"
            required
            :class="{ invalid: emailError }"
          />
          <p v-if="emailError" class="error-message">{{ emailError }}</p>
        </div>

        <div class="input-group">
          <label for="role">I am a</label>
          <select id="role" v-model="formData.role" required>
            <option value="teacher">Teacher</option>
            <option value="student">Student</option>
          </select>
        </div>

        <div class="input-group">
          <label for="password">Password</label>
          <div class="input-wrapper">
            <input
              :type="showPassword ? 'text' : 'password'"
              id="password"
              v-model="formData.password"
              placeholder="Create a password"
              required
              :class="{ invalid: passwordError }"
            />
            <button
              type="button"
              class="toggle-password"
              @click="showPassword = !showPassword"
            >
              <svg
                v-if="!showPassword"
                width="16"
                height="16"
                viewBox="0 0 24 24"
                fill="none"
                xmlns="http://www.w3.org/2000/svg"
              >
                <path
                  d="M12 4.5C7 4.5 2.73 7.61 1 12C2.73 16.39 7 19.5 12 19.5C17 19.5 21.27 16.39 23 12C21.27 7.61 17 4.5 12 4.5ZM12 17C9.24 17 7 14.76 7 12C7 9.24 9.24 7 12 7C14.76 7 17 9.24 17 12C17 14.76 14.76 17 12 17ZM12 9C10.34 9 9 10.34 9 12C9 13.66 10.34 15 12 15C13.66 15 15 13.66 15 12C15 10.34 13.66 9 12 9Z"
                  stroke="currentColor"
                  stroke-width="2"
                />
              </svg>
              <svg
                v-else
                width="16"
                height="16"
                viewBox="0 0 24 24"
                fill="none"
                xmlns="http://www.w3.org/2000/svg"
              >
                <path
                  d="M17.94 17.94C19.2171 16.6629 20.2632 15.0221 21.0071 13.1464C21.751 11.2707 22.1614 9.24732 22.2168 7.1944C22.2721 5.14149 21.9686 3.09582 21.3232 1.24264C20.6778 -0.610531 19.7071 -2.27349 18.4714 -3.50918C17.2357 -4.74487 15.6728 -5.71554 13.9492 -6.36091C12.2256 -7.00629 10.3639 -7.31989 8.47168 -7.27668C6.57947 -7.23347 4.73131 -6.83659 3.06066 -6.11324C1.39002 -5.38989 -0.216311 -4.35732 -1.50919 -3.06444C-2.80207 -1.77156 -3.73464 -0.165211 -4.35799 1.50543C-4.98134 3.17607 -5.26822 5.02423 -5.19572 6.86713C-5.12322 8.71003 -4.69333 10.5227 -3.9361 12.1951C-3.17887 13.8675 -2.0993 15.3797 -0.751255 16.6348C0.596792 17.89 2.08955 18.8737 3.75878 19.5336C5.42801 20.1935 7.22721 20.5061 9.01 20.44L9 20.45C10.78 20.38 12.55 19.94 14.24 19.14L17.94 17.94ZM12 15C10.34 15 9 13.66 9 12C9 10.34 10.34 9 12 9C13.66 9 15 10.34 15 12C15 13.66 13.66 15 12 15ZM12 12C11.45 12 11 11.55 11 11C11 10.45 11.45 10 12 10C12.55 10 13 10.45 13 11C13 11.55 12.55 12 12 12Z"
                  stroke="currentColor"
                  stroke-width="2"
                />
              </svg>
            </button>
          </div>
          <p v-if="passwordError" class="error-message">{{ passwordError }}</p>
        </div>

        <div class="input-group">
          <label for="confirmPassword">Confirm Password</label>
          <input
            type="password"
            id="confirmPassword"
            v-model="formData.confirmPassword"
            placeholder="Confirm your password"
            required
            :class="{ invalid: confirmPasswordError }"
          />
          <p v-if="confirmPasswordError" class="error-message">
            {{ confirmPasswordError }}
          </p>
        </div>

        <button
          type="submit"
          class="btn btn-primary btn-full"
          :disabled="isLoading"
        >
          <svg
            v-if="isLoading"
            class="loading-spinner"
            width="20"
            height="20"
            viewBox="0 0 24 24"
            fill="none"
            xmlns="http://www.w3.org/2000/svg"
          >
            <circle
              cx="12"
              cy="12"
              r="10"
              stroke="currentColor"
              stroke-width="4"
              stroke-dasharray="16 100"
              stroke-dashoffset="0"
              stroke-linecap="round"
            />
          </svg>
          <span v-else>
            <svg
              width="20"
              height="20"
              viewBox="0 0 20 20"
              fill="none"
              xmlns="http://www.w3.org/2000/svg"
            >
              <path
                d="M16 7L8.5 14.5L4 10"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              />
            </svg>
            Create Account
          </span>
        </button>
      </form>

      <div class="auth-footer">
        <p>
          Already have an account?
          <router-link to="/login">Sign in</router-link>
        </p>
      </div>
    </div>

    <div class="auth-decoration">
      <div class="circle circle-1"></div>
      <div class="circle circle-2"></div>
      <div class="circle circle-3"></div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";
import axios from "axios";

const router = useRouter();
const authStore = useAuthStore();

const formData = reactive({
  name: "",
  email: "",
  role: "teacher",
  password: "",
  confirmPassword: "",
});

const showPassword = ref(false);
const isLoading = ref(false);
const nameError = ref("");
const emailError = ref("");
const passwordError = ref("");
const confirmPasswordError = ref("");

const validateForm = () => {
  let isValid = true;
  nameError.value = "";
  emailError.value = "";
  passwordError.value = "";
  confirmPasswordError.value = "";

  if (!formData.name) {
    nameError.value = "请填写姓名";
    isValid = false;
  }

  if (!formData.email) {
    emailError.value = "请填写邮箱";
    isValid = false;
  } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
    emailError.value = "请输入有效的邮箱地址";
    isValid = false;
  }

  if (!formData.password) {
    passwordError.value = "请填写密码";
    isValid = false;
  } else if (formData.password.length < 6) {
    passwordError.value = "密码至少需要6个字符";
    isValid = false;
  }

  if (!formData.confirmPassword) {
    confirmPasswordError.value = "请确认密码";
    isValid = false;
  } else if (formData.password !== formData.confirmPassword) {
    confirmPasswordError.value = "两次输入的密码不一致";
    isValid = false;
  }

  return isValid;
};

const handleRegister = async () => {
  if (!validateForm()) return;

  try {
    isLoading.value = true;
    const response = await axios.post("/api/user_register", {
      user_id: "",
      user_name: formData.name,
      user_email: formData.email,
      user_pwd: formData.password,
      role: formData.role,
    });

    const result = response.data;
    if (result.code === "20000") {
      alert("注册成功！请登录");
      router.push("/login");
    } else {
      // Handle specific error codes
      if (result.message && result.message.includes("email")) {
        emailError.value = "此邮箱已被注册";
      } else {
        alert(`注册失败: ${result.message || "未知错误"}`);
      }
    }
  } catch (error) {
    console.error("Registration error:", error);
    if (error.response) {
      const errorData = error.response.data;
      // Check for duplicate email error
      if (errorData.detail && typeof errorData.detail === "string") {
        if (errorData.detail.includes("email") || errorData.detail.includes("邮箱")) {
          emailError.value = "此邮箱已被注册";
        } else {
          alert(`错误: ${errorData.detail}`);
        }
      } else if (errorData.message) {
        if (errorData.message.includes("email") || errorData.message.includes("邮箱")) {
          emailError.value = "此邮箱已被注册";
        } else {
          alert(`错误: ${errorData.message}`);
        }
      } else {
        alert("注册失败，请重试");
      }
    } else {
      alert("网络错误，请检查连接");
    }
  } finally {
    isLoading.value = false;
  }
};
</script>

<style scoped>
.auth-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  position: relative;
  overflow: hidden;
  background: linear-gradient(135deg, #f5f7fa 0%, #e4eaf1 100%);
}

.auth-decoration {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 0;
  pointer-events: none;
}

.circle {
  position: absolute;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--primary-blue), var(--accent-blue));
  opacity: 0.08;
  animation: float 8s ease-in-out infinite;
}

.circle-1 {
  width: 600px;
  height: 600px;
  top: -300px;
  right: -200px;
  animation-delay: 0s;
}

.circle-2 {
  width: 400px;
  height: 400px;
  bottom: -200px;
  left: -150px;
  animation-delay: 2s;
}

.circle-3 {
  width: 250px;
  height: 250px;
  top: 30%;
  left: 10%;
  animation-delay: 4s;
}

@keyframes float {
  0%,
  100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-20px);
  }
}

.auth-card {
  width: 100%;
  max-width: 480px;
  background: white;
  border-radius: 24px;
  padding: 48px;
  box-shadow: 0 15px 60px rgba(0, 0, 0, 0.1);
  animation: fadeIn 0.5s ease;
  position: relative;
  z-index: 1;
}

.auth-header {
  text-align: center;
  margin-bottom: 36px;
}

.logo {
  margin-bottom: 24px;
  display: flex;
  justify-content: center;
}

.auth-header h1 {
  font-size: 28px;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 8px;
}

.auth-header p {
  color: var(--text-light);
  font-size: 15px;
}

.auth-form {
  margin-bottom: 24px;
}

.input-group {
  margin-bottom: 24px;
}

.input-group label {
  display: block;
  margin-bottom: 8px;
  font-weight: 500;
  color: var(--text-dark);
  font-size: 14px;
}

.input-wrapper {
  position: relative;
}

.input-group input,
.input-group select {
  width: 100%;
  padding: 14px 16px;
  padding-right: 40px;
  border: 2px solid var(--gray);
  border-radius: 12px;
  font-size: 14px;
  font-family: inherit;
  transition: all 0.3s ease;
  background: white;
}

.input-group input:focus,
.input-group select:focus {
  outline: none;
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 4px rgba(74, 144, 226, 0.1);
}

.input-group input.invalid {
  border-color: var(--danger);
}

.error-message {
  margin-top: 6px;
  font-size: 13px;
  color: var(--danger);
  min-height: 18px;
  animation: shake 0.5s ease;
}

@keyframes shake {
  0%,
  100% {
    transform: translateX(0);
  }
  20%,
  60% {
    transform: translateX(-5px);
  }
  40%,
  80% {
    transform: translateX(5px);
  }
}

.toggle-password {
  position: absolute;
  right: 14px;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  color: var(--text-light);
  cursor: pointer;
  opacity: 0.7;
  transition: opacity 0.2s ease;
  padding: 2px;
}

.toggle-password:hover {
  opacity: 1;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 24px;
  border: none;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-full {
  width: 100%;
  justify-content: center;
  font-size: 16px;
  padding: 14px 24px;
  position: relative;
  overflow: hidden;
}

.btn-primary {
  background: linear-gradient(
    135deg,
    var(--primary-blue) 0%,
    var(--accent-blue) 100%
  );
  color: white;
  box-shadow: 0 4px 12px rgba(74, 144, 226, 0.2);
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(74, 144, 226, 0.3);
}

.btn-primary:disabled {
  opacity: 0.8;
  cursor: not-allowed;
  transform: none;
  box-shadow: 0 4px 12px rgba(74, 144, 226, 0.2);
}

.loading-spinner {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

.auth-footer {
  text-align: center;
  padding-top: 24px;
  border-top: 1px solid var(--gray);
}

.auth-footer p {
  color: var(--text-light);
  font-size: 14px;
}

.auth-footer a {
  color: var(--primary-blue);
  text-decoration: none;
  font-weight: 600;
  transition: color 0.3s ease;
  position: relative;
}

.auth-footer a::after {
  content: "";
  position: absolute;
  width: 0;
  height: 2px;
  bottom: -2px;
  left: 0;
  background-color: var(--primary-blue);
  transition: width 0.3s ease;
}

.auth-footer a:hover::after {
  width: 100%;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 768px) {
  .auth-card {
    padding: 36px 24px;
  }

  .circle-1 {
    width: 400px;
    height: 400px;
  }

  .circle-2 {
    width: 300px;
    height: 300px;
  }
}
</style>