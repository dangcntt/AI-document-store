<template>
  <div class="global-wrapper">
    <!-- Navbar cho auth nếu đang có token -->
    <nav v-if="authStore.token" class="navbar glass-panel">
      <div class="nav-content">
        <div class="logo">
           <span class="gradient-text font-bold">AI</span> Document Store
        </div>
        <div class="user-actions">
           <span class="greeting">Xin chào, {{ authStore.username }}</span>
           <button class="btn-settings" @click="showSettings = true" title="Cấu hình API Key">
             <SettingsIcon size="18" /> Cài đặt
           </button>
           <button class="btn-logout" @click="handleLogout">Đăng xuất</button>
        </div>
      </div>
    </nav>
    <router-view></router-view>
    
    <SettingsModal v-if="showSettings" @close="showSettings = false" />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from './store/auth'
import { useRouter } from 'vue-router'
import { SettingsIcon } from 'lucide-vue-next'
import SettingsModal from './components/SettingsModal.vue'

const authStore = useAuthStore()
const router = useRouter()
const showSettings = ref(false)

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.global-wrapper {
  overflow: hidden;
  min-height: 100vh;
}
.navbar {
  padding: 16px 32px;
  border-radius: 0;
  border-left: none;
  border-right: none;
  border-top: none;
  margin-bottom: 20px;
}
.nav-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  max-width: 1200px;
  margin: 0 auto;
}
.logo {
  font-size: 1.25em;
  font-weight: 600;
}
.gradient-text {
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}
.user-actions {
  display: flex;
  align-items: center;
  gap: 20px;
}
.greeting {
  color: var(--text-muted);
}
.btn-settings {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: white;
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: all 0.3s ease;
  font-weight: 500;
}
.btn-settings:hover {
  background: rgba(255, 255, 255, 0.15);
  border-color: var(--primary);
}
.btn-logout {
  background: rgba(239, 68, 68, 0.1);
  color: #ef4444;
  border: 1px solid rgba(239, 68, 68, 0.2);
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-weight: 500;
}
.btn-logout:hover {
  background: rgba(239, 68, 68, 0.2);
}
@media (max-width: 640px) {
  .nav-content {
    flex-direction: column;
    gap: 16px;
  }
}
</style>
