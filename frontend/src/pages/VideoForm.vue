<template>
  <div class="flex flex-col min-h-screen bg-surface">
    <!-- TopAppBar -->
    <header class="bg-surface sticky top-0 z-[60] flex justify-between items-center w-full px-margin-mobile md:px-margin-desktop h-16 bg-surface-dim">
      <div class="flex items-center gap-4">
        <span class="material-symbols-outlined text-on-surface cursor-pointer md:hidden">menu</span>
        <h1 class="font-display-lg text-display-lg font-extrabold text-primary tracking-tighter cursor-pointer">Djtube</h1>
      </div>
      <div class="hidden md:flex flex-1 max-w-2xl px-8">
        <div class="relative w-full">
          <input
            v-model="searchQuery"
            class="w-full bg-surface-container-low border border-outline-variant rounded-full py-2 px-6 text-on-surface focus:ring-1 focus:ring-primary"
            placeholder="Search"
            type="text"
          />
          <button class="absolute right-4 top-1/2 -translate-y-1/2 text-on-surface-variant">
            <span class="material-symbols-outlined">search</span>
          </button>
        </div>
      </div>
      <div class="flex items-center gap-6">
        <button class="text-on-surface-variant hover:text-primary transition-colors">
          <span class="material-symbols-outlined">notifications</span>
        </button>
        <button class="w-8 h-8 rounded-full overflow-hidden border border-outline-variant">
          <img class="w-full h-full object-cover" :alt="avatarAlt" :src="avatarSrc" />
        </button>
      </div>
    </header>

    <div class="flex flex-1">
      <!-- SideNavBar -->
      <aside class="hidden md:flex flex-col gap-2 p-4 w-64 bg-surface-container border-r border-outline-variant">
        <div class="mb-6 px-3">
          <h2 class="font-display-lg text-display-lg text-primary text-xl">Djtube Premium</h2>
          <p class="font-label-md text-label-md text-on-surface-variant">Creator Studio</p>
        </div>
        <nav class="space-y-1">
          <a
            v-for="item in navItems"
            :key="item.label"
            class="flex items-center gap-3 text-on-surface-variant hover:bg-surface-container-high rounded-lg px-3 py-2 transition-all active:scale-95"
            href="#"
          >
            <span class="material-symbols-outlined">{{ item.icon }}</span>
            <span class="font-label-md text-label-md">{{ item.label }}</span>
          </a>
        </nav>
        <div class="mt-auto p-4">
          <button
            class="w-full bg-primary-container text-on-primary-container font-bold py-3 rounded-xl flex items-center justify-center gap-2 hover:opacity-90 transition-opacity"
            @click="$emit('go-live')"
          >
            <span class="material-symbols-outlined">videocam</span>
            Go Live
          </button>
        </div>
      </aside>

      <!-- Main Content (Upload Page) -->
      <main class="flex-1 overflow-y-auto custom-scrollbar p-6 md:p-10 bg-surface">
        <div class="max-w-4xl mx-auto space-y-8">
          <!-- Header -->
          <div class="flex justify-between items-end border-b border-outline-variant pb-6">
            <div>
              <h2 class="font-headline-lg text-headline-lg text-on-surface">Upload video</h2>
              <p class="text-on-surface-variant font-body-sm mt-1">Post your video to your channel</p>
            </div>
            <div class="flex gap-4">
              <button
                class="px-6 py-2 rounded-full font-label-md text-label-md text-on-surface-variant hover:bg-surface-container-high transition-colors"
                @click="onCancel"
              >
                Cancel
              </button>
              <button
                class="px-8 py-2 rounded-full font-label-md text-label-md bg-inverse-primary text-white font-bold hover:opacity-90 transition-opacity disabled:opacity-40 disabled:cursor-not-allowed"
                :disabled="!canPublish"
                @click="onPublish"
              >
                Publish
              </button>
            </div>
          </div>

          <!-- Step 1: Upload Box -->
          <section class="glass-card rounded-2xl overflow-hidden">
            <div
              class="upload-area-gradient border-2 border-dashed rounded-xl flex flex-col items-center justify-center py-20 px-10 text-center transition-colors cursor-pointer m-4"
              :class="isDragging ? 'border-primary bg-primary/5' : 'border-outline-variant hover:border-primary'"
              @click="triggerFileSelect"
              @dragover.prevent="isDragging = true"
              @dragleave.prevent="isDragging = false"
              @drop.prevent="onDrop"
            >
              <template v-if="!selectedFile">
                <div class="w-20 h-20 bg-surface-container-highest rounded-full flex items-center justify-center mb-6">
                  <span class="material-symbols-outlined text-primary text-4xl" style="font-variation-settings: 'FILL' 1;">upload_file</span>
                </div>
                <h3 class="font-headline-md text-headline-md text-on-surface mb-2">Drag and drop video files to upload</h3>
                <p class="font-body-sm text-on-surface-variant mb-8 max-w-sm">Your videos will be private until you publish them. High resolution video supports up to 8K.</p>
                <button class="bg-inverse-primary text-white px-10 py-3 rounded-lg font-bold hover:scale-105 transition-transform active:scale-95" @click.stop="triggerFileSelect">
                  Select Files
                </button>
              </template>
              <template v-else>
                <div class="flex flex-col items-center">
                  <span class="material-symbols-outlined text-primary text-5xl mb-4 animate-bounce">upload</span>
                  <h3 class="font-headline-md text-headline-md text-on-surface">{{ selectedFile.name }}</h3>
                  <div class="w-64 h-2 bg-surface-container-high rounded-full mt-6 overflow-hidden">
                    <div class="h-full bg-primary transition-all duration-300" :style="{ width: uploadProgress + '%' }"></div>
                  </div>
                  <p class="text-on-surface-variant font-label-md mt-4">
                    {{ isUploading ? `Uploading... ${uploadProgress}%` : (uploadProgress >= 100 ? 'Processed' : 'Select a file to upload') }}
                  </p>
                </div>
              </template>
              <input ref="fileInput" class="hidden" type="file" accept="video/*" @change="onFileInputChange" @click.stop />
            </div>
          </section>

          <!-- Step 2: Form Details -->
          <section class="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <!-- Text Inputs -->
            <div class="lg:col-span-2 space-y-6">
              <div class="space-y-2">
                <label class="font-label-md text-label-md text-on-surface-variant block uppercase tracking-wider">Video Title (Required)</label>
                <div class="relative">
                  <input
                    v-model="title"
                    class="w-full bg-surface-container border border-outline-variant rounded-xl p-4 text-on-surface focus:border-primary transition-colors text-lg font-semibold"
                    maxlength="100"
                    placeholder="Add a title that describes your video"
                    type="text"
                  />
                  <span class="absolute right-4 bottom-4 text-label-sm text-on-surface-variant">{{ title.length }} / 100</span>
                </div>
              </div>

              <div class="space-y-2">
                <label class="font-label-md text-label-md text-on-surface-variant block uppercase tracking-wider">Description</label>
                <div class="bg-surface-container border border-outline-variant rounded-xl overflow-hidden focus-within:border-primary transition-colors">
                  <div class="flex items-center gap-4 px-4 py-2 border-b border-outline-variant bg-surface-container-high">
                    <button type="button" class="text-on-surface-variant hover:text-on-surface"><span class="material-symbols-outlined text-sm">format_bold</span></button>
                    <button type="button" class="text-on-surface-variant hover:text-on-surface"><span class="material-symbols-outlined text-sm">format_italic</span></button>
                    <button type="button" class="text-on-surface-variant hover:text-on-surface"><span class="material-symbols-outlined text-sm">link</span></button>
                    <div class="w-px h-4 bg-outline-variant mx-1"></div>
                    <button type="button" class="text-on-surface-variant hover:text-on-surface"><span class="material-symbols-outlined text-sm">format_list_bulleted</span></button>
                  </div>
                  <textarea
                    v-model="description"
                    class="w-full bg-transparent border-none p-4 text-on-surface focus:ring-0 resize-none font-body-sm"
                    placeholder="Tell viewers about your video"
                    rows="6"
                  ></textarea>
                </div>
              </div>

              <!-- Thumbnail Section -->
              <div class="space-y-4">
                <div>
                  <h4 class="font-label-md text-label-md text-on-surface-variant block uppercase tracking-wider mb-1">Thumbnail</h4>
                  <p class="font-body-sm text-on-surface-variant">Select or upload a picture that shows what's in your video. A good thumbnail stands out and draws viewers' attention.</p>
                </div>
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-4">
                  <div
                    class="aspect-video glass-card rounded-xl border-dashed border-2 flex flex-col items-center justify-center cursor-pointer hover:border-primary transition-colors group"
                    @click="triggerThumbnailUpload"
                  >
                    <span class="material-symbols-outlined text-on-surface-variant group-hover:text-primary mb-1">add_photo_alternate</span>
                    <span class="font-label-sm text-label-sm text-on-surface-variant">Upload Thumbnail</span>
                    <input ref="thumbnailInput" class="hidden" type="file" accept="image/*" @change="onThumbnailUpload" />
                  </div>
                  <div
                    v-for="(thumb, index) in autoThumbnails"
                    :key="thumb.id"
                    class="aspect-video glass-card rounded-xl overflow-hidden relative group cursor-pointer"
                    :class="selectedThumbnail === thumb.id ? 'opacity-100 ring-2 ring-primary' : 'opacity-50'"
                    @click="selectThumbnail(thumb.id)"
                  >
                    <img class="w-full h-full object-cover" :alt="thumb.alt" :src="thumb.src" />
                    <div class="absolute inset-0 bg-black/40 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity">
                      <span class="text-white text-[10px] font-bold">Auto-gen {{ index + 1 }}</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            <!-- Sidebar Preview -->
            <div class="space-y-6">
              <div class="glass-card rounded-2xl overflow-hidden p-4 sticky top-24">
                <div class="aspect-video bg-black rounded-xl mb-4 relative flex items-center justify-center overflow-hidden">
                  <div class="absolute inset-0 opacity-20">
                    <div class="w-full h-full bg-gradient-to-br from-primary to-transparent animate-pulse"></div>
                  </div>
                  <span class="material-symbols-outlined text-4xl text-on-surface-variant relative z-10">play_circle</span>
                </div>
                <div class="space-y-4">
                  <div class="space-y-1">
                    <p class="font-label-sm text-label-sm text-on-surface-variant uppercase">Video Link</p>
                    <div class="flex items-center justify-between bg-surface-container-low p-3 rounded-lg border border-outline-variant">
                      <span class="text-primary truncate mr-2 font-body-sm">{{ videoLink }}</span>
                      <span class="material-symbols-outlined text-on-surface-variant cursor-pointer hover:text-on-surface" @click="copyVideoLink">content_copy</span>
                    </div>
                  </div>
                  <div class="space-y-1">
                    <p class="font-label-sm text-label-sm text-on-surface-variant uppercase">File Name</p>
                    <p class="font-body-sm text-on-surface truncate">{{ selectedFile ? selectedFile.name : 'Waiting for file select...' }}</p>
                  </div>
                  <div class="pt-4 border-t border-outline-variant flex justify-between items-center">
                    <div class="flex items-center gap-2">
                      <span class="material-symbols-outlined text-on-surface-variant text-lg">hd</span>
                      <span class="material-symbols-outlined text-on-surface-variant text-lg">subtitles</span>
                    </div>
                    <div class="flex items-center gap-2 text-on-surface-variant">
                      <span class="material-symbols-outlined text-lg" :class="{ 'animate-spin': isUploading }">sync</span>
                      <span class="font-label-md text-label-md">{{ isUploading ? `${uploadProgress}% Uploading` : (uploadProgress >= 100 ? 'Ready' : '0%') }}</span>
                    </div>
                  </div>
                </div>
              </div>

              <div class="glass-card rounded-2xl p-6 space-y-4">
                <h4 class="font-label-md text-label-md text-on-surface font-bold uppercase tracking-wider">Visibility</h4>
                <div class="space-y-3">
                  <label
                    v-for="option in visibilityOptions"
                    :key="option.value"
                    class="flex items-center gap-3 p-3 rounded-xl border cursor-pointer transition-colors"
                    :class="visibility === option.value
                      ? 'border-primary bg-primary/5'
                      : 'border-outline-variant hover:bg-surface-container-high'"
                  >
                    <input
                      v-model="visibility"
                      class="text-primary focus:ring-primary bg-transparent border-outline-variant"
                      :value="option.value"
                      name="visibility"
                      type="radio"
                    />
                    <div>
                      <p class="font-label-md text-label-md text-on-surface">{{ option.label }}</p>
                      <p class="text-[10px] text-on-surface-variant">{{ option.description }}</p>
                    </div>
                  </label>
                </div>
              </div>
            </div>
          </section>
        </div>
      </main>
    </div>

    <!-- BottomNavBar -->
    <nav class="fixed bottom-0 left-0 w-full z-50 flex justify-around items-center py-2 md:hidden bg-surface-container-lowest shadow-lg">
      <div
        v-for="item in bottomNavItems"
        :key="item.label"
        class="flex flex-col items-center justify-center active:scale-90 transition-transform"
        :class="item.active ? 'text-primary font-bold' : 'text-on-surface-variant hover:text-on-surface'"
      >
        <span class="material-symbols-outlined" :style="item.active ? { fontVariationSettings: `'FILL' 1` } : {}">{{ item.icon }}</span>
        <span class="font-label-sm text-label-sm">{{ item.label }}</span>
      </div>
    </nav>
  </div>
</template>

<script>
import { initiateVideoUpload, uploadVideoToMinIO, completeVideoUpload } from '../service/api.js'

export default {
  name: 'DjtubeUploadVideo',
  emits: ['go-live', 'cancel', 'publish', 'file-selected'],
  props: {
    avatarSrc: {
      type: String,
      default:
        'https://lh3.googleusercontent.com/aida-public/AB6AXuBN7HZ2U-E7tQVbQ8OHXnyXsgF6W0WOMW7T1OHv4Dh8JyJsMKpMNbACysFWD-XRKDuYjz1sfTfF1bcL0YICNAHpMGIhAdRB05-8380DR07khIgtX20dKvFkMXKg3wiqrS6xEHU1cMtj-9LHKWaEGYcFGOtvJEI87GYPZuntd71i34o-_HKmUmds5GpB76A_-0_1dhrWNTINGSrvBaeSt76DNKIAX3yOwYGM3bfgpL8s8T1bJVpS-2o',
    },
    avatarAlt: {
      type: String,
      default: 'Creator profile avatar',
    },
    autoThumbnails: {
      type: Array,
      default: () => ([
        {
          id: 'auto-1',
          alt: 'Tech review video frame thumbnail',
          src:
            'https://lh3.googleusercontent.com/aida-public/AB6AXuCW56-cKM-aFn5rdp2F0K-aC4MGgBSdLebIlPI9rPvFkleZjE5JI8BSBrs3ysYUWNSIqXQ3F1noknRJQDFWGEJ_gLv7ZA0XO93D2js8ZERnKtdnfLctE1bxAyKbgrbRFRVS5V6X4G-sFHLc_j01JFnFY0m18RckYY5l9Ec8LbX1Pyu-jStijsJpwVMYkEVAjGPx_HGTLjyXyhnxxvuhs_Cvm0Y7qIMth1Vyd99Dcs5cieg9jxfB1tU',
        },
        {
          id: 'auto-2',
          alt: 'Gaming setup thumbnail',
          src:
            'https://lh3.googleusercontent.com/aida-public/AB6AXuDcYFVk2KnqfMDPGQphhZzuLvl2cEJvt_wKReFb4s1RKpN5oYAuM72EM5DIkiZNjewYJ8N9mGJ2dKXOsobMKWlf8kxImW4LmbT4PjZKtfRT3bdX8NNh0Rw2jEjiVqrWFCywEq1Nr4od3qllygEAvg-vKkaK4i5giUzJBO0zcOZLnd6J5OaMtHSYm0Y2maXKahpFXUeahH-WQFG2hwfqo_e7s3nOroAlJezHGae2umsKfLTlbt_ZoG4',
        },
        {
          id: 'auto-3',
          alt: 'Abstract red waves thumbnail',
          src:
            'https://lh3.googleusercontent.com/aida-public/AB6AXuDiqT9RoTwhxlkSoumWBLowMZbQ9QW-RAJ0RiTQSSj7t-765v5MYuY8ybwNbA2tE5fzH9yqPXL_DJjBN0AfDScAABIQD6s9dpVSuE2DsBIX0xDX03DF4A5zthsXL_QF3TIkqm7F7KKducq5X3Y6rmvE--sDMI6BsQe1GD5AY41qWZUdcvlMCysDeBgClStqgI9ImFiMPes8hxnjiVlzTSO-3fzx3vPEaAL4UbnHAx6c-TL3A-JjlPU',
        },
      ]),
    },
  },
  data() {
    return {
      searchQuery: '',
      navItems: [
        { label: 'Home', icon: 'home' },
        { label: 'Trending', icon: 'trending_up' },
        { label: 'Subscriptions', icon: 'subscriptions' },
        { label: 'Library', icon: 'video_library' },
      ],
      bottomNavItems: [
        { label: 'Home', icon: 'home', active: false },
        { label: 'Create', icon: 'add_circle', active: true },
        { label: 'Subs', icon: 'subscriptions', active: false },
        { label: 'Library', icon: 'video_library', active: false },
      ],
      visibilityOptions: [
        { value: 'public', label: 'Public', description: 'Everyone can see your video' },
        { value: 'private', label: 'Private', description: 'Only you and people you choose' },
      ],
      isDragging: false,
      selectedFile: null,
      uploadProgress: 0,
      title: '',
      description: '',
      selectedThumbnail: null,
      videoLink: 'djtube.com/watch?v=pending...',
      visibility: 'public',
      videoId: null,
      channelId: null,
      isUploading: false,
    }
  },
  computed: {
    canPublish() {
      return !!this.selectedFile && this.title.trim().length > 0 && this.uploadProgress >= 100 && !this.isUploading
    },
  },
  beforeUnmount() {
    // Cleanup if needed
  },
  async mounted() {
    // Get user's channel ID
    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'}/channel/my-channel`, {
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
      })
      if (response.ok) {
        const channel = await response.json()
        this.channelId = channel.channel_id
      }
    } catch (error) {
      console.error('Failed to get channel:', error)
    }
  },
  methods: {
    triggerFileSelect() {
      this.$refs.fileInput.click()
    },
    triggerThumbnailUpload() {
      this.$refs.thumbnailInput.click()
    },
    async onFileInputChange(e) {
      const file = e.target.files && e.target.files[0]
      if (file) await this.handleFileUpload(file)
    },
    async onDrop(e) {
      this.isDragging = false
      const file = e.dataTransfer.files && e.dataTransfer.files[0]
      if (file) await this.handleFileUpload(file)
    },
    onThumbnailUpload(e) {
      const file = e.target.files && e.target.files[0]
      if (file) {
        this.selectedThumbnail = 'custom'
        this.$emit('file-selected', { type: 'thumbnail', file })
      }
    },
    selectThumbnail(id) {
      this.selectedThumbnail = id
    },
    async handleFileUpload(file) {
      if (!this.channelId) {
        alert('Please create a channel first')
        return
      }

      this.selectedFile = file
      this.uploadProgress = 0
      this.isUploading = true
      this.$emit('file-selected', { type: 'video', file })

      try {
        // Get file extension
        const fileExtension = file.name.split('.').pop()

        // Step 1: Initiate upload and get presigned URL
        const initiateResponse = await initiateVideoUpload(
          this.title || 'Untitled Video',
          this.description,
          this.channelId,
          fileExtension
        )

        this.videoId = initiateResponse.video_id
        const presignedUrl = initiateResponse.upload_url

        // Step 2: Upload directly to MinIO with progress tracking
        await uploadVideoToMinIO(presignedUrl, file, (progress) => {
          this.uploadProgress = progress
        })

        // Step 3: Complete the upload
        await completeVideoUpload(this.videoId)

        this.uploadProgress = 100
        this.videoLink = `djtube.com/watch?v=${this.videoId}`
        this.isUploading = false

      } catch (error) {
        console.error('Upload failed:', error)
        alert('Upload failed. Please try again.')
        this.uploadProgress = 0
        this.isUploading = false
        this.selectedFile = null
      }
    },
    copyVideoLink() {
      if (navigator.clipboard) {
        navigator.clipboard.writeText(this.videoLink).catch(() => {})
      }
    },
    onCancel() {
      this.$emit('cancel')
    },
    onPublish() {
      if (!this.canPublish) return
      this.$emit('publish', {
        file: this.selectedFile,
        title: this.title,
        description: this.description,
        thumbnail: this.selectedThumbnail,
        visibility: this.visibility,
        videoId: this.videoId,
      })
    },
  },
}
</script>

<style scoped>
.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}

.upload-area-gradient {
  background: linear-gradient(135deg, rgba(255, 180, 168, 0.05) 0%, rgba(15, 15, 15, 0) 100%);
}

.glass-card {
  background: #1E1E1E;
  border: 1px solid #3F3F3F;
}

input:focus,
textarea:focus {
  outline: none;
  border-color: #ffb4a8 !important;
}

.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: #0F0F0F;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #3F3F3F;
  border-radius: 10px;
}
</style>