<script setup>
import { ref } from 'vue'
import { RouterView } from 'vue-router'
import TopNavBar from './components/layout/TopNavBar.vue'
import SideNavBar from './components/layout/SideNavBar.vue'
import MobileBottomNav from './components/layout/MobileBottomNav.vue'

const mobileMenuOpen = ref(false)
const sidebarCollapsed = ref(false)
</script>

<template>
  <div class="font-body-lg text-body-lg overflow-x-hidden min-h-screen bg-background">
    <TopNavBar @toggle-menu="mobileMenuOpen = !mobileMenuOpen" />

    <div class="flex pt-16 min-h-screen">
      <SideNavBar @collapse-change="sidebarCollapsed = $event" />

      <main 
        :class="[
          'flex-1 px-margin-mobile md:px-margin-desktop py-6 overflow-y-auto transition-all duration-300',
          !sidebarCollapsed ? 'md:ml-64' : 'md:ml-20'
        ]"
      >
        <RouterView />
      </main>
    </div>

    <MobileBottomNav variant="full" />
  </div>
</template>
