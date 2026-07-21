<script setup>
defineProps({
  withIcon: { type: Boolean, default: false },
  size: { type: String, default: 'lg' } // 'lg' | 'mobile'
})
</script>

<template>
  <router-link to="/" class="flex items-center gap-2">
    <span
      v-if="withIcon"
      class="material-symbols-outlined fill text-primary text-4xl"
      style="font-variation-settings: 'FILL' 1"
    >
      play_circle
    </span>
    <span
      :class="[
        'font-extrabold text-primary tracking-tighter',
        size === 'mobile'
          ? 'font-headline-lg-mobile text-headline-lg-mobile'
          : 'font-headline-lg-mobile text-headline-lg-mobile md:font-headline-lg md:text-headline-lg'
      ]"
    >
      Djtube
    </span>
  </router-link>
</template>
