<script setup>
defineProps({
  label: { type: String, default: 'OR CONTINUE WITH' }
})
</script>

<template>
  <div class="relative flex items-center">
    <div class="flex-grow border-t border-outline-variant/30"></div>
    <span class="flex-shrink mx-4 font-label-sm text-label-sm text-on-surface-variant/50">{{ label }}</span>
    <div class="flex-grow border-t border-outline-variant/30"></div>
  </div>
</template>
