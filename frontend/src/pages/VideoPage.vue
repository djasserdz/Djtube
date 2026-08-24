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
                <button 
                  class="px-4 py-2 bg-primary text-on-primary rounded-lg font-bold hover:opacity-90 transition-colors"
                  @click="toggleSubscribe"
                >
                  {{ isSubscribed ? 'Subscribed' : 'Subscribe' }}
                </button>
              </div>

              <!-- Description -->
              <div class="bg-surface-container-low rounded-xl p-4">
                <p class="text-on-surface font-body-sm whitespace-pre-wrap">{{ video.description || 'No description' }}</p>
              </div>

              <!-- Comments Section -->
              <div class="bg-surface-container-low rounded-xl p-4 mt-6">
                <h3 class="font-label-md text-label-md text-on-surface font-bold uppercase tracking-wider mb-4">Comments</h3>
                <div class="flex gap-3 mb-4">
                  <input 
                    type="text" 
                    placeholder="Add a comment..." 
                    class="flex-1 bg-surface-container-highest rounded-lg px-4 py-2 text-on-surface placeholder:text-on-surface-variant/50 border-none focus:ring-0"
                  />
                  <button class="px-4 py-2 bg-primary text-on-primary rounded-lg font-bold hover:opacity-90 transition-colors">
                    Comment
                  </button>
                </div>
                <div class="text-sm text-on-surface-variant text-center py-4">
                  Comments feature coming soon
                </div>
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
import { getChannelVideos, incrementVideoView, toggleVideoLike, getVideoLikeStatus, toggleChannelSubscription, getChannelSubscriptionStatus } from '../service/api.js'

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
      isSubscribed: false,
      recommendedVideos: []
    }
  },
  computed: {
    videoUrl() {
      if (!this.video || !this.video.storage_path) return ''
      // Use backend streaming endpoint to avoid CORS issues
      const apiBaseURL = import.meta.env.VITE_API_URL || '/api/v1'
      const apiUrl = apiBaseURL.startsWith('http') ? apiBaseURL : window.location.origin + apiBaseURL
      
      // Construct streaming URL using backend endpoint
      // storage_path format: user_id/date/video_uuid/processed
      return `${apiUrl}/videos/stream/${this.video.storage_path}/master.m3u8`
    },
    formattedVideoCount() {
      return this.recommendedVideos.length
    }
  },
  async mounted() {
    await this.fetchVideo()
    if (this.video) {
      await this.fetchLikeStatus()
      await this.fetchSubscriptionStatus()
      await this.incrementView()
    }
  },
  methods: {
    async fetchVideo() {
      try {
        const videoId = this.route.params.videoId
        const token = localStorage.getItem('token')
        const apiBaseURL = import.meta.env.VITE_API_URL || '/api/v1'
        const apiUrl = apiBaseURL.startsWith('http') ? apiBaseURL : window.location.origin + apiBaseURL

        const headers = {}
        if (token) {
          headers['Authorization'] = `Bearer ${token}`
        }

        const response = await fetch(`${apiUrl}/videos/${videoId}`, {
          headers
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

        const headers = {}
        if (token) {
          headers['Authorization'] = `Bearer ${token}`
        }

        const response = await fetch(`${apiUrl}/channel/${channelId}`, {
          headers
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
    
    async toggleLike() {
      if (!localStorage.getItem('token')) {
        // Guest user - redirect to login
        this.$router.push('/login')
        return
      }
      try {
        const result = await toggleVideoLike(this.video.video_id)
        this.isLiked = result.liked
        this.video.total_likes = result.total_likes
      } catch (error) {
        console.error('Failed to toggle like:', error)
      }
    },
    
    async toggleSubscribe() {
      if (!localStorage.getItem('token')) {
        // Guest user - redirect to login
        this.$router.push('/login')
        return
      }
      try {
        const result = await toggleChannelSubscription(this.video.channel_id)
        this.isSubscribed = result.subscribed
        // Update channel subscriber count if needed
      } catch (error) {
        console.error('Failed to toggle subscription:', error)
      }
    },
    
    async fetchLikeStatus() {
      if (!localStorage.getItem('token')) {
        // Guest user - not liked
        this.isLiked = false
        return
      }
      try {
        const status = await getVideoLikeStatus(this.video.video_id)
        this.isLiked = status.liked
      } catch (error) {
        console.error('Failed to fetch like status:', error)
      }
    },
    
    async fetchSubscriptionStatus() {
      if (!localStorage.getItem('token')) {
        // Guest user - not subscribed
        this.isSubscribed = false
        return
      }
      try {
        const status = await getChannelSubscriptionStatus(this.video.channel_id)
        this.isSubscribed = status.subscribed
      } catch (error) {
        console.error('Failed to fetch subscription status:', error)
      }
    },
    
    async incrementView() {
      try {
        await incrementVideoView(this.video.video_id)
      } catch (error) {
        console.error('Failed to increment view:', error)
      }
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
