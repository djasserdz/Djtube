<script setup>
defineProps({
  links: {
    type: Array,
    default: () => ['About', 'Press', 'Copyright', 'Terms', 'Privacy']
  },
  showBrand: { type: Boolean, default: false },
  variant: { type: String, default: 'default' } // 'default' | 'plain'
})
</script>

<template>
  <footer
    :class="[
      'w-full py-10 px-margin-mobile md:px-margin-desktop flex flex-col items-center gap-4 border-t border-outline-variant',
      variant === 'plain' ? 'bg-background' : 'bg-surface'
    ]"
  >
    <span v-if="showBrand" class="font-headline-md text-headline-md text-primary">Djtube</span>
    <div class="flex flex-wrap justify-center gap-x-6 gap-y-2 text-center max-w-3xl">
      <a
        v-for="link in links"
        :key="link"
        href="#"
        class="font-label-sm text-label-sm text-on-surface-variant hover:text-primary transition-colors cursor-pointer"
      >
        {{ link }}
      </a>
    </div>
    <p class="font-label-sm text-label-sm text-on-surface-variant opacity-60">
      © 2024 Djtube. All rights reserved.
    </p>
  </footer>
</template>
