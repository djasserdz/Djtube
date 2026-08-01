import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
})

// For verification URLs, we need to use the frontend URL
export const getFrontendUrl = () => {
  return window.location.origin
}

api.interceptors.request.use(config => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  // Don't set Content-Type for FormData - let axios set it automatically with proper boundary
  if (config.data instanceof FormData) {
    delete config.headers['Content-Type']
  }
  return config
})

api.interceptors.response.use(
  response => response,
  error => {
    if (error.response?.status === 401) {
      // Token expired or invalid, clear it and redirect to login
      localStorage.removeItem('token')
      // Only redirect if not already on login/register pages
      if (window.location.pathname !== '/login' && window.location.pathname !== '/register') {
        window.location.href = '/login'
      }
    }
    return Promise.reject(error)
  },
)

// Video upload methods
export const initiateVideoUpload = async (title, description, channelId, fileExtension) => {
  const formData = new FormData()
  formData.append('title', title)
  formData.append('description', description || '')
  formData.append('channel_id', channelId)
  formData.append('file_extension', fileExtension)
  
  const response = await api.post('/videos/upload/initiate', formData)
  return response.data
}

export const uploadVideoToMinIO = async (presignedUrl, file, onProgress) => {
  return axios.put(presignedUrl, file, {
    onUploadProgress: (progressEvent) => {
      if (onProgress) {
        const progress = Math.round((progressEvent.loaded * 100) / progressEvent.total)
        onProgress(progress)
      }
    },
  })
}

export const completeVideoUpload = async (videoId) => {
  const response = await api.post(`/videos/${videoId}/complete`)
  return response.data
}

export default api