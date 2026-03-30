<template>
  <div class="chat-dashboard">
    <div class="chat-container glass-panel animate-fade-in">
      <!-- Chat header -->
      <div class="chat-header">
        <div class="header-info">
          <h3>AI Assistant</h3>
          <p class="subtitle" v-if="selectedDocuments.length > 0">Đang ghim <b style="color:var(--primary)">{{ selectedDocuments.length }}</b> tài liệu ngữ cảnh</p>
          <p class="subtitle" v-else>Trò chuyện tự do AI (Hoặc ấn nút + để ghim tài liệu)</p>
        </div>
        <div class="model-selector">
          <select v-model="selectedModel" class="glass-select">
            <option value="gemini-flash-latest">⚡ Gemini Flash (Nhanh, Nhẹ)</option>
            <option value="gemini-pro-latest">🧠 Gemini 1.5 Pro (Cao cấp)</option>
            <option value="gpt-3.5-turbo">🤖 ChatGPT 3.5 Turbo</option>
            <option value="gpt-4o">🌟 ChatGPT 4o (Đỉnh cao)</option>
          </select>
        </div>
      </div>
      
      <!-- Messages List -->
      <div class="messages-area" ref="messagesContainer">
        <div v-if="messages.length === 0" class="empty-state">
          <MessageSquareIcon class="empty-icon"/>
          <h2>Bắt đầu phân tích tài liệu</h2>
          <p>Ấn dấu + để Upload hoặc ghim file của bạn từ Database ảo.</p>
        </div>
        
        <div v-for="(msg, index) in messages" :key="index" :class="['message', msg.role]">
          <div class="message-bubble">
            <div v-if="msg.role === 'user'" class="user-text">{{ msg.content }}</div>
            <MarkdownViewer v-else :content="msg.content" />
          </div>
        </div>
        
        <div v-if="isLoading" class="message ai loading">
          <div class="message-bubble">
             <Loader2Icon class="spin-icon" /> AI đang đọc và suy nghĩ...
          </div>
        </div>
      </div>
      
      <!-- Selected Docs Chips -->
      <div class="selected-docs-tray" v-if="selectedDocuments.length > 0">
        <div v-for="docId in selectedDocuments" :key="docId" class="doc-chip">
          <FileTextIcon size="14" /> {{ getFileName(docId) }}
          <button @click="toggleDocumentSelection({id: docId})" class="btn-remove">&times;</button>
        </div>
      </div>
      
      <!-- Chat Input Area -->
      <div class="chat-input-area">
        <button class="btn-attach" @click="showFileManager = true" title="Quản lý & Chọn file">
          <PlusIcon />
        </button>
        <textarea 
          v-model="promptInput" 
          placeholder="Bạn muốn hỏi gì (Bấm Enter để gửi)..." 
          @keydown.enter.prevent="sendMessage"
          rows="1"
          class="chat-input glass-input"
        ></textarea>
        <button class="btn-send" @click="sendMessage" :disabled="!promptInput.trim() || isLoading">
          <SendIcon />
        </button>
      </div>
    </div>
    
    <!-- FileManager Modal -->
    <FileManagerModal 
      v-if="showFileManager" 
      @close="showFileManager = false" 
      :selectedIds="selectedDocuments"
      @toggleSelection="toggleDocumentSelection"
      @updateDocs="fetchDocuments"
      :documents="documentsList"
    />
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { PlusIcon, SendIcon, MessageSquareIcon, Loader2Icon, FileTextIcon } from 'lucide-vue-next'
import axios from 'axios'
import MarkdownViewer from '../components/MarkdownViewer.vue'
import FileManagerModal from '../components/FileManagerModal.vue'

const showFileManager = ref(false)
const documentsList = ref([])
const selectedDocuments = ref([]) // array of doc IDs
const messages = ref([])
const promptInput = ref('')
const isLoading = ref(false)
const selectedModel = ref('gemini-flash-latest')
const messagesContainer = ref(null)

const fetchDocuments = async () => {
  try {
    const res = await axios.get('/documents')
    documentsList.value = res.data
    // Filter out selected docs that were deleted
    selectedDocuments.value = selectedDocuments.value.filter(id => 
      documentsList.value.some(d => d.id === id)
    )
  } catch (err) {
    console.error('Lỗi khi tải danh sách file')
  }
}

onMounted(() => {
  fetchDocuments()
})

const getFileName = (id) => {
  const doc = documentsList.value.find(d => d.id === id)
  return doc ? doc.filename : 'Unknown'
}

const toggleDocumentSelection = (doc) => {
  const index = selectedDocuments.value.indexOf(doc.id)
  if (index === -1) {
    selectedDocuments.value.push(doc.id)
  } else {
    selectedDocuments.value.splice(index, 1)
  }
}

const scrollToBottom = () => {
  nextTick(() => {
    if (messagesContainer.value) {
      messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
    }
  })
}

const sendMessage = async () => {
  if (!promptInput.value.trim() || isLoading.value) return
  
  const userPrompt = promptInput.value
  messages.value.push({ role: 'user', content: userPrompt })
  promptInput.value = ''
  isLoading.value = true
  scrollToBottom()
  
  try {
    const res = await axios.post('/chat', {
      prompt: userPrompt,
      document_ids: selectedDocuments.value,
      model_id: selectedModel.value
    })
    messages.value.push({ role: 'ai', content: res.data.answer })
  } catch (error) {
    messages.value.push({ role: 'ai', content: '**Lỗi kết nối Backend!** Vui lòng kiểm tra lại cấu hình.' })
  } finally {
    isLoading.value = false
    scrollToBottom()
  }
}
</script>

<style scoped>
.chat-dashboard {
  display: flex;
  justify-content: center;
  align-items: center;
  height: calc(100vh - 120px);
  padding: 0 20px;
}
.chat-container {
  width: 100%;
  max-width: 1000px;
  height: 100%;
  display: flex;
  flex-direction: column;
  padding: 0;
  overflow: hidden;
  border-radius: 16px;
  border: 1px solid rgba(255,255,255,0.08);
}
.chat-header {
  padding: 15px 25px;
  border-bottom: 1px solid rgba(255,255,255,0.1);
  background: rgba(0,0,0,0.2);
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.chat-header h3 { margin: 0; font-size: 1.25em; letter-spacing: 0.5px;}
.chat-header .subtitle { margin: 6px 0 0; font-size: 0.9em; color: var(--text-muted); }
.glass-select {
  background: rgba(0, 0, 0, 0.4);
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: white;
  padding: 8px 12px;
  border-radius: 8px;
  font-family: inherit;
  font-size: 0.9em;
  cursor: pointer;
  outline: none;
  transition: all 0.3s;
}
.glass-select:hover { border-color: var(--primary); }
.glass-select option {
  background: #1e1e2d; /* Tránh trong suốt làm mất chữ trên OS */
  color: white;
}
.messages-area {
  flex: 1;
  overflow-y: auto;
  padding: 25px;
  display: flex;
  flex-direction: column;
  gap: 25px;
}
.empty-state {
  margin: auto;
  text-align: center;
  color: var(--text-muted);
  opacity: 0.7;
}
.empty-icon { width: 64px; height: 64px; margin-bottom: 15px; color: var(--primary); }
.message { display: flex; width: 100%;}
.message.user { justify-content: flex-end; }
.message.ai { justify-content: flex-start; }
.message-bubble {
  max-width: 85%;
  padding: 14px 18px;
  border-radius: 14px;
  line-height: 1.6;
  font-size: 0.95em;
}
.message.user .message-bubble {
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  border-bottom-right-radius: 4px;
  box-shadow: 0 4px 15px rgba(139, 92, 246, 0.2);
}
.message.ai .message-bubble {
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.1);
  border-bottom-left-radius: 4px;
}
:deep(.message.ai .message-bubble p) { margin-top: 0; }
.spin-icon { width: 18px; height: 18px; animation: spin 1s linear infinite; display: inline-block; vertical-align: middle; margin-right: 8px;}
@keyframes spin { 100% { transform: rotate(360deg); } }
.selected-docs-tray {
  padding: 12px 25px;
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  background: rgba(0,0,0,0.25);
  border-top: 1px solid rgba(255,255,255,0.05);
}
.doc-chip {
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(14, 165, 233, 0.15);
  border: 1px solid rgba(14, 165, 233, 0.4);
  color: #bae6fd;
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 0.85em;
  font-weight: 500;
}
.btn-remove { background: none; border: none; color: white; cursor: pointer; font-size: 1.4em; line-height: 1; margin-left: 4px; opacity: 0.6; transition: 0.3s;}
.btn-remove:hover { opacity: 1; color: #ef4444; }
.chat-input-area {
  padding: 20px 25px;
  border-top: 1px solid rgba(255,255,255,0.1);
  display: flex;
  align-items: center;
  gap: 15px;
  background: rgba(0,0,0,0.3);
}
.btn-attach, .btn-send {
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.1);
  width: 48px; height: 48px;
  border-radius: 50%;
  color: white;
  cursor: pointer;
  display: flex; justify-content: center; align-items: center;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}
.btn-attach:hover { background: rgba(255,255,255,0.15); transform: rotate(90deg); }
.btn-send { background: linear-gradient(135deg, var(--primary), var(--secondary)); border: none; }
.btn-send:hover:not(:disabled) { transform: translateY(-2px); box-shadow: 0 6px 15px rgba(139, 92, 246, 0.4); }
.btn-send:disabled { background: rgba(255,255,255,0.05); color: rgba(255,255,255,0.3); cursor: not-allowed; }
.chat-input {
  flex: 1;
  background: rgba(0,0,0,0.2);
  border: 1px solid rgba(255,255,255,0.1);
  padding: 14px 18px;
  border-radius: 24px;
  color: white;
  resize: none;
  font-family: inherit;
  font-size: 1em;
  line-height: 1.4;
  height: 48px;
  box-sizing: border-box;
}
.chat-input:focus { outline: none; border-color: var(--primary); background: rgba(139, 92, 246, 0.05); }
.chat-input::-webkit-scrollbar { display: none; }
</style>
