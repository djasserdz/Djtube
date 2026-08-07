<template>
  <div class="flex flex-col min-h-screen bg-surface">
    <!-- Loading State -->
    <div v-if="loading" class="flex items-center justify-center min-h-screen">
      <div class="text-center">
        <span class="material-symbols-outlined animate-spin text-4xl text-primary">progress_activity</span>
        <p class="mt-4 text-on-surface-variant">Loading video...</p>
      </div>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="flex items-center justify-center min-h-screen">
      <div class="text-center">
        <span class="material-symbols-outlined text-6xl text-error">error</span>
        <h2 class="font-headline-lg text-headline-lg text-on-surface mt-4">Video not found</h2>
        <p class="text-on-surface-variant font-body-lg mt-2">{{ error }}</p>
        <button
          class="mt-6 px-6 py-3 bg-primary text-on-primary rounded-lg font-bold hover:opacity-90 transition-colors"
          @click="router.push('/home')"
        >
          Go Home
        </button>
      </div>
    </div>

    <!-- Main Content -->
    <main v-else class="flex-1 overflow-y-auto custom-scrollbar">
      <div class="max-w-7xl mx-auto">
        <!-- Video Player Section -->
        <div class="relative bg-black">
          <VideoPlayer :video-url="videoUrl" />
        </div>

        <!-- Video Info Section -->
        <div class="p-6 md:p-10">
          <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <!-- Main Video Info -->
            <div class="lg:col-span-2 space-y-6">
              <!-- Title -->
              <h1 class="font-headline-lg text-headline-lg text-on-surface">{{ video.title }}</h1>
              
              <!-- Channel Info -->
              <div class="flex items-center justify-between">
                <div class="flex items-center gap-4">
                  <div class="w-12 h-12 bg-surface-container-highest rounded-full flex items-center justify-center">
                    <span class="material-symbols-outlined text-2xl text-on-surface-variant">account_circle</span>
                  </div>
                  <div>
                    <h3 class="font-headline-md text-headline-md text-on-surface">{{ channelName }}</h3>
                    <p class="text-sm text-on-surface-variant">{{ formattedVideoCount }} videos</p>
                  </div>
                </div>
                <button class="px-4 py-2 bg-primary text-on-primary rounded-lg font-bold hover:opacity-90 transition-colors">
                  Subscribe
                </button>
              </div>

              <!-- Description -->
              <div class="bg-surface-container-low rounded-xl p-4">
                <p class="text-on-surface font-body-sm whitespace-pre-wrap">{{ video.description || 'No description' }}</p>
              </div>

              <!-- Engagement -->
              <div class="flex items-center gap-6">
                <div class="flex items-center gap-2">
                  <button 
                    class="flex items-center gap-2 px-4 py-2 bg-surface-container-high rounded-lg hover:bg-surface-container-highest transition-colors"
                    @click="toggleLike"
                  >
                    <span class="material-symbols-outlined" :class="isLiked ? 'text-primary' : 'text-on-surface-variant'">
                      {{ isLiked ? 'thumb_up' : 'thumb_up' }}
                    </span>
                    <span class="text-on-surface">{{ video.total_likes }}</span>
                  </button>
                </div>
                
                <div class="flex items-center gap-2">
                  <button class="flex items-center gap-2 px-4 py-2 bg-surface-container-high rounded-lg hover:bg-surface-container-highest transition-colors">
                    <span class="material-symbols-outlined text-on-surface-variant">share</span>
                    <span class="text-on-surface">Share</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- Sidebar -->
            <div class="space-y-4">
              <h3 class="font-label-md text-label-md text-on-surface font-bold uppercase tracking-wider">Up Next</h3>
              
              <div v-if="recommendedVideos.length === 0" class="text-center py-8">
                <span class="material-symbols-outlined text-4xl text-on-surface-variant">video_library</span>
                <p class="text-on-surface-variant mt-2">No recommendations yet</p>
              </div>
              
              <div v-else class="space-y-3">
                <div 
                  v-for="recVideo in recommendedVideos" 
                  :key="recVideo.video_id"
                  class="flex gap-3 cursor-pointer hover:bg-surface-container-low rounded-lg p-2 transition-colors"
                  @click="router.push(`/video/${recVideo.video_id}`)"
                >
                  <div class="relative w-40 h-24 flex-shrink-0 rounded-lg overflow-hidden bg-surface-container-highest flex items-center justify-center">
                    <span class="material-symbols-outlined text-2xl text-on-surface-variant">play_circle</span>
                  </div>
                  <div class="flex flex-col justify-center">
                    <h4 class="font-headline-sm text-sm line-clamp-2 text-on-surface">{{ recVideo.title }}</h4>
                    <p class="text-xs text-on-surface-variant mt-1">{{ channelName }}</p>
                    <p class="text-xs text-on-surface-variant">{{ recVideo.total_views }} views</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import { useRouter, useRoute } from 'vue-router'
import VideoPlayer from '../components/video/VideoPlayer.vue'
import { getChannelVideos } from '../service/api.js'

export default {
  name: 'VideoPage',
  components: {
    VideoPlayer
  },
  setup() {
    const router = useRouter()
    const route = useRoute()
    return { router, route }
  },
  data() {
    return {
      video: null,
      channelName: 'Channel',
      loading: true,
      error: null,
      isLiked: false,
      recommendedVideos: []
    }
  },
  computed: {
    videoUrl() {
      if (!this.video || !this.video.storage_path) return ''
      // Construct HLS URL using public MinIO endpoint
      const minioEndpoint = import.meta.env.VITE_MINIO_ENDPOINT || 'http://105.106.158.164:9000'
      return `${minioEndpoint}/videos/${this.video.storage_path}/master.m3u8`
    },
    formattedVideoCount() {
      return this.recommendedVideos.length
    }
  },
  async mounted() {
    await this.fetchVideo()
  },
  methods: {
    async fetchVideo() {
      try {
        const videoId = this.route.params.videoId
        const token = localStorage.getItem('token')
        const apiBaseURL = import.meta.env.VITE_API_URL || '/api/v1'
        const apiUrl = apiBaseURL.startsWith('http') ? apiBaseURL : window.location.origin + apiBaseURL

        const response = await fetch(`${apiUrl}/videos/${videoId}`, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })
        
        if (response.ok) {
          this.video = await response.json()
          
          // Fetch channel info
          await this.fetchChannelInfo(this.video.channel_id)
          
          // Fetch recommended videos from same channel
          await this.fetchRecommendedVideos(this.video.channel_id, videoId)
        } else {
          this.error = 'Failed to load video'
        }
      } catch (error) {
        console.error('Failed to fetch video:', error)
        this.error = 'Failed to load video'
      } finally {
        this.loading = false
      }
    },

    async fetchChannelInfo(channelId) {
      try {
        const token = localStorage.getItem('token')
        const apiBaseURL = import.meta.env.VITE_API_URL || '/api/v1'
        const apiUrl = apiBaseURL.startsWith('http') ? apiBaseURL : window.location.origin + apiBaseURL

        const response = await fetch(`${apiUrl}/channel/${channelId}`, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })
        
        if (response.ok) {
          const channel = await response.json()
          this.channelName = channel.display_name || channel.handle
        }
      } catch (error) {
        console.error('Failed to fetch channel info:', error)
      }
    },
    
    async fetchRecommendedVideos(channelId, currentVideoId) {
      try {
        const videos = await getChannelVideos(channelId, 0, 10)
        // Filter out current video and limit to 5 recommendations
        this.recommendedVideos = videos
          .filter(v => v.video_id !== currentVideoId)
          .slice(0, 5)
      } catch (error) {
        console.error('Failed to fetch recommended videos:', error)
      }
    },
    
    toggleLike() {
      this.isLiked = !this.isLiked
      // TODO: Implement like API call
    }
  }
}
</script>

<style scoped>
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

.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}

.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
