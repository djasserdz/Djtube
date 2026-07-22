<script setup>
import { computed, ref, watch } from 'vue'
import { useAuthStore } from '../../stores/AuthStore'

const emit = defineEmits(['collapse-change'])

const AuthStore = useAuthStore()
const isCollapsed = ref(false)

const isAuthenticated = computed(() => !!AuthStore.token && !!AuthStore.user)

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
    key: "library",
    label: "Library",
    icon: "video_library",
    to: "/library",
  }
]

const primaryLinks = computed(() => isAuthenticated.value ? authLinks : guestLinks)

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
        v-for="item in primaryLinks"
        :key="item.key"
        :to="item.to"
        class="flex items-center gap-4 px-4 py-3 rounded-lg transition-all duration-200"
      >
        <span class="material-symbols-outlined">
          {{ item.icon }}
        </span>
        <span v-if="!isCollapsed">{{ item.label }}</span>
      </RouterLink>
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
