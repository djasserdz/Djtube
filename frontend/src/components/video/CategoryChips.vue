<script setup>
import { ref } from 'vue'

defineProps({
  categories: {
    type: Array,
    default: () => [
      'All',
      'Music',
      'Gaming',
      'Live',
      'Mixes',
      'Programming',
      'Podcast',
      'Cinematography',
      'Lo-fi'
    ]
  }
})

const selected = ref('All')
</script>

<template>
  <div class="flex gap-3 overflow-x-auto pb-6 no-scrollbar">
    <button
      v-for="category in categories"
      :key="category"
      type="button"
      class="whitespace-nowrap px-4 py-1.5 rounded-full font-label-md text-label-md transition-colors"
      :class="
        selected === category
          ? 'bg-on-surface text-background'
          : 'bg-surface-container-high text-on-surface hover:bg-surface-container-highest'
      "
      @click="selected = category"
    >
      {{ category }}
    </button>
  </div>
</template>
