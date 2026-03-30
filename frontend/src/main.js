import { createApp } from 'vue'
import { createPinia } from 'pinia'
import router from './router'
import axios from 'axios'
import './style.css'
import App from './App.vue'

// Tự động nhận diện Backend: Máy cá nhân (localhost) hoặc Internet (Vercel Prod)
axios.defaults.baseURL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const app = createApp(App)
const pinia = createPinia()

app.use(pinia)
app.use(router)

// Axios Interceptor for Authorization Token
axios.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
}, (error) => {
  return Promise.reject(error)
})

// Axios Interceptor for 401 Unauthorized globally
axios.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('username')
      // Chuyển về login
      router.push('/login')
    }
    return Promise.reject(error)
  }
)

app.mount('#app')
