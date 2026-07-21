<script setup>
import CategoryChips from '../components/video/CategoryChips.vue'
import HeroBanner from '../components/video/HeroBanner.vue'
import VideoCard from '../components/video/VideoCard.vue'
import AppFooter from '../components/layout/AppFooter.vue'
import { heroVideo, videos } from '../data/videos.js'

const footerLinks = [
  'About',
  'Press',
  'Copyright',
  'Contact us',
  'Creators',
  'Advertise',
  'Developers',
  'Terms',
  'Privacy',
  'Policy & Safety'
]
</script>

<template>
  <div>
    <CategoryChips />

    <HeroBanner
      :image="heroVideo.image"
      :image-alt="heroVideo.imageAlt"
      :badge="heroVideo.badge"
      :meta="heroVideo.meta"
      :title="heroVideo.title"
    />

    <section>
      <div class="flex justify-between items-center mb-6">
        <h2 class="font-headline-lg text-headline-lg text-on-surface">Recommended for you</h2>
        <button class="text-primary font-label-md text-label-md hover:underline flex items-center gap-1">
          View all <span class="material-symbols-outlined text-sm">chevron_right</span>
        </button>
      </div>

      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-x-6 gap-y-10">
        <VideoCard
          v-for="video in videos"
          :key="video.id"
          :thumbnail="video.thumbnail"
          :duration="video.duration"
          :avatar="video.avatar"
          :title="video.title"
          :channel="video.channel"
          :views="video.views"
          :uploaded="video.uploaded"
        />
      </div>
    </section>

    <AppFooter class="mt-20" :links="footerLinks" show-brand />
  </div>
</template>
