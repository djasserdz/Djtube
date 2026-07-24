<template>
  <div class="max-w-[1200px] mx-auto w-full pb-32">
    <header class="mb-10">
      <h2 class="font-headline-lg text-headline-lg text-on-surface mb-2">Create Your Channel</h2>
      <p class="text-on-surface-variant font-body-lg">Set up your channel's public identity and branding assets to get started.</p>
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
              {{ isSubmitting ? 'Creating...' : 'Create Channel' }}
            </button>
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useChannelStore } from '../stores/ChannelStore'

const router = useRouter()
const channelStore = useChannelStore()

const descriptionMax = 1000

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
const isSubmitting = ref(false)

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

    const response = await channelStore.create_channel(formData)
    console.log('Channel created successfully:', response)
    router.push('/home')
  } catch (error) {
    console.error('Error creating channel:', error)
    alert('Failed to create channel. Please try again.')
  } finally {
    isSubmitting.value = false
  }
}
</script>

<style>
.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}
::-webkit-scrollbar {
  width: 6px;
}
::-webkit-scrollbar-track {
  background: #0f0f0f;
}
::-webkit-scrollbar-thumb {
  background: #3f3f3f;
  border-radius: 10px;
}
::-webkit-scrollbar-thumb:hover {
  background: #ffb4a8;
}
.glass-panel {
  background: rgba(32, 31, 31, 0.7);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(235, 187, 180, 0.1);
}
</style>