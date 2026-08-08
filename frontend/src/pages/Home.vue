<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import CategoryChips from '../components/video/CategoryChips.vue'
import HeroBanner from '../components/video/HeroBanner.vue'
import VideoCard from '../components/video/VideoCard.vue'
import AppFooter from '../components/layout/AppFooter.vue'
import { getPublicVideos } from '../service/api.js'
import { heroVideo } from '../data/videos.js'

const router = useRouter()
const videos = ref([])
const loading = ref(true)
const error = ref(null)

const footerLinks = [
  'About',
  'Press',
  'Copyright',
  'Contact us',
  'Creators',
  'Advertise',
  'Developers',
  'Terms',
  'Privacy',
  'Policy & Safety'
]

async function fetchVideos() {
  try {
    loading.value = true
    error.value = null
    const fetchedVideos = await getPublicVideos(0, 8)
    
    // Fetch channel info for each video
    const videosWithChannels = await Promise.all(fetchedVideos.map(async (video) => {
      let channelName = 'Unknown Channel'
      try {
        const token = localStorage.getItem('token')
        const apiBaseURL = import.meta.env.VITE_API_URL || '/api/v1'
        const baseURL = apiBaseURL.startsWith('http') ? apiBaseURL : window.location.origin + apiBaseURL
        
        const headers = {}
        if (token) {
          headers['Authorization'] = `Bearer ${token}`
        }
        
        const response = await fetch(`${baseURL}/channel/${video.channel_id}`, {
          headers
        })
        if (response.ok) {
          const channel = await response.json()
          channelName = channel.display_name || channel.handle
        }
      } catch (err) {
        console.error('Failed to fetch channel info:', err)
      }
      
      return {
        videoId: video.video_id,
        thumbnail: 'https://via.placeholder.com/320x180?text=Video+Thumbnail', // Placeholder thumbnail
        thumbnailAlt: video.title,
        duration: video.duration_seconds ? formatDuration(video.duration_seconds) : '0:00',
        avatar: 'https://via.placeholder.com/40x40?text=Avatar', // Placeholder avatar
        avatarAlt: 'Channel avatar',
        title: video.title,
        channel: channelName,
        views: formatViews(video.total_views),
        uploaded: formatDate(video.created_at)
      }
    }))
    
    videos.value = videosWithChannels
  } catch (err) {
    console.error('Failed to fetch videos:', err)
    error.value = 'Failed to load videos'
  } finally {
    loading.value = false
  }
}

function formatDuration(seconds) {
  if (!seconds) return '0:00'
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

function formatViews(views) {
  if (!views) return '0'
  if (views >= 1000000) return `${(views / 1000000).toFixed(1)}M`
  if (views >= 1000) return `${(views / 1000).toFixed(1)}K`
  return views.toString()
}

function formatDate(dateString) {
  if (!dateString) return 'Unknown'
  const date = new Date(dateString)
  const now = new Date()
  const diffTime = Math.abs(now - date)
  const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24))
  
  if (diffDays === 1) return '1 day ago'
  if (diffDays < 7) return `${diffDays} days ago`
  if (diffDays < 30) return `${Math.floor(diffDays / 7)} weeks ago`
  if (diffDays < 365) return `${Math.floor(diffDays / 30)} months ago`
  return `${Math.floor(diffDays / 365)} years ago`
}

onMounted(() => {
  fetchVideos()
})
</script>

<template>
  <div>
    <CategoryChips />

    <HeroBanner
      :image="heroVideo.image"
      :image-alt="heroVideo.imageAlt"
      :badge="heroVideo.badge"
      :meta="heroVideo.meta"
      :title="heroVideo.title"
    />

    <!-- Loading State -->
    <div v-if="loading" class="flex items-center justify-center py-16">
      <div class="text-center">
        <span class="material-symbols-outlined animate-spin text-4xl text-primary">progress_activity</span>
        <p class="mt-4 text-on-surface-variant">Loading videos...</p>
      </div>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="flex items-center justify-center py-16">
      <div class="text-center">
        <span class="material-symbols-outlined text-6xl text-error">error</span>
        <h2 class="font-headline-lg text-headline-lg text-on-surface mt-4">{{ error }}</h2>
        <button @click="fetchVideos" class="mt-4 px-6 py-2 bg-primary text-on-primary rounded-lg">Retry</button>
      </div>
    </div>

    <!-- Empty State -->
    <div v-else-if="videos.length === 0" class="flex items-center justify-center py-16">
      <div class="text-center">
        <span class="material-symbols-outlined text-6xl text-on-surface-variant">video_library</span>
        <h2 class="font-headline-lg text-headline-lg text-on-surface mt-4">No videos yet</h2>
        <p class="text-on-surface-variant font-body-lg mt-2">Be the first to publish a video!</p>
      </div>
    </div>

    <!-- Video Grid -->
    <section v-else>
      <div class="flex justify-between items-center mb-6">
        <h2 class="font-headline-lg text-headline-lg text-on-surface">Recommended for you</h2>
        <button class="text-primary font-label-md text-label-md hover:underline flex items-center gap-1">
          View all <span class="material-symbols-outlined text-sm">chevron_right</span>
        </button>
      </div>

      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-x-6 gap-y-10">
        <VideoCard
          v-for="video in videos"
          :key="video.videoId"
          :video-id="video.videoId"
          :thumbnail="video.thumbnail"
          :thumbnail-alt="video.thumbnailAlt"
          :duration="video.duration"
          :avatar="video.avatar"
          :avatar-alt="video.avatarAlt"
          :title="video.title"
          :channel="video.channel"
          :views="video.views"
          :uploaded="video.uploaded"
        />
      </div>
    </section>

    <AppFooter class="mt-20" :links="footerLinks" show-brand />
  </div>
</template>
