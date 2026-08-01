<script setup>
import { computed, ref, watch } from 'vue'
import { useAuthStore } from '../../stores/AuthStore'

const emit = defineEmits(['collapse-change'])

const AuthStore = useAuthStore()
const isCollapsed = ref(false)

const isAuthenticated = computed(() => !!AuthStore.token && !!AuthStore.user)
const isEmailVerified = computed(() => {
  // Check if email_verified_at is not null (using the correct field name from backend)
  return !!AuthStore.user?.email_verified_at
})

const guestLinks = [
  {
    key: "home",
    label: "Home",
    icon: "home",
    to: "/home",
  },
  {
    key:"login",
    label:"Login",
    icon: "login",
    to :"/login"
  },
  {
    key:"register",
    label:"Register",
    icon: "person_add",
    to :"/register"
  }
]

const unverifiedLinks = [
  {
    key: "home",
    label: "Home",
    icon: "home",
    to: "/home",
  },
  {
    key: "verify-email",
    label: "Verify Email",
    icon: "verified",
    to: "/verify-email"
  },
  {
    key: "logout",
    label: "Logout",
    icon: "logout",
    action: "logout"
  }
]

const authLinks = [
  {
    key: "home",
    label: "Home",
    icon: "home",
    to: "/home",
  },
  {
    key: "profile",
    label: "Profile",
    icon: "person",
    to: "/profile",
  },
  {
    key: "channel",
    label: "My Channel",
    icon: "business",
    to: "/channel-management",
  },
  {
    key: "channel-stats",
    label: "Channel Stats",
    icon: "bar_chart",
    to: "/channel-stats",
  },
  {
    key: "upload-video",
    label: "Upload Video",
    icon: "upload",
    to: "/upload-video",
  },
  {
    key: "library",
    label: "Library",
    icon: "video_library",
    to: "/library",
  }
]

const primaryLinks = computed(() => {
  if (!isAuthenticated.value) {
    return guestLinks
  }
  if (!isEmailVerified.value) {
    return unverifiedLinks
  }
  return authLinks
})

const utilityLinks = [
  {
    key: "settings",
    label: "Settings",
    icon: "settings",
  },
  {
    key: "help",
    label: "Help",
    icon: "help",
  }
]

// Watch for token changes to fetch user data
watch(() => AuthStore.token, (newToken) => {
  if (newToken && !AuthStore.user) {
    AuthStore.fetchUser().catch(e => {
      console.error("Failed to fetch user:", e.response?.data || e.message)
    })
  }
})

function toggleCollapse() {
  isCollapsed.value = !isCollapsed.value
  emit('collapse-change', isCollapsed.value)
}

function handleLogout() {
  AuthStore.logout()
}
</script>

<template>
  <aside
    :class="[
      'fixed left-0 h-[calc(100vh-64px)] hidden md:flex flex-col gap-base-unit py-4 bg-surface-container-low border-r border-outline-variant/10 transition-all duration-300',
      isCollapsed ? 'w-20' : 'w-64'
    ]"
  >
    <!-- Collapse Toggle Button -->
    <button
      @click="toggleCollapse"
      class="mx-3 mb-2 p-2 rounded-lg hover:bg-surface-container-high transition-colors self-start cursor-pointer"
      aria-label="Toggle sidebar"
    >
      <span class="material-symbols-outlined text-on-surface-variant">
        {{ isCollapsed ? 'menu_open' : 'menu' }}
      </span>
    </button>

    <nav class="flex-1 px-3 space-y-1">
      <RouterLink
        v-for="item in primaryLinks.filter(i => !i.action)"
        :key="item.key"
        :to="item.to"
        class="flex items-center gap-4 px-4 py-3 rounded-lg transition-all duration-200"
      >
        <span class="material-symbols-outlined">
          {{ item.icon }}
        </span>
        <span v-if="!isCollapsed">{{ item.label }}</span>
      </RouterLink>
      
      <button
        v-for="item in primaryLinks.filter(i => i.action)"
        :key="item.key"
        @click="handleLogout"
        class="flex items-center gap-4 px-4 py-3 rounded-lg transition-all duration-200 w-full hover:bg-surface-container-high cursor-pointer"
      >
        <span class="material-symbols-outlined">
          {{ item.icon }}
        </span>
        <span v-if="!isCollapsed">{{ item.label }}</span>
      </button>
    </nav>

    <footer class="px-3 pb-4 space-y-1">
      <a
        v-for="item in utilityLinks"
        :key="item.key"
        href="#"
        class="flex items-center gap-4 px-4 py-2 rounded-lg transition-all cursor-pointer duration-200 text-on-surface-variant hover:bg-surface-container-high"
      >
        <span class="material-symbols-outlined">{{ item.icon }}</span>
        <span v-if="!isCollapsed" class="font-label-md text-label-md">{{ item.label }}</span>
      </a>
    </footer>
  </aside>
</template>
