<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../../stores/AuthStore';

defineEmits(['toggle-menu'])

const router = useRouter()
const AuthStore = useAuthStore()

const isMenuOpen = ref(false)
const accountMenuRef = ref(null)

const userInitial = computed(() => {
  const name = AuthStore.user?.username || AuthStore.user?.email || ''
  return name.trim().charAt(0).toUpperCase() || null
})

const isAuthenticated = computed(() => !!AuthStore.token && !!AuthStore.user)

function toggleAccountMenu() {
  isMenuOpen.value = !isMenuOpen.value
}

function closeAccountMenu() {
  isMenuOpen.value = false
}

function handleClickOutside(event) {
  if (accountMenuRef.value && !accountMenuRef.value.contains(event.target)) {
    closeAccountMenu()
  }
}

async function handleLogout() {
  closeAccountMenu()
  try {
    await AuthStore.logout()
  } catch (e) {
    console.error("Logout failed:", e.response?.data || e.message)
  } finally {
    router.push("/login")
  }
}

// Watch for token changes to fetch user data
watch(() => AuthStore.token, (newToken) => {
  if (newToken && !AuthStore.user) {
    AuthStore.fetchUser().catch(e => {
      console.error("Failed to fetch user:", e.response?.data || e.message)
    })
  }
})

onMounted(() => {
  document.addEventListener('click', handleClickOutside)

  // Only fetch user if we have a token but no user data in store
  const token = localStorage.getItem('token')
  if (token && !AuthStore.user) {
    AuthStore.fetchUser().catch(e => {
      console.error("Failed to fetch user:", e.response?.data || e.message)
    })
  }
})

onBeforeUnmount(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>

<template>
  <header
    class="fixed top-0 w-full z-50 flex justify-between items-center px-margin-mobile md:px-margin-desktop h-16 bg-surface"
  >
    <div class="flex items-center gap-4">
      <button
        class="md:hidden text-on-surface p-2 cursor-pointer active:opacity-80"
        aria-label="Toggle menu"
        @click="$emit('toggle-menu')"
      >
        <span class="material-symbols-outlined">menu</span>
      </button>
      <span class="font-headline-lg-mobile text-headline-lg-mobile font-extrabold text-primary">Djtube</span>
    </div>

    <div class="hidden md:flex flex-1 max-w-2xl mx-12">
      <div class="relative w-full group">
        <input
          type="text"
          placeholder="Search"
          class="w-full bg-surface-container-low border border-outline-variant rounded-full py-2 px-12 focus:outline-none focus:border-primary transition-all text-on-surface"
        />
        <span class="material-symbols-outlined absolute left-4 top-1/2 -translate-y-1/2 text-on-surface-variant"
          >search</span
        >
      </div>
    </div>

    <div class="flex items-center gap-2 md:gap-4">
      <!-- Authenticated User Interface -->
      <template v-if="isAuthenticated">
        <button
          class="p-2 cursor-pointer active:opacity-80 hover:bg-surface-container-high transition-colors rounded-full"
          aria-label="Go live"
        >
          <span class="material-symbols-outlined text-primary">video_call</span>
        </button>
        <button
          class="p-2 cursor-pointer active:opacity-80 hover:bg-surface-container-high transition-colors rounded-full relative"
          aria-label="Notifications"
        >
          <span class="material-symbols-outlined text-primary">notifications</span>
          <span class="absolute top-2 right-2 w-2 h-2 bg-primary-container rounded-full"></span>
        </button>

        <div class="relative" ref="accountMenuRef">
          <button
            class="cursor-pointer active:opacity-80 transition-colors rounded-full flex items-center justify-center"
            aria-label="Account"
            :aria-expanded="isMenuOpen"
            @click="toggleAccountMenu"
          >
            <span
              v-if="userInitial"
              class="w-9 h-9 rounded-full bg-primary text-on-primary font-headline-md text-headline-md flex items-center justify-center select-none"
            >
              {{ userInitial }}
            </span>
            <span v-else class="material-symbols-outlined text-primary text-4xl">account_circle</span>
          </button>

          <transition
            enter-active-class="transition ease-out duration-150"
            enter-from-class="opacity-0 scale-95 -translate-y-1"
            enter-to-class="opacity-100 scale-100 translate-y-0"
            leave-active-class="transition ease-in duration-100"
            leave-from-class="opacity-100 scale-100 translate-y-0"
            leave-to-class="opacity-0 scale-95 -translate-y-1"
          >
            <div
              v-if="isMenuOpen"
              class="absolute right-0 mt-2 w-48 bg-surface-container-low border border-outline-variant/30 rounded-lg shadow-2xl overflow-hidden origin-top-right"
            >
              <router-link
                to="/profile"
                class="flex items-center gap-3 px-4 py-3 text-on-surface hover:bg-surface-container-high transition-colors"
                @click="closeAccountMenu"
              >
                <span class="material-symbols-outlined text-on-surface-variant">person</span>
                <span class="font-label-md text-label-md">Profile</span>
              </router-link>
              <button
                class="w-full flex items-center gap-3 px-4 py-3 text-red-500 hover:bg-surface-container-high transition-colors cursor-pointer text-left"
                @click="handleLogout"
              >
                <span class="material-symbols-outlined">logout</span>
                <span class="font-label-md text-label-md">Log out</span>
              </button>
            </div>
          </transition>
        </div>
      </template>

      <!-- Guest Interface -->
      <template v-else>
        <router-link
          to="/login"
          class="px-4 py-2 text-primary font-label-md text-label-md hover:bg-surface-container-high transition-colors rounded-lg"
        >
          Sign in
        </router-link>
        <router-link
          to="/register"
          class="px-4 py-2 bg-primary text-on-primary font-label-md text-label-md hover:opacity-90 transition-colors rounded-lg"
        >
          Sign up
        </router-link>
      </template>
    </div>
  </header>
</template>