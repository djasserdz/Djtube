<template>
  <div class="flex flex-col min-h-screen">
      <!-- Main Content Canvas -->
      <main class="flex-1 bg-background overflow-y-auto custom-scrollbar">
        <div class="p-margin-mobile md:p-margin-desktop max-w-container-max mx-auto">
          <!-- Page Header -->
          <div class="flex flex-col md:flex-row md:items-center justify-between mb-8 gap-4">
            <div>
              <h2 class="font-headline-lg text-headline-lg mb-1">Channel content</h2>
              <p class="text-on-surface-variant text-body-sm">Manage your uploaded videos and monitor performance.</p>
            </div>
            <div class="flex items-center gap-3">
              <div class="flex items-center bg-surface-container-high rounded-full px-4 py-2 border border-outline-variant/30">
                <span class="material-symbols-outlined text-on-surface-variant mr-2">search</span>
                <input
                  v-model="searchQuery"
                  class="bg-transparent border-none focus:ring-0 text-body-lg w-full text-on-surface placeholder:text-on-surface-variant/50"
                  placeholder="Search your content"
                  type="text"
                />
              </div>
              <router-link 
                to="/channel-management" 
                class="px-6 py-2 bg-secondary-container text-on-secondary-container font-bold rounded-lg hover:opacity-90 transition-all flex items-center gap-2"
              >
                <span class="material-symbols-outlined">settings</span>
                Channel Settings
              </router-link>
              <button
                class="px-6 py-2 bg-primary text-on-primary font-bold rounded-lg hover:opacity-90 transition-all flex items-center gap-2"
                @click="router.push('/upload-video')"
              >
                <span class="material-symbols-outlined">upload</span>
                Upload
              </button>
            </div>
          </div>

          <!-- Tabs/Chips -->
          <div class="flex items-center gap-2 mb-6 border-b border-outline-variant/30 pb-1">
            <button
              v-for="tab in tabs"
              :key="tab"
              class="px-4 py-2 transition-colors"
              :class="tab === activeTab
                ? 'text-primary font-bold border-b-2 border-primary'
                : 'text-on-surface-variant hover:text-on-surface'"
              @click="activeTab = tab"
            >
              {{ tab }}
            </button>
          </div>

          <!-- Resume Upload Banner -->
          <div v-if="showResumeUpload" class="mb-6 bg-warning-container p-4 rounded-xl border border-warning/30">
            <div class="flex items-center justify-between mb-3">
              <div class="flex items-center gap-3">
                <span class="material-symbols-outlined text-on-warning-container">upload</span>
                <div>
                  <h4 class="font-label-md text-label-md text-on-warning-container font-bold">Resume Upload</h4>
                  <p class="text-sm text-on-warning-container/80">{{ pendingUploadData?.title }}</p>
                </div>
              </div>
              <button @click="cancelPendingUpload" class="text-sm text-on-warning-container/80 hover:text-on-warning-container">Cancel</button>
            </div>
            <div class="mt-3">
              <input 
                ref="resumeFileInput" 
                type="file" 
                class="hidden" 
                accept="video/*" 
                @change="onResumeFileSelect"
              />
              <button 
                @click="$refs.resumeFileInput.click()"
                class="bg-warning text-on-warning px-4 py-2 rounded-lg font-label-md hover:bg-warning/90 transition-colors"
              >
                Select File to Continue Upload
              </button>
            </div>
            <!-- Upload Progress -->
            <div v-if="isUploading" class="mt-3">
              <div class="flex items-center justify-between mb-2">
                <span class="text-sm text-on-warning-container">Uploading...</span>
                <span class="text-sm font-bold text-on-warning-container">{{ uploadProgress }}%</span>
              </div>
              <div class="w-full bg-surface-container-highest rounded-full h-2 overflow-hidden">
                <div class="h-full bg-warning transition-all duration-300" :style="{ width: uploadProgress + '%' }"></div>
              </div>
            </div>
          </div>

          <!-- Loading State -->
          <div v-if="loading" class="flex items-center justify-center min-h-[50vh]">
            <div class="text-center">
              <span class="material-symbols-outlined animate-spin text-4xl text-primary">progress_activity</span>
              <p class="mt-4 text-on-surface-variant">Loading videos...</p>
            </div>
          </div>

          <!-- Empty State -->
          <div v-else-if="!loading && formattedVideos.length === 0" class="flex items-center justify-center min-h-[50vh]">
            <div class="text-center">
              <span class="material-symbols-outlined text-6xl text-on-surface-variant">video_library</span>
              <h2 class="font-headline-lg text-headline-lg text-on-surface mt-4">No videos yet</h2>
              <p class="text-on-surface-variant font-body-lg mt-2">Upload your first video to get started.</p>
              <button
                class="mt-6 px-6 py-3 bg-primary text-on-primary rounded-lg font-bold hover:opacity-90 transition-colors"
                @click="router.push('/upload-video')"
              >
                Upload Video
              </button>
            </div>
          </div>

          <!-- Content Table -->
          <div v-else class="bg-surface-container-low rounded-xl overflow-hidden border border-outline-variant/20 shadow-2xl">
            <div class="overflow-x-auto">
              <table class="w-full text-left border-collapse">
                <thead>
                  <tr class="bg-surface-container-high text-on-surface-variant font-label-md text-label-md uppercase tracking-wider">
                    <th class="px-6 py-4 font-semibold">Video</th>
                    <th class="px-6 py-4 font-semibold">Visibility</th>
                    <th class="px-6 py-4 font-semibold">Date</th>
                    <th class="px-6 py-4 font-semibold">Views</th>
                    <th class="px-6 py-4 font-semibold text-center">Engagement</th>
                    <th class="px-6 py-4 font-semibold text-right">Actions</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-outline-variant/10">
                  <tr
                    v-for="video in formattedVideos"
                    :key="video.video_id"
                    class="video-row transition-colors group cursor-pointer"
                    @click="onRowClick(video)"
                  >
                    <td class="px-6 py-4 min-w-[300px]">
                      <div class="flex gap-4">
                        <div class="relative w-32 h-20 flex-shrink-0 rounded-lg overflow-hidden group-hover:ring-2 ring-primary transition-all bg-surface-container-highest flex items-center justify-center">
                          <span class="material-symbols-outlined text-4xl text-on-surface-variant">play_circle</span>
                        </div>
                        <div class="flex flex-col justify-center">
                          <h3 class="font-headline-md text-sm line-clamp-2 mb-1 group-hover:text-primary transition-colors">{{ video.title }}</h3>
                          <p class="text-xs text-on-surface-variant line-clamp-1">{{ video.description || 'No description' }}</p>
                        </div>
                      </div>
                    </td>
                    <td class="px-6 py-4">
                      <div class="flex items-center gap-2">
                        <button
                          @click.stop="toggleVisibility(video)"
                          class="flex items-center gap-2 px-3 py-1.5 rounded-full transition-colors"
                          :class="video.is_visible ? 'bg-primary/20 text-primary' : 'bg-surface-container-high text-on-surface-variant'"
                        >
                          <span
                            class="material-symbols-outlined text-lg"
                            :style="video.is_visible ? { fontVariationSettings: `'FILL' 1` } : {}"
                          >{{ video.is_visible ? 'public' : 'lock' }}</span>
                          <span class="text-body-sm">{{ video.is_visible ? 'Public' : 'Private' }}</span>
                        </button>
                      </div>
                    </td>
                    <td class="px-6 py-4">
                      <div class="flex flex-col">
                        <span class="text-body-sm font-medium">{{ formatDate(video.created_at) }}</span>
                        <div class="flex items-center gap-2">
                          <span class="text-[10px] text-on-surface-variant">{{ getStatusText(video.status) }}</span>
                          <span v-if="video.status === 0" class="material-symbols-outlined text-xs text-primary animate-spin">sync</span>
                          <span v-if="video.status === 1" class="material-symbols-outlined text-xs text-secondary">cloud_done</span>
                          <span v-if="video.status === 2" class="material-symbols-outlined text-xs text-tertiary">schedule</span>
                          <span v-if="video.status === 3" class="material-symbols-outlined text-xs text-secondary animate-spin">settings</span>
                          <span v-if="video.status === 4" class="material-symbols-outlined text-xs text-success">check_circle</span>
                          <span v-if="video.status === 5" class="material-symbols-outlined text-xs text-error">error</span>
                        </div>
                        <!-- Progress bar for processing videos -->
                        <div v-if="video.status === 2 || video.status === 3" class="mt-2">
                          <div class="flex items-center gap-2">
                            <div class="flex-1 h-1.5 bg-surface-container-high rounded-full overflow-hidden">
                              <div 
                                class="h-full bg-primary transition-all duration-300"
                                :style="{ width: `${video.processing_progress || 0}%` }"
                              ></div>
                            </div>
                            <span class="text-[10px] text-on-surface-variant">{{ video.processing_progress || 0 }}%</span>
                          </div>
                        </div>
                      </div>
                    </td>
                    <td class="px-6 py-4 font-label-md text-label-md text-on-surface">{{ video.total_views }}</td>
                    <td class="px-6 py-4">
                      <div class="flex justify-center items-center gap-4 text-on-surface-variant">
                        <div class="flex items-center gap-1">
                          <span class="material-symbols-outlined text-sm">thumb_up</span>
                          <span class="text-xs">{{ video.total_likes }}</span>
                        </div>
                        <div class="flex items-center gap-1">
                          <span class="material-symbols-outlined text-sm">comment</span>
                          <span class="text-xs">{{ video.total_comments }}</span>
                        </div>
                      </div>
                    </td>
                    <td class="px-6 py-4 text-right">
                      <div class="flex justify-end gap-2">
                        <button
                          class="p-2 hover:bg-surface-container-highest rounded-full text-on-surface-variant hover:text-primary transition-all active:scale-90"
                          title="Edit"
                          @click.stop="handleEditVideo(video)"
                        >
                          <span class="material-symbols-outlined text-xl">edit</span>
                        </button>
                        <button
                          class="p-2 hover:bg-error/10 rounded-full text-on-surface-variant hover:text-error transition-all active:scale-90"
                          title="Delete"
                          @click.stop="handleDeleteVideo(video)"
                        >
                          <span class="material-symbols-outlined text-xl">delete</span>
                        </button>
                      </div>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- Pagination -->
            <div class="bg-surface-container-high px-6 py-4 flex items-center justify-between border-t border-outline-variant/30">
              <p class="text-body-sm text-on-surface-variant">Rows per page: <strong>{{ rowsPerPage }}</strong></p>
              <div class="flex items-center gap-6">
                <span class="text-body-sm text-on-surface-variant">{{ paginationLabel }}</span>
                <div class="flex gap-2">
                  <button
                    class="p-1 rounded-full hover:bg-surface-container-highest text-on-surface-variant disabled:opacity-30"
                    :disabled="currentPage === 1"
                    @click="currentPage--"
                  >
                    <span class="material-symbols-outlined">chevron_left</span>
                  </button>
                  <button
                    class="p-1 rounded-full hover:bg-surface-container-highest text-on-surface-variant disabled:opacity-30"
                    :disabled="currentPage * rowsPerPage >= totalVideos"
                    @click="currentPage++"
                  >
                    <span class="material-symbols-outlined">chevron_right</span>
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Footer Summary -->
          <div class="mt-12 grid grid-cols-1 md:grid-cols-3 gap-gutter-desktop">
            <div
              v-for="stat in computedStats"
              :key="stat.label"
              class="bg-surface-container-low p-6 rounded-xl border border-outline-variant/20 hover:border-primary/50 transition-colors"
            >
              <div class="flex items-center justify-between mb-4">
                <h4 class="text-label-md font-label-md text-on-surface-variant uppercase">{{ stat.label }}</h4>
                <span class="material-symbols-outlined text-primary">{{ stat.icon }}</span>
              </div>
              <div class="text-2xl font-bold">{{ stat.value }}</div>
              <div class="text-xs text-primary mt-2">{{ stat.delta }}</div>
            </div>
          </div>
        </div>
      </main>
  </div>
</template>

<script>
import { useRouter } from 'vue-router'
import { getAllChannelVideos, directUploadVideo, deleteVideo, updateVideoVisibility } from '../service/api.js'

export default {
  name: 'DjtubeCreatorStudio',
  emits: ['edit-video'],
  setup() {
    const router = useRouter()
    return { router }
  },
  props: {
    rowsPerPage: {
      type: Number,
      default: 30,
    },
    stats: {
      type: Array,
      default: () => [],
    },
  },
  data() {
    return {
      searchQuery: '',
      activeTab: 'Videos',
      tabs: ['Videos', 'Live', 'Playlists', 'Podcasts'],
      currentPage: 1,
      channelData: null,
      videos: [],
      loading: true,
      refreshInterval: null,
      totalVideos: 0, // Changed from prop to data property
      // Upload progress tracking
      uploadProgress: 0,
      isUploading: false,
      currentUpload: null,
      showResumeUpload: false,
      pendingUploadData: null,
    }
  },
  computed: {
    formattedVideos() {
      if (!this.searchQuery.trim()) return this.videos
      const q = this.searchQuery.toLowerCase()
      return this.videos.filter(v => v.title.toLowerCase().includes(q))
    },
    paginationLabel() {
      const start = (this.currentPage - 1) * this.rowsPerPage + 1
      const end = Math.min(this.currentPage * this.rowsPerPage, this.totalVideos)
      return `${start}-${end} of ${this.totalVideos}`
    },
    computedStats() {
      if (this.channelData) {
        return [
          { label: 'Total Content', icon: 'movie', value: this.channelData.n_videos || 0, delta: 'Videos' },
          { label: 'Channel Views', icon: 'visibility', value: this.channelData.total_views || 0, delta: 'Total views' },
          { label: 'Total Subscribers', icon: 'group', value: this.channelData.n_subs || 0, delta: 'Subscribers' },
        ]
      }
      return this.stats
    }
  },
  methods: {
    onRowClick(video) {
      this.router.push(`/video/${video.video_id}`)
    },
    formatDate(dateString) {
      if (!dateString) return 'N/A'
      const date = new Date(dateString)
      return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
    },
    getStatusText(status) {
      const statusMap = {
        0: 'Uploading',
        1: 'Uploaded',
        2: 'Queued',
        3: 'Processing',
        4: 'Ready',
        5: 'Failed'
      }
      return statusMap[status] || 'Unknown'
    },
    async fetchChannelData() {
      this.loading = true
      try {
        const apiBaseURL = import.meta.env.VITE_API_URL || '/api/v1'
        const baseURL = apiBaseURL.startsWith('http') ? apiBaseURL : window.location.origin + apiBaseURL
        const response = await fetch(`${baseURL}/channel/my-channel`, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        if (response.ok) {
          this.channelData = await response.json()
          await this.fetchVideos(this.channelData.channel_id)
        }
      } catch (error) {
        console.error('Failed to fetch channel data:', error)
      } finally {
        this.loading = false
      }
    },
    async fetchVideos(channelId) {
      try {
        this.videos = await getAllChannelVideos(channelId)
        this.totalVideos = this.videos.length
      } catch (error) {
        console.error('Failed to fetch videos:', error)
      }
    },
    startAutoRefresh() {
      // Auto-refresh every 5 seconds if there are videos in uploading/uploaded/queued/processing status
      this.refreshInterval = setInterval(() => {
        if (this.channelData) {
          const hasActiveVideos = this.videos.some(v => 
            v.status === 0 || // UPLOADING
            v.status === 1 || // UPLOADED
            v.status === 2 || // QUEUED
            v.status === 3    // PROCESSING
          )
          if (hasActiveVideos) {
            this.fetchVideos(this.channelData.channel_id)
          }
        }
      }, 5000)
    },
    stopAutoRefresh() {
      if (this.refreshInterval) {
        clearInterval(this.refreshInterval)
        this.refreshInterval = null
      }
    },
    async processPendingUpload() {
      try {
        const pendingUploadStr = localStorage.getItem('pendingUpload')
        
        if (pendingUploadStr) {
          const uploadData = JSON.parse(pendingUploadStr)
          console.log('Found pending upload:', uploadData)
          
          this.pendingUploadData = uploadData
          this.showResumeUpload = true
        }
      } catch (error) {
        console.error('Failed to process pending upload:', error)
        localStorage.removeItem('pendingUpload')
      }
    },
    async onResumeFileSelect(event) {
      const file = event.target.files[0]
      if (!file) return

      // Validate file type matches
      if (file.type !== this.pendingUploadData.fileType) {
        alert('Please select the same file type as before: ' + this.pendingUploadData.fileType)
        return
      }

      // Validate file size matches
      const expectedSize = parseInt(localStorage.getItem('pendingFileSize') || '0')
      if (file.size !== expectedSize) {
        alert('Please select the same file. File size does not match.')
        return
      }

      await this.performUpload(file)
    },
    async performUpload(file) {
      try {
        this.isUploading = true
        this.uploadProgress = 0
        
        console.log('Starting direct upload:', file.name)
        
        // Use direct upload through backend to avoid CORS issues
        await directUploadVideo(
          file, 
          this.pendingUploadData.title,
          this.pendingUploadData.description,
          this.pendingUploadData.channelId,
          (progress) => {
            this.uploadProgress = progress
            console.log('Upload progress:', progress)
          }
        )
        
        console.log('Upload completed successfully')
        
        // Clear pending upload data
        localStorage.removeItem('pendingUpload')
        localStorage.removeItem('pendingFileSize')
        
        this.uploadProgress = 100
        this.isUploading = false
        this.showResumeUpload = false
        this.pendingUploadData = null
        
        // Refresh videos to show the new video
        if (this.channelData) {
          await this.fetchVideos(this.channelData.channel_id)
        }
      } catch (error) {
        console.error('Upload failed:', error)
        alert('Upload failed. Please try again.')
        this.isUploading = false
        this.uploadProgress = 0
      }
    },
    cancelPendingUpload() {
      localStorage.removeItem('pendingUpload')
      localStorage.removeItem('pendingFileSize')
      this.showResumeUpload = false
      this.pendingUploadData = null
    },
    async handleDeleteVideo(video) {
      if (!confirm(`Are you sure you want to delete "${video.title}"?`)) {
        return
      }
      
      try {
        await deleteVideo(video.video_id)
        console.log('Video deleted successfully')
        
        // Refresh videos to show the updated list
        if (this.channelData) {
          await this.fetchVideos(this.channelData.channel_id)
        }
      } catch (error) {
        console.error('Failed to delete video:', error)
        alert('Failed to delete video. Please try again.')
      }
    },
    handleEditVideo(video) {
      this.$emit('edit-video', video)
    },
    async toggleVisibility(video) {
      try {
        const newVisibility = !video.is_visible
        await updateVideoVisibility(video.video_id, newVisibility)
        
        // Update local state
        video.is_visible = newVisibility
        
        console.log(`Video ${video.title} is now ${newVisibility ? 'public' : 'private'}`)
      } catch (error) {
        console.error('Failed to update video visibility:', error)
        alert('Failed to update video visibility. Please try again.')
      }
    },
  },
  mounted() {
    this.fetchChannelData()
    this.startAutoRefresh()
    // Check for pending upload
    this.processPendingUpload()
  },
  beforeUnmount() {
    this.stopAutoRefresh()
  },
}
</script>

<style scoped>
.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}

.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: #1c1b1b;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #353534;
  border-radius: 10px;
}

.video-row {
  cursor: pointer;
}
.video-row:hover {
  background-color: rgba(255, 180, 168, 0.05);
}
</style>