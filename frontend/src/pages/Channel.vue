<template>
  <div class="max-w-[1200px] mx-auto w-full pb-32">
    <!-- Loading State -->
    <div v-if="loading" class="flex items-center justify-center min-h-[50vh]">
      <div class="text-center">
        <span class="material-symbols-outlined animate-spin text-4xl text-primary">progress_activity</span>
        <p class="mt-4 text-on-surface-variant">Loading channel...</p>
      </div>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="flex items-center justify-center min-h-[50vh]">
      <div class="text-center">
        <span class="material-symbols-outlined text-6xl text-error">error</span>
        <h2 class="font-headline-lg text-headline-lg text-on-surface mt-4">{{ error }}</h2>
        <button @click="fetchChannel" class="mt-4 px-6 py-2 bg-primary text-on-primary rounded-lg">Retry</button>
      </div>
    </div>

    <!-- Channel Content -->
    <div v-else-if="channel" class="space-y-8">
      <!-- Channel Banner -->
      <div class="relative w-full aspect-[21/9] rounded-xl overflow-hidden bg-surface-container-high">
        <img
          v-if="channel.banner_url"
          :src="getMinioUrl(channel.banner_url)"
          :alt="`${channel.display_name || 'Channel'} banner`"
          class="w-full h-full object-cover"
          @error="handleImageError"
        />
        <div v-else class="w-full h-full bg-surface-container-highest flex items-center justify-center">
          <span class="material-symbols-outlined text-6xl text-on-surface-variant">banner</span>
        </div>
      </div>

      <!-- Channel Header -->
      <div class="flex flex-col md:flex-row gap-6 items-start md:items-center -mt-16 md:-mt-12 px-4 md:px-0">
        <!-- Channel Avatar -->
        <div class="relative">
          <div class="w-32 h-32 md:w-40 md:h-40 rounded-full overflow-hidden border-4 border-background bg-surface-container-high shadow-xl">
            <img
              v-if="channel.avatar_url"
              :src="getMinioUrl(channel.avatar_url)"
              :alt="`${channel.display_name || 'Channel'} avatar`"
              class="w-full h-full object-cover"
              @error="handleImageError"
            />
            <div v-else class="w-full h-full flex items-center justify-center bg-surface-container-highest">
              <span class="material-symbols-outlined text-4xl text-on-surface-variant">account_circle</span>
            </div>
          </div>
        </div>

        <!-- Channel Info -->
        <div class="flex-1">
          <h1 class="font-headline-lg text-headline-lg text-on-surface">{{ channel.display_name || 'Unknown Channel' }}</h1>
          <p class="font-body-lg text-body-lg text-on-surface-variant">@{{ channel.handle || 'unknown' }}</p>
          <p v-if="channel.description" class="font-body-md text-body-md text-on-surface mt-2 max-w-2xl">{{ channel.description }}</p>

          <div class="flex items-center gap-6 mt-4">
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-on-surface-variant">video_library</span>
              <span class="font-label-md text-label-md text-on-surface">{{ channel.n_videos || 0 }} videos</span>
            </div>
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-on-surface-variant">subscriptions</span>
              <span class="font-label-md text-label-md text-on-surface">{{ channel.n_subs || 0 }} subscribers</span>
            </div>
          </div>
        </div>

        <!-- Action Buttons -->
        <div class="flex gap-3">
          <button 
            class="bg-primary text-on-primary font-bold px-6 py-3 rounded-full hover:opacity-90 transition-colors"
            @click="toggleSubscribe"
          >
            {{ isSubscribed ? 'Subscribed' : 'Subscribe' }}
          </button>
          <button class="bg-surface-container-high text-on-surface font-bold px-6 py-3 rounded-full hover:bg-surface-container-highest transition-colors">
            <span class="material-symbols-outlined">share</span>
          </button>
        </div>
      </div>

      <!-- Channel Videos Section -->
      <section class="mt-8">
        <div class="flex justify-between items-center mb-6">
          <h2 class="font-headline-md text-headline-md text-on-surface">Videos</h2>
          <div class="flex gap-2">
            <button class="px-4 py-2 bg-surface-container-high rounded-lg text-on-surface font-label-md hover:bg-surface-container-highest transition-colors">
              Latest
            </button>
            <button class="px-4 py-2 bg-surface-container-low rounded-lg text-on-surface-variant font-label-md hover:bg-surface-container-high transition-colors">
              Popular
            </button>
            <button class="px-4 py-2 bg-surface-container-low rounded-lg text-on-surface-variant font-label-md hover:bg-surface-container-high transition-colors">
              Oldest
            </button>
          </div>
        </div>

        <!-- Video Grid -->
        <div v-if="!loading && channelVideos.length > 0" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
          <div 
            v-for="video in channelVideos" 
            :key="video.video_id" 
            class="group cursor-pointer"
            @click="() => router.push(`/video/${video.video_id}`)"
          >
            <div class="relative aspect-video rounded-xl overflow-hidden bg-surface-container-high mb-3">
              <div class="absolute inset-0 bg-surface-container-highest flex items-center justify-center">
                <span class="material-symbols-outlined text-4xl text-on-surface-variant">play_circle</span>
              </div>
              <div class="absolute bottom-2 right-2 bg-black/80 text-white text-xs px-2 py-1 rounded">
                {{ video.duration_seconds ? formatDuration(video.duration_seconds) : '0:00' }}
              </div>
            </div>
            <h3 class="font-label-md text-label-md text-on-surface group-hover:text-primary transition-colors line-clamp-2">
              {{ video.title }}
            </h3>
            <p class="font-body-sm text-body-sm text-on-surface-variant mt-1">
              {{ channel.display_name }} • {{ video.total_views }} views • {{ formatDate(video.created_at) }}
            </p>
          </div>
        </div>

        <!-- Empty State -->
        <div v-else-if="!loading && channelVideos.length === 0" class="text-center py-16 bg-surface-container-low rounded-xl">
          <span class="material-symbols-outlined text-6xl text-on-surface-variant">video_library</span>
          <h3 class="font-headline-md text-headline-md text-on-surface mt-4">No videos yet</h3>
          <p class="font-body-lg text-body-lg text-on-surface-variant mt-2">This channel hasn't uploaded any videos.</p>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useChannelStore } from '../stores/ChannelStore'
import { getChannelVideos, toggleChannelSubscription, getChannelSubscriptionStatus } from '../service/api.js'

const route = useRoute()
const router = useRouter()
const channelStore = useChannelStore()

const loading = ref(true)
const error = ref(null)
const channel = ref(null)
const channelVideos = ref([])
const isSubscribed = ref(false)

const API_URL = import.meta.env.VITE_API_URL || '/api/v1' // API URL with /v1 prefix

function getMinioUrl(objectName) {
  if (!objectName) return null
  // The objectName now includes the full path (channels/user_id/date/filename)
  // Split into bucket and path for the API endpoint
  if (objectName.startsWith('channels/')) {
    const parts = objectName.split('/')
    const bucket = parts[0] // 'channels'
    const path = parts.slice(1).join('/') // 'user_id/date/filename'
    return `${API_URL}/channel/file/${bucket}/${path}`
  }
  // Fallback for old format (just filename)
  return `${API_URL}/channel/file/channels/${objectName}`
}

function formatDuration(seconds) {
  if (!seconds) return '0:00'
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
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

function handleImageError(event) {
  console.error('Image failed to load:', event.target.src)
  event.target.style.display = 'none'
}

async function fetchChannel() {
  loading.value = true
  error.value = null

  try {
    const handle = route.params.handle || route.params.id
    console.log('Fetching channel with handle/id:', handle)
    
    let response

    if (route.params.handle) {
      console.log('Fetching by handle')
      response = await channelStore.get_by_handle(handle)
    } else {
      console.log('Fetching by id')
      response = await channelStore.get_by_id(handle)
    }

    console.log('Channel response:', response)
    channel.value = response
    
    // Fetch channel videos
    if (response && response.channel_id) {
      console.log('Fetching videos for channel:', response.channel_id)
      await fetchChannelVideos(response.channel_id)
    }
  } catch (err) {
    console.error('Error fetching channel:', err)
    error.value = `Failed to load channel: ${err.message || 'Unknown error'}`
  } finally {
    loading.value = false
  }
}

async function fetchChannelVideos(channelId) {
  try {
    console.log('Fetching channel videos for:', channelId)
    const videos = await getChannelVideos(channelId, 0, 20)
    console.log('Channel videos received:', videos)
    channelVideos.value = videos.filter(v => v.status === 4) // Only show READY videos
    console.log('Filtered READY videos:', channelVideos.value)
  } catch (err) {
    console.error('Error fetching channel videos:', err)
  }
}

async function toggleSubscribe() {
  if (!localStorage.getItem('token')) {
    // Guest user - redirect to login
    router.push('/login')
    return
  }
  try {
    if (!channel.value) return
    const result = await toggleChannelSubscription(channel.value.channel_id)
    isSubscribed.value = result.subscribed
    channel.value.n_subs = result.n_subs
  } catch (err) {
    console.error('Error toggling subscription:', err)
  }
}

async function fetchSubscriptionStatus() {
  if (!localStorage.getItem('token')) {
    // Guest user - not subscribed
    isSubscribed.value = false
    return
  }
  try {
    if (!channel.value) return
    const status = await getChannelSubscriptionStatus(channel.value.channel_id)
    isSubscribed.value = status.subscribed
  } catch (err) {
    console.error('Error fetching subscription status:', err)
  }
}

onMounted(() => {
  fetchChannel()
  // Fetch subscription status after channel is loaded
  setTimeout(() => {
    if (channel.value) {
      fetchSubscriptionStatus()
    }
  }, 500)
})
</script>

<style scoped>
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>