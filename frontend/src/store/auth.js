import { defineStore } from 'pinia'
import axios from 'axios'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('token') || null,
    username: localStorage.getItem('username') || null,
    error: null,
    isLoading: false
  }),
  actions: {
    async login(username, password) {
      this.isLoading = true
      this.error = null
      try {
        const formData = new URLSearchParams()
        formData.append('username', username)
        formData.append('password', password)
        const response = await axios.post('/auth/login', formData, {
          headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
        })
        
        this.token = response.data.access_token
        this.username = response.data.username
        localStorage.setItem('token', this.token)
        localStorage.setItem('username', this.username)
        return true
      } catch (err) {
        this.error = err.response?.data?.detail || 'Sai tài khoản hoặc mật khẩu'
        return false
      } finally {
        this.isLoading = false
      }
    },
    async register(username, password) {
      this.isLoading = true
      this.error = null
      try {
        await axios.post('/auth/register', { username, password })
        return true
      } catch (err) {
        this.error = err.response?.data?.detail || 'Lỗi khi tạo tài khoản'
        return false
      } finally {
        this.isLoading = false
      }
    },
    logout() {
      this.token = null
      this.username = null
      localStorage.removeItem('token')
      localStorage.removeItem('username')
    }
  }
})
