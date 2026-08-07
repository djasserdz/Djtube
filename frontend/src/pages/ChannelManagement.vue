<template>
  <div class="max-w-[1200px] mx-auto w-full pb-32">
    <!-- Loading State -->
    <div v-if="loading" class="flex items-center justify-center min-h-[50vh]">
      <div class="text-center">
        <span class="material-symbols-outlined animate-spin text-4xl text-primary">progress_activity</span>
        <p class="mt-4 text-on-surface-variant">Loading channel...</p>
      </div>
    </div>

    <!-- No Channel State -->
    <div v-else-if="!loading && !channel" class="flex items-center justify-center min-h-[50vh]">
      <div class="text-center">
        <span class="material-symbols-outlined text-6xl text-on-surface-variant">add_business</span>
        <h2 class="font-headline-lg text-headline-lg text-on-surface mt-4">You don't have a channel yet</h2>
        <p class="font-body-lg text-body-lg text-on-surface-variant mt-2">Create your channel to start sharing your content.</p>
        <router-link to="/create-channel" class="inline-block mt-6 px-6 py-3 bg-primary text-on-primary rounded-lg font-bold hover:opacity-90 transition-colors">
          Create Channel
        </router-link>
      </div>
    </div>

    <!-- Channel Management Content -->
    <div v-else class="space-y-12">
      <header class="mb-10">
        <div class="flex justify-between items-center">
          <div>
            <h2 class="font-headline-lg text-headline-lg text-on-surface mb-2">Channel Management</h2>
            <p class="text-on-surface-variant font-body-lg">Customize your channel's public identity and branding assets.</p>
          </div>
          <div class="flex gap-3">
            <router-link 
              to="/channel-stats" 
              class="px-6 py-2 bg-secondary-container text-on-secondary-container font-bold rounded-lg hover:opacity-90 transition-all flex items-center gap-2"
            >
              <span class="material-symbols-outlined">bar_chart</span>
              View Stats
            </router-link>
            <router-link 
              to="/upload-video" 
              class="px-6 py-2 bg-primary text-on-primary font-bold rounded-lg hover:opacity-90 transition-all flex items-center gap-2"
            >
              <span class="material-symbols-outlined">upload</span>
              Upload Video
            </router-link>
          </div>
        </div>
      </header>

      <div class="space-y-12">
        <!-- Section 1: Channel Branding -->
        <section id="branding" class="space-y-6">
          <div class="flex items-center gap-2 border-b border-outline-variant pb-4">
            <span class="material-symbols-outlined text-primary">brush</span>
            <h3 class="font-headline-md text-headline-md text-on-surface">Channel Branding</h3>
          </div>
          <div class="grid grid-cols-1 lg:grid-cols-3 gap-gutter-desktop">
            <!-- Banner Upload -->
            <div class="lg:col-span-2 group">
              <label class="block font-label-md text-label-md text-on-surface-variant mb-3">Channel Banner</label>
              <div
                class="relative w-full aspect-[21/9] rounded-xl overflow-hidden bg-surface-container-high border-2 border-dashed border-outline-variant hover:border-primary transition-colors cursor-pointer"
                @click="triggerBannerUpload"
              >
                <div
                  v-if="bannerUrl"
                  class="absolute inset-0 bg-cover bg-center"
                  :style="{ backgroundImage: `url('${bannerUrl}')` }"
                ></div>
                <div class="absolute inset-0 flex flex-col items-center justify-center" :class="bannerUrl ? 'bg-black/40 opacity-0 group-hover:opacity-100 transition-opacity' : 'bg-surface-container-highest'">
                  <span class="material-symbols-outlined text-4xl mb-2" :class="bannerUrl ? 'text-white' : 'text-on-surface-variant'">cloud_upload</span>
                  <span class="font-bold" :class="bannerUrl ? 'text-white' : 'text-on-surface'">{{ bannerUrl ? 'Change Banner Image' : 'Upload Banner Image' }}</span>
                  <span class="text-sm mt-1" :class="bannerUrl ? 'text-white/60' : 'text-on-surface-variant'">2048 x 1152 recommended</span>
                </div>
                <input
                  ref="bannerInput"
                  type="file"
                  accept="image/*"
                  class="hidden"
                  @change="onBannerChange"
                />
              </div>
            </div>

            <!-- Avatar Upload -->
            <div class="flex flex-col items-center justify-center p-6 bg-surface-container-low rounded-xl border border-outline-variant">
              <label class="block font-label-md text-label-md text-on-surface-variant mb-4 self-start">Profile Picture</label>
              <div class="relative group cursor-pointer" @click="triggerAvatarUpload">
                <div class="w-40 h-40 rounded-full overflow-hidden border-4 border-primary/20 group-hover:border-primary transition-all bg-surface-container-highest flex items-center justify-center">
                  <img v-if="avatarUrl" class="w-full h-full object-cover" :alt="avatarAlt" :src="avatarUrl" />
                  <span v-else class="material-symbols-outlined text-6xl text-on-surface-variant">add_a_photo</span>
                </div>
                <div v-if="avatarUrl" class="absolute inset-0 rounded-full bg-black/60 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity">
                  <span class="material-symbols-outlined text-white">photo_camera</span>
                </div>
                <input
                  ref="avatarInput"
                  type="file"
                  accept="image/*"
                  class="hidden"
                  @change="onAvatarChange"
                />
              </div>
              <button
                class="mt-6 px-6 py-2 rounded-full border border-outline text-on-surface font-label-md hover:bg-surface-container-high transition-colors"
                @click="triggerAvatarUpload"
              >
                {{ avatarUrl ? 'Change Avatar' : 'Upload Avatar' }}
              </button>
            </div>
          </div>
        </section>

        <!-- Section 2: Channel Info Form -->
        <section id="info" class="space-y-6">
          <div class="flex items-center gap-2 border-b border-outline-variant pb-4">
            <span class="material-symbols-outlined text-primary">description</span>
            <h3 class="font-headline-md text-headline-md text-on-surface">Channel Details</h3>
          </div>
          <div class="max-w-3xl space-y-6">
            <div class="space-y-2">
              <label class="block font-label-md text-label-md text-on-surface-variant" for="display-name">Display Name</label>
              <input
                id="display-name"
                v-model="form.displayName"
                class="w-full bg-surface-container-low border border-outline-variant rounded-lg px-4 py-3 text-on-surface focus:ring-1 focus:ring-primary focus:border-primary transition-all outline-none"
                type="text"
                placeholder="Enter your channel name"
              />
              <p class="text-xs text-on-tertiary-container">Choose a name that represents your channel.</p>
            </div>

            <div class="space-y-2">
              <label class="block font-label-md text-label-md text-on-surface-variant" for="handle">Handle</label>
              <div class="flex items-center">
                <span class="bg-surface-container-high border border-r-0 border-outline-variant rounded-l-lg px-4 py-3 text-on-surface-variant">@</span>
                <input
                  id="handle"
                  v-model="form.handle"
                  class="flex-1 bg-surface-container-low border border-outline-variant rounded-r-lg px-4 py-3 text-on-surface focus:ring-1 focus:ring-primary focus:border-primary transition-all outline-none"
                  type="text"
                  placeholder="your-channel-handle"
                />
              </div>
              <p class="text-xs text-on-tertiary-container">Choose a unique handle for your channel URL (e.g., djtube.com/@yourhandle).</p>
            </div>

            <div class="space-y-2">
              <label class="block font-label-md text-label-md text-on-surface-variant" for="description">Description</label>
              <textarea
                id="description"
                v-model="form.description"
                class="w-full bg-surface-container-low border border-outline-variant rounded-lg px-4 py-3 text-on-surface focus:ring-1 focus:ring-primary focus:border-primary transition-all outline-none resize-none"
                rows="5"
                placeholder="Tell viewers about your channel..."
                :maxlength="descriptionMax"
              ></textarea>
              <div class="text-right text-xs text-on-tertiary-container">{{ form.description.length }} / {{ descriptionMax }} characters</div>
            </div>

            <div class="flex justify-end pt-4">
              <button
                class="bg-primary text-on-primary font-bold px-8 py-3 rounded-full hover:opacity-90 active:scale-95 transition-all shadow-lg shadow-primary/10 disabled:opacity-50 disabled:cursor-not-allowed"
                @click="saveChanges"
                :disabled="isSubmitting"
              >
                {{ isSubmitting ? 'Saving...' : 'Save Changes' }}
              </button>
            </div>
          </div>
        </section>

        <!-- Section 3: Danger Zone -->
        <section id="danger-zone" class="mt-20 pt-12 border-t border-outline-variant">
          <div class="bg-error-container/10 border border-error-container/30 rounded-2xl p-8">
            <div class="flex items-start gap-4">
              <div class="p-3 bg-error-container rounded-xl">
                <span class="material-symbols-outlined text-on-error-container">warning</span>
              </div>
              <div class="flex-1">
                <h3 class="font-headline-md text-headline-md text-error mb-2">Danger Zone</h3>
                <p class="text-on-surface-variant font-body-sm mb-6 max-w-2xl">
                  Deleting your channel is permanent. This will erase all videos, comments, and community posts. This action cannot be undone. Please be absolutely certain before proceeding.
                </p>
                <button
                  class="group flex items-center gap-2 border-2 border-error text-error font-bold px-6 py-3 rounded-xl hover:bg-error hover:text-on-error transition-all active:scale-95"
                  @click="confirmDelete"
                >
                  <span class="material-symbols-outlined group-hover:fill-[1]">delete_forever</span>
                  Delete Channel
                </button>
              </div>
            </div>
          </div>
        </section>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useChannelStore } from '../stores/ChannelStore'

const router = useRouter()
const channelStore = useChannelStore()

const descriptionMax = 1000

const loading = ref(true)
const isSubmitting = ref(false)

const avatarUrl = ref('')
const avatarAlt = 'Channel profile picture'
const avatarFile = ref(null)

const bannerUrl = ref('')
const bannerFile = ref(null)

const form = reactive({
  displayName: '',
  handle: '',
  description: '',
})

const bannerInput = ref(null)
const avatarInput = ref(null)
const channel = ref(null)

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

async function fetchChannel() {
  loading.value = true
  try {
    channel.value = await channelStore.get_my_channel()
    
    // Populate form with existing data
    form.displayName = channel.value.display_name
    form.handle = channel.value.handle
    form.description = channel.value.description || ''
    
    // Set image URLs
    avatarUrl.value = channel.value.avatar_url ? getMinioUrl(channel.value.avatar_url) : ''
    bannerUrl.value = channel.value.banner_url ? getMinioUrl(channel.value.banner_url) : ''
  } catch (error) {
    console.error('Error fetching channel:', error)
    // User doesn't have a channel - this is expected
    channel.value = null
  } finally {
    loading.value = false
  }
}

function triggerBannerUpload() {
  bannerInput.value?.click()
}

function triggerAvatarUpload() {
  avatarInput.value?.click()
}

function onBannerChange(event) {
  const file = event.target.files?.[0]
  if (file) {
    bannerFile.value = file
    bannerUrl.value = URL.createObjectURL(file)
  }
}

function onAvatarChange(event) {
  const file = event.target.files?.[0]
  if (file) {
    avatarFile.value = file
    avatarUrl.value = URL.createObjectURL(file)
  }
}

async function saveChanges() {
  if (isSubmitting.value) return

  isSubmitting.value = true

  try {
    const formData = new FormData()
    formData.append('display_name', form.displayName)
    formData.append('handle', form.handle)
    formData.append('description', form.description || '')

    if (avatarFile.value) {
      formData.append('avatar', avatarFile.value)
    }

    if (bannerFile.value) {
      formData.append('banner', bannerFile.value)
    }

    const response = await channelStore.update_channel(channel.value.channel_id, formData)
    console.log('Channel updated successfully:', response)

    // Reset file states
    avatarFile.value = null
    bannerFile.value = null

    // Refresh channel data
    await fetchChannel()
  } catch (error) {
    console.error('Error updating channel:', error)
    alert('Failed to update channel. Please try again.')
  } finally {
    isSubmitting.value = false
  }
}

async function confirmDelete() {
  if (window.confirm('Are you sure you want to permanently delete your channel? This action is irreversible.')) {
    try {
      await channelStore.delete_channel(channel.value.channel_id)
      alert('Channel deleted successfully.')
      router.push('/home')
    } catch (error) {
      console.error('Error deleting channel:', error)
      alert('Failed to delete channel. Please try again.')
    }
  }
}

onMounted(() => {
  fetchChannel()
})
</script>

<style>
.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}
</style>