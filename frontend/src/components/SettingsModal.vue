<template>
  <div class="modal-overlay" @click.self="$emit('close')">
    <div class="modal-content glass-panel animate-fade-in">
      <div class="modal-header">
        <h3>Cấu Hình API Key</h3>
        <button class="btn-close" @click="$emit('close')">&times;</button>
      </div>
      
      <div class="settings-body">
        <p class="description">
          Hệ thống chạy trên các mô hình AI độc lập. Hãy nhập Key cá nhân của bạn để sử dụng không bị giới hạn. Trống (Chưa nhập) sẽ dùng Key của hệ thống nếu có.
        </p>
        
        <div class="form-group">
          <label><span class="lucide-icon">⚡</span> Gemini API Key (Google)</label>
          <div class="input-wrapper">
             <input :type="showGemini ? 'text' : 'password'" v-model="geminiKey" placeholder="AIzaSy..." class="glass-input" />
             <button class="btn-toggle" @click="showGemini = !showGemini">
               {{ showGemini ? 'Ẩn' : 'Hiện' }}
             </button>
          </div>
          <div class="status-row">
            <small :class="hasGemini ? 'status-ok' : 'status-missing'">
               Trạng thái: {{ hasGemini ? 'Đã lưu cấu hình' : 'Chưa cấu hình' }}
            </small>
            <a href="https://aistudio.google.com/app/apikey" target="_blank" class="help-link">Hướng dẫn lấy Key ↗</a>
          </div>
        </div>
        
        <div class="form-group">
          <label><span class="lucide-icon">🤖</span> OpenAI API Key (ChatGPT)</label>
          <div class="input-wrapper">
             <input :type="showOpenai ? 'text' : 'password'" v-model="openaiKey" placeholder="sk-..." class="glass-input" />
             <button class="btn-toggle" @click="showOpenai = !showOpenai">
               {{ showOpenai ? 'Ẩn' : 'Hiện' }}
             </button>
          </div>
          <div class="status-row">
            <small :class="hasOpenai ? 'status-ok' : 'status-missing'">
               Trạng thái: {{ hasOpenai ? 'Đã lưu cấu hình' : 'Chưa cấu hình' }}
            </small>
            <a href="https://platform.openai.com/api-keys" target="_blank" class="help-link">Hướng dẫn lấy Key ↗</a>
          </div>
        </div>
        
        <div v-if="saveStatus" :class="['save-status', saveStatus.type]">
          {{ saveStatus.message }}
        </div>
      </div>
      
      <div class="modal-footer">
        <button class="btn-primary w-full" @click="saveKeys" :disabled="isSaving">
          {{ isSaving ? 'Đang lưu...' : 'Lưu Cài Đặt' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const emit = defineEmits(['close'])

const geminiKey = ref('')
const openaiKey = ref('')
const showGemini = ref(false)
const showOpenai = ref(false)

const hasGemini = ref(false)
const hasOpenai = ref(false)
const saveStatus = ref(null)
const isSaving = ref(false)

const fetchStatus = async () => {
  try {
    const res = await axios.get('/auth/keys')
    hasGemini.value = res.data.has_gemini
    hasOpenai.value = res.data.has_openai
  } catch (err) {
    console.error("Lỗi lấy trạng thái API Keys", err)
  }
}

onMounted(() => {
  fetchStatus()
})

const saveKeys = async () => {
  isSaving.value = true
  saveStatus.value = null
  try {
    const payload = {}
    if (geminiKey.value.trim() !== '') payload.gemini_key = geminiKey.value
    if (openaiKey.value.trim() !== '') payload.openai_key = openaiKey.value
    
    await axios.post('/auth/keys', payload)
    saveStatus.value = { type: 'success', message: 'Đã lưu API Key thành công!' }
    // Xóa trắng input để khỏi lộ key trên màn hình
    geminiKey.value = ''
    openaiKey.value = ''
    
    await fetchStatus()
    setTimeout(() => { emit('close') }, 1500)
  } catch (error) {
    saveStatus.value = { type: 'error', message: 'Lỗi khi lưu cài đặt.' }
  } finally {
    isSaving.value = false
  }
}
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0; left: 0; width: 100vw; height: 100vh;
  background: rgba(0,0,0,0.6);
  backdrop-filter: blur(8px);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 999;
}
.modal-content {
  width: 90%;
  max-width: 480px;
  background: rgba(20, 20, 30, 0.95);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 16px;
  padding: 24px;
}
.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  border-bottom: 1px solid rgba(255,255,255,0.1);
  padding-bottom: 15px;
}
.modal-header h3 { margin: 0; }
.btn-close {
  background: none; border: none; font-size: 1.5em; color: var(--text-muted); cursor: pointer;
}
.btn-close:hover { color: white; transform:scale(1.1); }
.settings-body {
  margin-bottom: 20px;
}
.description {
  font-size: 0.9em;
  color: var(--text-muted);
  line-height: 1.5;
  margin-bottom: 25px;
  background: rgba(255,255,255,0.05);
  padding: 12px;
  border-radius: 8px;
}
.form-group {
  margin-bottom: 20px;
}
.form-group label {
  display: block;
  margin-bottom: 8px;
  font-size: 0.9em;
  font-weight: 500;
  display: flex; align-items: center; gap: 6px;
}
.input-wrapper {
  display: flex;
  gap: 10px;
}
.glass-input {
  flex: 1;
  background: rgba(0,0,0,0.3);
  border: 1px solid rgba(255,255,255,0.15);
  padding: 10px 14px;
  border-radius: 8px;
  color: white;
  width: 100%;
}
.glass-input:focus {
  border-color: var(--primary);
  outline: none;
}
.btn-toggle {
  background: rgba(255,255,255,0.1);
  border: none;
  color: white;
  padding: 0 15px;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 500;
}
.btn-toggle:hover { background: rgba(255,255,255,0.2); }
.status-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 6px;
}
.status-row small { margin-top: 0; }
.help-link {
  font-size: 0.8em;
  color: #3b82f6;
  text-decoration: none;
  opacity: 0.8;
  transition: opacity 0.3s;
}
.help-link:hover {
  opacity: 1;
  text-decoration: underline;
}
small { font-size: 0.8em; }
.status-ok { color: #22c55e; }
.status-missing { color: #ef4444; }
.save-status {
  padding: 10px; border-radius: 8px; font-size: 0.9em; text-align: center; margin-top: 15px;
}
.save-status.success { background: rgba(34, 197, 94, 0.15); color: #22c55e; border: 1px solid rgba(34, 197, 94, 0.3);}
.save-status.error { background: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid rgba(239, 68, 68, 0.3);}
.w-full { width: 100%; padding: 12px;}
</style>
