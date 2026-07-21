<script setup>
defineEmits(['toggle-menu'])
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
      <button
        class="p-1 cursor-pointer active:opacity-80 hover:bg-surface-container-high transition-colors rounded-full"
        aria-label="Account"
      >
        <span class="material-symbols-outlined text-primary text-4xl">account_circle</span>
      </button>
    </div>
  </header>
</template>
