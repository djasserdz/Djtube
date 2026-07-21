<script setup>
const primaryLinks = [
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
    icon: "lock",
    to :"/register"
  },
  {
    key: "trending",
    label: "Trending",
    icon: "trending_up",
    to: "/trending",
  },
  {
    key: "library",
    label: "Library",
    icon: "video_library",
    to: "/library",
  },
];
</script>

<template>
  <aside
    class="fixed left-0 h-[calc(100vh-64px)] w-64 hidden md:flex flex-col gap-base-unit py-4 bg-surface-container-low border-r border-outline-variant/10"
  >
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

  <span>{{ item.label }}</span>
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
        <span class="font-label-md text-label-md">{{ item.label }}</span>
      </a>
    </footer>
  </aside>
</template>
