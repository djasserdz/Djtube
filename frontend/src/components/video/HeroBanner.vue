<script setup>
defineProps({
  image: { type: String, required: true },
  imageAlt: { type: String, default: '' },
  badge: { type: String, default: 'Trending #1' },
  meta: { type: String, required: true },
  title: { type: String, required: true }
})
</script>

<template>
  <section class="mb-10 group relative rounded-xl overflow-hidden aspect-[21/9] md:aspect-[3/1] bg-surface-container">
    <div class="absolute inset-0 z-10 bg-gradient-to-t from-background via-transparent to-transparent opacity-90"></div>
    <div class="absolute inset-0 z-0 scale-105 group-hover:scale-100 transition-transform duration-700">
      <img :src="image" :alt="imageAlt" class="w-full h-full object-cover" />
    </div>
    <div class="absolute bottom-0 left-0 z-20 p-6 md:p-10 max-w-2xl">
      <div class="flex items-center gap-2 mb-3">
        <span class="bg-primary-container text-on-primary-container text-[10px] font-bold px-2 py-0.5 rounded uppercase tracking-widest">
          {{ badge }}
        </span>
        <span class="text-on-surface-variant font-label-sm text-label-sm">{{ meta }}</span>
      </div>
      <h1 class="font-display-lg text-headline-lg md:text-display-lg text-on-surface mb-4 leading-tight">
        {{ title }}
      </h1>
      <div class="flex gap-4 items-center">
        <button class="bg-primary text-on-primary px-8 py-3 rounded-full font-bold hover:scale-105 transition-transform flex items-center gap-2">
          <span class="material-symbols-outlined fill" style="font-variation-settings: 'FILL' 1">play_arrow</span>
          Watch Now
        </button>
        <button class="bg-white/10 backdrop-blur-md text-on-surface px-6 py-3 rounded-full font-bold hover:bg-white/20 transition-all">
          Save for later
        </button>
      </div>
    </div>
  </section>
</template>
