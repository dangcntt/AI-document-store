import { defineStore } from 'pinia'
import axios from 'axios'

export const useUploadStore = defineStore('upload', {
  state: () => ({
    isUploading: false,
    uploadProgress: 0,
    result: null,
    error: null,
  }),
  actions: {
    async uploadFile(file) {
      this.isUploading = true
      this.error = null
      this.result = null
      this.uploadProgress = 0
      
      const formData = new FormData()
      formData.append('file', file)
      
      try {
        const response = await axios.post('http://localhost:8000/upload', formData, {
          onUploadProgress: (progressEvent) => {
            if (progressEvent.total) {
              this.uploadProgress = Math.round((progressEvent.loaded * 100) / progressEvent.total)
            }
          }
        })
        
        if (response.data.status === 'success') {
          this.result = response.data
        } else {
          throw new Error(response.data.detail || 'Upload failed')
        }
      } catch (err) {
        this.error = err.response?.data?.detail || err.message || 'Lỗi hệ thống khi tải file lên.'
      } finally {
        this.isUploading = false
      }
    },
    reset() {
      this.isUploading = false
      this.uploadProgress = 0
      this.result = null
      this.error = null
    }
  }
})
