import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '/api/v1', // Use environment variable or relative path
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

export const getChannelVideos = async (channelId, skip = 0, limit = 20) => {
  const response = await api.get(`/videos/channel/${channelId}`, {
    params: { skip, limit }
  })
  return response.data
}

export const getAllChannelVideos = async (channelId) => {
  const response = await api.get(`/videos/channel/${channelId}/all`)
  return response.data
}

export const directUploadVideo = async (file, title, description, channelId, onProgress) => {
  const formData = new FormData()
  formData.append('file', file)
  formData.append('title', title)
  formData.append('description', description || '')
  formData.append('channel_id', channelId)

  const apiBaseURL = import.meta.env.VITE_API_URL || '/api/v1'
  const uploadURL = apiBaseURL.startsWith('http') ? apiBaseURL : window.location.origin + apiBaseURL

  return axios.post(`${uploadURL}/videos/upload/direct`, formData, {
    onUploadProgress: (progressEvent) => {
      if (onProgress) {
        const progress = Math.round((progressEvent.loaded * 100) / progressEvent.total)
        onProgress(progress)
      }
    },
    headers: {
      'Content-Type': 'multipart/form-data',
      'Authorization': `Bearer ${localStorage.getItem('token')}`
    }
  })
}

export const deleteVideo = async (videoId) => {
  const response = await api.delete(`/videos/${videoId}`)
  return response.data
}

export const updateVideoVisibility = async (videoId, is_visible) => {
  const formData = new FormData()
  formData.append('is_visible', is_visible)
  
  const response = await api.put(`/videos/${videoId}`, formData)
  return response.data
}

export const getPublicVideos = async (skip = 0, limit = 20) => {
  const response = await api.get('/videos/public', {
    params: { skip, limit }
  })
  return response.data
}

export default api