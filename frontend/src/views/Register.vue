<template>
  <div class="auth-wrapper">
    <div class="auth-card glass-panel animate-fade-in">
      <div class="bg-glow"></div>
      <h2 class="title">Tạo Tài Khoản</h2>
      <p class="subtitle">Nền tảng quản lý tài liệu AI của riêng bạn</p>
      
      <form @submit.prevent="submit" class="auth-form">
        <div class="form-group">
          <label>Tên đăng nhập</label>
          <input type="text" v-model="username" required placeholder="Nhập tài khoản mới..." class="glass-input" />
        </div>
        
        <div class="form-group">
          <label>Mật khẩu</label>
          <input type="password" v-model="password" required placeholder="Tạo mật khẩu..." class="glass-input" />
        </div>
        
        <div v-if="authStore.error" class="error-box">
          {{ authStore.error }}
        </div>
        
        <button type="submit" class="btn-primary" :disabled="authStore.isLoading">
          <span v-if="authStore.isLoading">Đang đăng ký...</span>
          <span v-else>Đăng Ký Khởi Tạo</span>
        </button>
      </form>
      
      <p class="switch-link">
        Đã có tài khoản? <router-link to="/login" class="link-gradient">Đăng nhập</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../store/auth'

const username = ref('')
const password = ref('')
const authStore = useAuthStore()
const router = useRouter()

onMounted(() => {
  authStore.error = null
})

const submit = async () => {
  const success = await authStore.register(username.value, password.value)
  if (success) {
    // Tự động đăng nhập sau khi đăng ký
    const loginSuccess = await authStore.login(username.value, password.value)
    if (loginSuccess) {
      router.push('/')
    }
  }
}
</script>

<style scoped>
.auth-wrapper {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: calc(100vh - 80px);
  padding: 20px;
}
.auth-card {
  width: 100%;
  max-width: 420px;
  padding: 40px;
  position: relative;
  text-align: center;
  z-index: 10;
}
.bg-glow {
  position: absolute;
  top: -50px; left: 50%;
  transform: translateX(-50%);
  width: 150px; height: 150px;
  background: rgba(14, 165, 233, 0.4); /* Secondary color for register glow */
  filter: blur(80px);
  z-index: -1;
}
.title {
  font-size: 1.8em;
  font-weight: 700;
  margin-bottom: 8px;
}
.subtitle {
  color: var(--text-muted);
  font-size: 0.9em;
  margin-bottom: 30px;
}
.auth-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
  text-align: left;
}
.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.form-group label {
  font-size: 0.85em;
  color: var(--text-muted);
  font-weight: 500;
}
.glass-input {
  background: rgba(0,0,0,0.2);
  border: 1px solid var(--border);
  padding: 12px 16px;
  border-radius: 8px;
  color: white;
  transition: all 0.3s ease;
  font-size: 1em;
}
.glass-input:focus {
  outline: none;
  border-color: var(--secondary);
  background: rgba(14, 165, 233, 0.05);
}
.error-box {
  background: rgba(239, 68, 68, 0.1);
  color: #ef4444;
  padding: 10px;
  border-radius: 6px;
  font-size: 0.85em;
  text-align: center;
  border: 1px solid rgba(239, 68, 68, 0.2);
}
.btn-primary {
  margin-top: 10px;
  padding: 14px;
}
.switch-link {
  margin-top: 30px;
  font-size: 0.9em;
  color: var(--text-muted);
}
.link-gradient {
  color: var(--primary);
  font-weight: 600;
  text-decoration: none;
  transition: color 0.3s ease;
}
.link-gradient:hover {
  text-decoration: underline;
}
</style>
