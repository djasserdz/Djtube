<template>
  <div class="flex flex-col min-h-screen">
    <!-- Main Content Canvas -->
    <main class="flex-1 custom-scrollbar overflow-y-auto px-4 md:px-10 py-10 bg-background">
        <div v-if="user" class="max-w-4xl mx-auto space-y-10">
          
          <!-- Header Section -->
          <section class="relative rounded-xl overflow-hidden glass-panel p-8 flex flex-col md:flex-row items-center md:items-end gap-8">
            <div class="relative group">
              <div class="w-32 h-32 md:w-40 md:h-40 rounded-full border-4 border-primary bg-primary text-on-primary font-headline-lg text-4xl flex items-center justify-center overflow-hidden shadow-2xl select-none">
                {{ userInitial }}
              </div>
              <button class="absolute bottom-2 right-2 bg-primary text-on-primary p-2 rounded-full shadow-lg opacity-0 group-hover:opacity-100 transition-opacity">
                <span class="material-symbols-outlined text-sm">edit</span>
              </button>
            </div>
            <div class="flex-1 text-center md:text-left">
              <h2 class="font-headline-lg text-headline-lg text-on-surface mb-1">{{ user.username || 'User' }}</h2>
              <p class="font-body-lg text-body-lg text-on-surface-variant mb-4">{{ user.email }}</p>
              <div class="flex items-center justify-center md:justify-start gap-2 text-on-tertiary-fixed-variant">
                <span class="material-symbols-outlined text-sm">calendar_today</span>
                <span class="font-label-sm text-label-sm uppercase">Member Since {{ memberSince }}</span>
              </div>
            </div>
            <div class="flex gap-3">
              <button class="bg-surface-container-highest px-6 py-2.5 rounded-lg font-label-md text-label-md hover:bg-on-surface-variant hover:text-surface transition-colors">View Channel</button>
            </div>
          </section>

          <!-- Information Grid -->
          <div class="grid grid-cols-1 md:grid-cols-12 gap-8">
            <!-- Account Information -->
            <section class="md:col-span-5 space-y-6">
              <div class="glass-panel rounded-xl p-6 h-full">
                <h3 class="font-headline-md text-headline-md text-primary mb-6">Account Information</h3>
                <div class="space-y-6">
                  <div class="flex flex-col gap-1">
                    <span class="font-label-sm text-label-sm text-on-tertiary-fixed-variant uppercase">Email Address</span>
                    <span class="font-body-lg text-body-lg text-on-surface">{{ user.email }}</span>
                  </div>
                  <div class="flex flex-col gap-1">
                    <span class="font-label-sm text-label-sm text-on-tertiary-fixed-variant uppercase">Username</span>
                    <span class="font-body-lg text-body-lg text-on-surface">{{ user.username || 'Not set' }}</span>
                  </div>
                  <div class="flex flex-col gap-1">
                    <span class="font-label-sm text-label-sm text-on-tertiary-fixed-variant uppercase">Account Status</span>
                    <div class="flex items-center gap-2 mt-1">
                      <span class="w-2 h-2 rounded-full bg-emerald-500"></span>
                      <span class="font-body-sm text-body-sm text-on-surface">Verified Partner</span>
                    </div>
                  </div>
                </div>
              </div>
            </section>

            <!-- Update Account Form -->
            <section class="md:col-span-7">
              <div class="glass-panel rounded-xl p-6">
                <h3 class="font-headline-md text-headline-md text-primary mb-6">Update Account</h3>
                <form @submit.prevent="handleSubmit" class="space-y-6">
                  <div class="grid grid-cols-1 gap-4">
                    <div class="space-y-2">
                      <label class="font-label-md text-label-md text-on-surface-variant">Full Name / Username</label>
                      <input 
                        v-model="form.username" 
                        class="w-full bg-surface-container-low border border-outline-variant rounded-lg p-3 text-on-surface focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-all" 
                        type="text" 
                      />
                    </div>
                    <div class="space-y-2">
                      <label class="font-label-md text-label-md text-on-surface-variant">Email</label>
                      <input 
                        v-model="form.email" 
                        class="w-full bg-surface-container-low border border-outline-variant rounded-lg p-3 text-on-surface focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-all" 
                        type="email" 
                      />
                    </div>
                  </div>
                  <div class="pt-4 border-t border-outline-variant">
                    <h4 class="font-label-md text-label-md text-primary uppercase mb-4">Security</h4>
                    <button class="flex items-center gap-3 text-on-surface-variant hover:text-primary transition-colors mb-4 group" type="button">
                      <span class="material-symbols-outlined group-hover:scale-110 transition-transform">lock_reset</span>
                      <span class="font-body-sm text-body-sm">Change account password</span>
                    </button>
                  </div>
                  <div class="flex justify-end pt-4">
                    <button 
                      :class="[buttonClass, 'text-on-primary px-8 py-3 rounded-lg font-headline-md text-headline-md transition-all']" 
                      type="submit"
                      :disabled="isSubmitting"
                    >
                      {{ buttonText }}
                    </button>
                  </div>
                </form>
              </div>
            </section>
          </div>

          <!-- Danger Zone -->
          <section class="border border-error-container rounded-xl overflow-hidden">
            <div class="bg-error-container/10 p-6 flex flex-col md:flex-row justify-between items-center gap-6">
              <div class="text-center md:text-left">
                <h3 class="font-headline-md text-headline-md text-error mb-1">Danger Zone</h3>
                <p class="font-body-sm text-body-sm text-on-surface-variant">Permanently delete your account and all associated data. This action is irreversible.</p>
              </div>
              <button @click="deleteAccount" class="bg-error text-on-error px-6 py-3 rounded-lg font-label-md text-label-md hover:bg-on-error-container hover:text-white transition-colors uppercase tracking-widest font-bold">
                Delete Account
              </button>
            </div>
          </section>

        </div>

        <div v-else class="flex items-center justify-center min-h-[50vh]">
          <p class="font-body-md text-body-md text-on-surface-variant">Loading profile...</p>
        </div>
      </main>
  </div>
</template>

<script setup>
import { computed, onMounted, reactive, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/AuthStore'
import { useUserAuth } from '../stores/userStore'

const router = useRouter()
const authstore = useAuthStore()
const userauth = useUserAuth()

const isSubmitting = ref(false)
const buttonText = ref('Save Changes')
const buttonClass = ref('bg-primary hover:opacity-90 active:scale-[0.98]')

const user = computed(() => authstore.user)

const userInitial = computed(() => {
  const name = user.value?.username || user.value?.email || ''
  return name.trim().charAt(0).toUpperCase() || '?'
})

const memberSince = computed(() => {
  return user.value?.createdAt ? new Date(user.value.createdAt).toLocaleDateString() : new Date().toLocaleDateString()
})

const form = reactive({
  username: '',
  email: ''
})

watch(user, (newUser) => {
  if (newUser) {
    form.username = newUser.username || ''
    form.email = newUser.email || ''
  }
}, { immediate: true })

onMounted(async () => {
  console.log('Profile mounted, user:', user.value)
  if (!user.value) {
    try {
      console.log('Fetching user data...')
      await authstore.fetchUser()
      console.log('User fetched:', user.value)
    } catch (e) {
      console.error("Failed to fetch user:", e)
      // Only redirect if we're definitely not authenticated
      if (!authstore.token) {
        router.push('/login')
      }
    }
  }
})

async function handleSubmit() {
  if (isSubmitting.value) return

  isSubmitting.value = true
  buttonText.value = 'Updating...'

  try {
    const response = await userauth.updateUser(user.value.user_id, {
      username: form.username,
      email: form.email
    })

    buttonText.value = 'Profile Updated!'
    buttonClass.value = 'bg-emerald-600'

    console.log(response)
  } catch (error) {
    console.error(error)

    buttonText.value = 'Update Failed'
    buttonClass.value = 'bg-red-600'
  } finally {
    setTimeout(() => {
      buttonText.value = 'Save Changes'
      buttonClass.value = 'bg-primary hover:opacity-90 active:scale-[0.98]'
      isSubmitting.value = false
    }, 2000)
  }
}


async function deleteAccount(){
   try{
    const response = await userauth.deleteUser(user.value.user_id)
    router.push('/login')
   }catch(e){
    console.log(e)
   }
}
</script>

<style scoped>
.custom-scrollbar::-webkit-scrollbar {
  width: 8px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: #131313;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #353534;
  border-radius: 4px;
}
.glass-panel {
  background: rgba(30, 30, 30, 0.6);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(63, 63, 63, 0.3);
}
.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}
</style>