<template>
  <div class="modal-overlay" @click.self="$emit('close')">
    <div class="modal-content glass-panel animate-fade-in">
      <div class="modal-header">
        <h3>Quản Lý Tài Liệu</h3>
        <button class="btn-close" @click="$emit('close')">&times;</button>
      </div>
      
      <!-- Upload Zone -->
      <div 
        class="upload-zone"
        @dragover.prevent="isDragging = true"
        @dragleave.prevent="isDragging = false"
        @drop.prevent="handleDrop"
        :class="{ 'dragging': isDragging }"
      >
        <UploadCloudIcon class="icon-upload" />
        <p>Kéo thả file vào đây hoặc <span class="highlight" @click="triggerInput">Đăng Tải</span></p>
        <input type="file" ref="fileInput" @change="handleFileSelect" accept=".pdf,.xls,.xlsx" hidden />
      </div>
      
      <div v-if="uploadTask.status" :class="['upload-status', uploadTask.status]">
        {{ uploadTask.message }}
      </div>
      
      <hr class="divider"/>
      
      <!-- Document List -->
      <div class="document-list">
        <h4>Tài liệu trên Cloud DB</h4>
        <div v-if="documents.length === 0" class="no-docs">
          Chưa có tài liệu nào. Hãy upload ngay!
        </div>
        <div v-for="doc in documents" :key="doc.id" class="doc-item align-center">
          <div class="doc-info" @click="$emit('toggleSelection', doc)">
            <input type="checkbox" :checked="selectedIds.includes(doc.id)" />
            <span class="file-name">{{ doc.filename }}</span>
          </div>
          <button class="btn-delete" @click="deleteDoc(doc.id)" title="Xóa tài liệu">
            <TrashIcon size="16"/>
          </button>
        </div>
      </div>
      
      <div class="modal-footer">
        <button class="btn-primary" style="width: 100%; margin-top:20px;" @click="$emit('close')">Hoàn tất Chọn</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { UploadCloudIcon, TrashIcon } from 'lucide-vue-next'
import axios from 'axios'

const props = defineProps({
  documents: Array,
  selectedIds: Array
})

const emit = defineEmits(['close', 'toggleSelection', 'updateDocs'])

const isDragging = ref(false)
const fileInput = ref(null)
const uploadTask = ref({ status: '', message: '' })

const triggerInput = () => fileInput.value.click()

const handleFileSelect = (e) => {
  const file = e.target.files[0]
  if (file) uploadFile(file)
}

const handleDrop = (e) => {
  isDragging.value = false
  const file = e.dataTransfer.files[0]
  if (file) uploadFile(file)
}

const uploadFile = async (file) => {
  uploadTask.value = { status: 'loading', message: `Đang tải lên ${file.name}...` }
  const formData = new FormData()
  formData.append('file', file)
  
  try {
    await axios.post('/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    uploadTask.value = { status: 'success', message: 'Tải lên hoàn tất!' }
    emit('updateDocs') // Tải lại danh sách sau khi Upload
    setTimeout(() => { uploadTask.value = { status: '', message: '' } }, 3000)
  } catch (error) {
    uploadTask.value = { status: 'error', message: error.response?.data?.detail || 'Lỗi hệ thống' }
  }
}

const deleteDoc = async (id) => {
  if (!confirm('Xóa vĩnh viễn tài liệu này khỏi bộ nhớ?')) return;
  try {
    await axios.delete(`/documents/${id}`)
    emit('updateDocs')
  } catch (error) {
    alert('Không thể xóa')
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
  max-width: 450px;
  background: rgba(20, 20, 30, 0.85);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 16px;
  padding: 24px;
}
.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}
.modal-header h3 { margin: 0; }
.btn-close {
  background: none; border: none; font-size: 1.5em; color: var(--text-muted); cursor: pointer;
}
.btn-close:hover { color: white; }
.upload-zone {
  border: 2px dashed rgba(255,255,255,0.15);
  border-radius: 12px;
  padding: 25px;
  text-align: center;
  transition: all 0.3s ease;
  background: rgba(0,0,0,0.3);
  margin-bottom: 15px;
}
.upload-zone.dragging { border-color: var(--primary); background: rgba(139, 92, 246, 0.1); }
.icon-upload { color: var(--primary); width: 40px; height: 40px; margin-bottom: 10px; }
.highlight { color: var(--secondary); cursor: pointer; font-weight: 600; }
.divider { border-color: rgba(255,255,255,0.1); margin: 20px 0; border-bottom:0;}
.document-list {
  max-height: 200px;
  overflow-y: auto;
}
.document-list pre { margin: 0; }
.document-list h4 { margin-top: 0; font-size: 0.9em; color: var(--text-muted); text-transform: uppercase; letter-spacing: 1px;}
.no-docs {
  padding: 20px;
  text-align: center;
  color: var(--text-muted);
  font-size: 0.9em;
  background: rgba(0,0,0,0.2);
  border-radius: 8px;
}
.doc-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 15px;
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.05);
  border-radius: 8px;
  margin-bottom: 8px;
  transition: background 0.3s;
}
.doc-item:hover { background: rgba(255,255,255,0.08); }
.doc-info { display: flex; align-items: center; gap: 12px; cursor: pointer; flex: 1; }
.doc-info input { accent-color: var(--primary); transform: scale(1.2); cursor: pointer;}
.file-name { font-size: 0.95em; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 250px; }
.btn-delete { background: none; border: none; color: #ef4444; cursor: pointer; padding: 5px; opacity: 0.5; transition: 0.3s;}
.btn-delete:hover { opacity: 1; transform: scale(1.1);}
.upload-status { padding: 10px; border-radius: 6px; text-align: center; font-size: 0.85em; margin-bottom: 10px;}
.upload-status.loading { color: #eab308; background: rgba(234, 179, 8, 0.1); border: 1px solid rgba(234, 179, 8, 0.2);}
.upload-status.success { color: #22c55e; background: rgba(34, 197, 94, 0.1); border: 1px solid rgba(34, 197, 94, 0.2);}
.upload-status.error { color: #ef4444; background: rgba(239, 68, 68, 0.1); border: 1px solid rgba(239, 68, 68, 0.2);}
</style>
