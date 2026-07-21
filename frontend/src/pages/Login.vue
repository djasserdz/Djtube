<script setup>
import { ref } from 'vue'
import IconInput from '../components/form/IconInput.vue'
import OrDivider from '../components/form/OrDivider.vue'
import SocialLoginButtons from '../components/form/SocialLoginButtons.vue'
import AppFooter from '../components/layout/AppFooter.vue'

const identity = ref('')
const password = ref('')
const rememberMe = ref(false)

function handleSubmit() {
  // Wire this up to your auth API.
}

function handleSocialLogin(provider) {
  // Wire this up to your OAuth flow.
  console.log('social login:', provider)
}
</script>

<template>
  <div class="min-h-screen flex flex-col">
    <!-- Atmospheric background -->
    <div class="fixed inset-0 -z-10 overflow-hidden">
      <div
        class="w-full h-full bg-cover bg-center opacity-40 mix-blend-screen"
        style="
          background-image: url('https://lh3.googleusercontent.com/aida-public/AB6AXuBjSnp8qQmS8AU7bLkcrFFvEizY-xx8mrICtE-_HuDwYrwt-W33J7-ypD0uxZKAv3hZkM6S7yrVVq4gmoFF5k94Y7hB6AOhkWXa4Lz9ZCx2MNrTHVr_pUU72y18BKRzekbloA20AZr3Uv-BcQijqLKFNAZjXQgU81DGc5nD4Cuxouqs-s5NNZFeYQKYN-GCpc6Jag4958QUPzCEjyVhVk1jXg_K6yyNTF4e4_j_CfG6WLGlG79HSNlkGrFzNPEnC_gr8FoztLkvHQ');
        "
      ></div>
      <div class="absolute inset-0 bg-gradient-to-b from-background/40 via-background to-background"></div>
    </div>

    <main class="flex-grow flex items-center justify-center p-margin-mobile md:p-margin-desktop relative z-10">
      <div
        class="w-full max-w-[440px] glass-card rounded-xl p-8 md:p-10 shadow-2xl flex flex-col gap-8 transition-transform"
      >
        <div class="text-center space-y-2">
          <h1 class="font-headline-lg text-headline-lg font-extrabold text-primary tracking-tight">Djtube</h1>
          <p class="font-body-sm text-body-sm text-on-surface-variant">Elevate your creative journey</p>
        </div>

        <form class="flex flex-col gap-5" @submit.prevent="handleSubmit">
          <IconInput
            id="identity"
            v-model="identity"
            label="Email or Username"
            icon="alternate_email"
            placeholder="Enter your credentials"
          />

          <IconInput
            id="password"
            v-model="password"
            label="Password"
            icon="lock"
            type="password"
            placeholder="••••••••"
            forgot-link
          />

          <label class="flex items-center gap-2 cursor-pointer w-fit">
            <input
              v-model="rememberMe"
              type="checkbox"
              class="rounded border-outline-variant bg-surface-container-low text-primary focus:ring-primary focus:ring-offset-background h-4 w-4"
            />
            <span class="font-label-md text-label-md text-on-surface-variant">Keep me logged in</span>
          </label>

          <button
            type="submit"
            class="w-full bg-primary-container text-on-primary-container font-headline-md text-headline-md py-3.5 rounded-lg hover:brightness-110 active:scale-[0.98] transition-all shadow-lg shadow-primary-container/20 mt-2"
          >
            Sign In
          </button>
        </form>

        <OrDivider />

        <SocialLoginButtons @select="handleSocialLogin" />

        <div class="text-center pt-2">
          <p class="font-body-sm text-body-sm text-on-surface-variant">
            Don't have an account?
            <router-link
              to="/register"
              class="font-label-md text-label-md text-primary font-bold hover:underline hover:brightness-125 transition-all"
            >
              Register for free
            </router-link>
          </p>
        </div>
      </div>

      <div class="absolute top-10 right-10 flex gap-4 hidden lg:flex">
        <button
          type="button"
          class="h-12 w-12 rounded-full border border-primary/20 flex items-center justify-center bg-surface-container-low hover:bg-surface-container-high cursor-pointer transition-all"
          aria-label="Toggle dark mode"
        >
          <span class="material-symbols-outlined text-primary">dark_mode</span>
        </button>
        <button
          type="button"
          class="h-12 w-12 rounded-full border border-primary/20 flex items-center justify-center bg-surface-container-low hover:bg-surface-container-high cursor-pointer transition-all"
          aria-label="Change language"
        >
          <span class="material-symbols-outlined text-primary">translate</span>
        </button>
      </div>
    </main>

    <AppFooter class="relative z-10 border-t border-outline-variant/10" variant="plain" />
  </div>
</template>
