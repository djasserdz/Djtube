
<script setup>
import { computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/AuthStore'

const router = useRouter()
const authstore = useAuthStore()

const user = computed(() => authstore.user)

const userInitial = computed(() => {
  const name = user.value?.username || user.value?.email || ''
  return name.trim().charAt(0).toUpperCase() || '?'
})

onMounted(async () => {
  if (!user.value) {
    try {
      await authstore.fetchUser()
    } catch (e) {
      console.error("Failed to fetch user:", e)
      router.push('/login')
    }
  }
})
</script>

<template>
  <div class="min-h-screen bg-surface pt-20 px-margin-mobile md:px-margin-desktop">
    <div v-if="user" class="max-w-4xl mx-auto">
      <div class="glass-card rounded-xl p-8 md:p-12 mb-8">
        <div class="flex flex-col md:flex-row items-center gap-8">
          <div class="w-24 h-24 rounded-full bg-primary text-on-primary font-headline-lg text-headline-lg flex items-center justify-center select-none">
            {{ userInitial }}
          </div>
          <div class="flex-1 text-center md:text-left">
            <h1 class="font-headline-lg text-headline-lg font-extrabold text-primary mb-2">
              {{ user.username || 'User' }}
            </h1>
            <p class="font-body-md text-body-md text-on-surface-variant">
              {{ user.email }}
            </p>
          </div>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="glass-card rounded-xl p-6">
          <h2 class="font-headline-md text-headline-md font-bold text-primary mb-4">Account Information</h2>
          <div class="space-y-4">
            <div>
              <p class="font-label-sm text-label-sm text-on-surface-variant mb-1">Username</p>
              <p class="font-body-md text-body-md text-on-surface">{{ user.username || 'Not set' }}</p>
            </div>
            <div>
              <p class="font-label-sm text-label-sm text-on-surface-variant mb-1">Email</p>
              <p class="font-body-md text-body-md text-on-surface">{{ user.email }}</p>
            </div>
          </div>
        </div>

        <div class="glass-card rounded-xl p-6">
          <h2 class="font-headline-md text-headline-md font-bold text-primary mb-4">Account Status</h2>
          <div class="space-y-4">
            <div>
              <p class="font-label-sm text-label-sm text-on-surface-variant mb-1">Status</p>
              <p class="font-body-md text-body-md text-on-surface">Active</p>
            </div>
            <div>
              <p class="font-label-sm text-label-sm text-on-surface-variant mb-1">Member Since</p>
              <p class="font-body-md text-body-md text-on-surface">{{ new Date().toLocaleDateString() }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div v-else class="flex items-center justify-center min-h-[50vh]">
      <p class="font-body-md text-body-md text-on-surface-variant">Loading profile...</p>
    </div>
  </div>
</template>