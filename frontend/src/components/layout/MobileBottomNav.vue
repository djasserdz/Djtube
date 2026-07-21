<script setup>
const props = defineProps({
  active: { type: String, default: 'home' },
  variant: { type: String, default: 'full' } // 'full' (5 items, filled surface) | 'simple' (4 items)
})

const fullItems = [
  { key: 'home', label: 'Home', icon: 'home' },
  { key: 'trending', label: 'Trending', icon: 'trending_up' },
  { key: 'create', label: 'Create', icon: 'add_circle' },
  { key: 'subs', label: 'Subs', icon: 'subscriptions' },
  { key: 'library', label: 'Library', icon: 'video_library' }
]

const simpleItems = [
  { key: 'home', label: 'Home', icon: 'home' },
  { key: 'shorts', label: 'Shorts', icon: 'movie_filter' },
  { key: 'subscriptions', label: 'Subscriptions', icon: 'subscriptions' },
  { key: 'library', label: 'Library', icon: 'video_library' }
]

const items = props.variant === 'simple' ? simpleItems : fullItems
</script>

<template>
  <nav
    v-if="variant === 'simple'"
    class="fixed bottom-0 left-0 w-full z-50 flex justify-around items-center py-2 md:hidden bg-surface-container-lowest shadow-lg"
  >
    <div
      v-for="item in items"
      :key="item.key"
      class="flex flex-col items-center justify-center"
      :class="active === item.key ? 'text-on-surface' : 'text-on-surface-variant hover:text-on-surface'"
    >
      <span class="material-symbols-outlined">{{ item.icon }}</span>
      <span class="font-label-sm text-label-sm">{{ item.label }}</span>
    </div>
  </nav>

  <nav
    v-else
    class="md:hidden fixed bottom-0 left-0 w-full bg-surface-container flex justify-around items-center h-16 z-50 px-2"
  >
    <a
      v-for="item in items"
      :key="item.key"
      href="#"
      class="flex flex-col items-center gap-1"
      :class="active === item.key ? 'text-primary' : 'text-on-surface-variant'"
    >
      <span class="material-symbols-outlined" :class="{ fill: active === item.key }">{{ item.icon }}</span>
      <span :class="active === item.key ? 'text-[10px] font-bold' : 'text-[10px]'">{{ item.label }}</span>
    </a>
  </nav>
</template>
