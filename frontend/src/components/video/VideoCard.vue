<script setup>
import { useRouter } from 'vue-router'

const props = defineProps({
  videoId: { type: String, required: true },
  thumbnail: { type: String, required: true },
  thumbnailAlt: { type: String, default: '' },
  duration: { type: String, required: true },
  avatar: { type: String, required: true },
  avatarAlt: { type: String, default: '' },
  title: { type: String, required: true },
  channel: { type: String, required: true },
  views: { type: String, required: true },
  uploaded: { type: String, required: true }
})

const router = useRouter()

const handleClick = () => {
  router.push(`/video/${props.videoId}`)
}
</script>

<template>
  <div class="group cursor-pointer" @click="handleClick">
    <div class="relative aspect-video rounded-xl overflow-hidden mb-3 video-glow transition-all duration-300">
      <img
        :src="thumbnail"
        :alt="thumbnailAlt"
        class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
      />
      <div class="absolute bottom-2 right-2 bg-black/80 text-white font-label-sm text-label-sm px-1.5 py-0.5 rounded">
        {{ duration }}
      </div>
      <div class="absolute inset-0 bg-primary/10 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
        <span class="material-symbols-outlined text-6xl text-white">play_circle</span>
      </div>
    </div>
    <div class="flex gap-3">
      <div class="w-10 h-10 rounded-full bg-surface-container-high shrink-0 overflow-hidden">
        <img :src="avatar" :alt="avatarAlt" class="w-full h-full object-cover" />
      </div>
      <div class="flex flex-col">
        <h3
          class="font-headline-md text-body-lg text-on-surface line-clamp-2 leading-snug group-hover:text-primary transition-colors"
        >
          {{ title }}
        </h3>
        <p class="text-on-surface-variant font-label-md text-label-md mt-1">{{ channel }}</p>
        <p class="text-on-surface-variant font-label-sm text-label-sm">{{ views }} views • {{ uploaded }}</p>
      </div>
    </div>
  </div>
</template>
