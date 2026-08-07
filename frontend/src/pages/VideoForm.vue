<template>
  <div class="flex flex-col min-h-screen bg-surface">
    <!-- Loading State -->
    <div v-if="loading" class="flex items-center justify-center min-h-screen">
      <div class="text-center">
        <span class="material-symbols-outlined animate-spin text-4xl text-primary">progress_activity</span>
        <p class="mt-4 text-on-surface-variant">Loading...</p>
      </div>
    </div>

    <!-- No Channel State -->
    <div v-else-if="channelId === null" class="flex items-center justify-center min-h-screen">
      <div class="text-center">
        <span class="material-symbols-outlined text-6xl text-on-surface-variant">add_business</span>
        <h2 class="font-headline-lg text-headline-lg text-on-surface mt-4">You don't have a channel yet</h2>
        <p class="text-on-surface-variant font-body-lg mt-2">Create your channel to start uploading videos.</p>
        <router-link to="/create-channel" class="inline-block mt-6 px-6 py-3 bg-primary text-on-primary rounded-lg font-bold hover:opacity-90 transition-colors">
          Create Channel
        </router-link>
      </div>
    </div>

    <!-- Main Content (Upload Page) -->
    <main v-else class="flex-1 overflow-y-auto custom-scrollbar p-6 md:p-10 bg-surface">
        <div class="max-w-4xl mx-auto space-y-8">
          <!-- Header -->
          <div class="flex justify-between items-end border-b border-outline-variant pb-6">
            <div>
              <h2 class="font-headline-lg text-headline-lg text-on-surface">Upload Videos</h2>
              <p class="text-on-surface-variant font-body-sm">Post videos to your account</p>
            </div>
            <div class="flex items-center gap-3">
              <button
                class="px-6 py-2 bg-surface-container-high text-on-surface-variant font-bold rounded-lg hover:bg-surface-container-highest transition-colors"
                @click="onCancel"
              >
                Cancel
              </button>
              <button
                class="px-6 py-2 bg-primary text-on-primary font-bold rounded-lg hover:opacity-90 transition-colors"
                :disabled="!canPublish"
                @click="onPublish"
              >
                Publish
              </button>
            </div>
          </div>

          <!-- Upload Form -->
          <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
            <!-- Left Side - File Upload and Details -->
            <div class="md:col-span-2 space-y-6">
              <!-- File Upload Area -->
              <div
                class="aspect-video glass-card rounded-2xl border-2 border-dashed flex flex-col items-center justify-center cursor-pointer transition-all"
                :class="isDragging ? 'border-primary bg-primary/5' : 'border-outline-variant hover:border-primary'"
                @dragover.prevent="isDragging = true"
                @dragleave.prevent="isDragging = false"
                @drop.prevent="onFileDrop"
                @click="triggerFileSelect"
              >
                <template v-if="!selectedFile">
                  <span class="material-symbols-outlined text-6xl text-on-surface-variant mb-4">cloud_upload</span>
                  <h3 class="font-headline-md text-headline-md text-on-surface mb-2">Drag and drop video files to upload</h3>
                  <p class="text-on-surface-variant font-body-sm">Your videos will be private until you publish them.</p>
                </template>
                <template v-else>
                  <div class="text-center">
                    <span class="material-symbols-outlined text-6xl text-primary">check_circle</span>
                    <h3 class="font-headline-md text-headline-md text-on-surface">{{ selectedFile.name }}</h3>
                    <p class="text-on-surface-variant font-label-md mt-4">
                      Video selected. Click Publish to start upload.
                    </p>
                  </div>
                </template>
                <input ref="fileInput" class="hidden" type="file" accept="video/*" @change="onFileInputChange" @click.stop />
              </div>

              <!-- Title and Description -->
              <div class="space-y-6">
                <div>
                  <label class="font-label-md text-label-md text-on-surface-variant block uppercase tracking-wider mb-2">Title (required)</label>
                  <input
                    v-model="title"
                    class="w-full bg-surface-container border border-outline-variant rounded-xl p-4 text-on-surface focus:ring-1 focus:ring-primary focus:border-primary outline-none"
                    placeholder="Add a title that describes your video"
                    type="text"
                  />
                </div>
                <div>
                  <label class="font-label-md text-label-md text-on-surface-variant block uppercase tracking-wider mb-2">Description</label>
                  <div class="bg-surface-container border border-outline-variant rounded-xl overflow-hidden focus-within:border-primary transition-colors">
                    <textarea
                      v-model="description"
                      class="w-full bg-transparent border-none p-4 text-on-surface focus:ring-0 resize-none font-body-sm"
                      placeholder="Tell viewers about your video"
                      rows="6"
                    ></textarea>
                  </div>
                </div>
              </div>
            </div>

            <!-- Right Side - Status -->
            <div class="space-y-6">
              <div class="glass-card rounded-2xl p-6 space-y-4">
                <h4 class="font-label-md text-label-md text-on-surface font-bold uppercase tracking-wider">Status</h4>
                <div class="space-y-3">
                  <div class="flex items-center justify-between">
                    <span class="text-on-surface-variant font-body-sm">File Name</span>
                    <span class="text-on-surface font-body-sm truncate max-w-[150px]">{{ selectedFile ? selectedFile.name : 'No file selected' }}</span>
                  </div>
                  <div class="flex items-center justify-between">
                    <span class="text-on-surface-variant font-body-sm">Status</span>
                    <span class="text-on-surface font-body-sm">{{ selectedFile ? 'Ready to publish' : 'Select a file' }}</span>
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
import { useRouter } from 'vue-router'
import { initiateVideoUpload } from '../service/api.js'

export default {
  name: 'DjtubeUploadVideo',
  setup() {
    const router = useRouter()
    return { router }
  },
  props: {
    avatarSrc: {
      type: String,
      default:
        'https://lh3.googleusercontent.com/aida-public/AB6AXuCfG6WfTx95484HcmB0bKGQynYXJ1MACaQiEYzguFwz-HfP9xjcwqHwolvvUHocN3xjsFWzxld4umsy8ftF3Dl142ggYg4hHuZ2fptNih3CBitFJRi6XCjRYp4rcXOzgl7bhnJ-MQD6Ijije4hO_2htRBcR29N_urFFRKB2UyLVE91YbY0uJATroQp3Tc8Qoq_fFKtY3ry7kGMPmFarRnD_tkps9iqidcbUUlEApwetTNJ-ncIwacg',
    },
    avatarAlt: {
      type: String,
      default: 'Creator profile avatar',
    },
  },
  data() {
    return {
      visibilityOptions: [
        { value: 'public', label: 'Public', description: 'Everyone can see your video' },
        { value: 'private', label: 'Private', description: 'Only you and people you choose' },
      ],
      isDragging: false,
      selectedFile: null,
      title: '',
      description: '',
      videoLink: 'djtube.com/watch?v=pending...',
      visibility: 'public',
      videoId: null,
      channelId: null, // Will be set to null if no channel exists
      loading: true,
    }
  },
  computed: {
    canPublish() {
      return !!this.selectedFile && this.title.trim().length > 0
    },
  },
  beforeUnmount() {
    // Cleanup if needed
  },
  async mounted() {
    // Get user's channel ID
    try {
      const token = localStorage.getItem('token')
      const apiBaseURL = import.meta.env.VITE_API_URL || '/api/v1'
      const apiUrl = apiBaseURL.startsWith('http') ? apiBaseURL : window.location.origin + apiBaseURL

      console.log('Token exists:', !!token)
      console.log('API URL:', apiUrl)
      
      const response = await fetch(`${apiUrl}/channel/my-channel`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      })
      
      console.log('Response status:', response.status)
      console.log('Response ok:', response.ok)
      
      if (response.ok) {
        const channel = await response.json()
        console.log('Channel data:', channel)
        this.channelId = channel.channel_id
      } else {
        const errorText = await response.text()
        console.error('Failed to get channel:', response.status, errorText)
        this.channelId = null
      }
    } catch (error) {
      console.error('Failed to get channel:', error)
      this.channelId = null
    } finally {
      this.loading = false
    }
  },
  methods: {
    triggerFileSelect() {
      this.$refs.fileInput.click()
    },
    onFileInputChange(event) {
      const file = event.target.files[0]
      if (file) {
        this.handleFileUpload(file)
      }
    },
    onFileDrop(event) {
      this.isDragging = false
      const file = event.dataTransfer.files[0]
      if (file && file.type.startsWith('video/')) {
        this.handleFileUpload(file)
      } else {
        alert('Please upload a video file')
      }
    },
    async handleFileUpload(file) {
      // Just store the file, don't upload yet
      this.selectedFile = file
      this.uploadProgress = 0
      this.$emit('file-selected', { type: 'video', file })
    },
    onCancel() {
      this.$emit('cancel')
    },
    async onPublish() {
      if (!this.canPublish) return
      if (!this.selectedFile) return

      try {
        // Store minimal upload data in localStorage (no file storage)
        const uploadData = {
          channelId: this.channelId,
          title: this.title,
          description: this.description,
          fileName: this.selectedFile.name,
          fileType: this.selectedFile.type
        }
        localStorage.setItem('pendingUpload', JSON.stringify(uploadData))

        // Store file size to validate later
        localStorage.setItem('pendingFileSize', this.selectedFile.size.toString())

        // Clear form and redirect immediately
        this.selectedFile = null
        this.title = ''
        this.description = ''
        window.location.href = '/channel-stats'

      } catch (error) {
        console.error('Failed to initiate upload:', error)
        alert('Failed to start upload. Please try again.')
      }
    },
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
</style>