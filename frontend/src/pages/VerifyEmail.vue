<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'

const timeLeft = ref(59)
let intervalId = null

const timerLabel = computed(() => {
  const minutes = Math.floor(timeLeft.value / 60)
  const seconds = String(timeLeft.value % 60).padStart(2, '0')
  return `0${minutes}:${seconds}`
})

const canResend = computed(() => timeLeft.value <= 0)

onMounted(() => {
  intervalId = setInterval(() => {
    if (timeLeft.value > 0) timeLeft.value -= 1
  }, 1000)
})

onUnmounted(() => {
  clearInterval(intervalId)
})

function handleResend() {
  if (!canResend.value) return
  alert('Verification email resent!')
  timeLeft.value = 59
}
</script>

<template>
  <div class="flex items-center justify-center min-h-screen">
    <div
      class="glass-card cinematic-glow rounded-xl p-8 md:p-12 max-w-lg w-full flex flex-col items-center text-center z-10"
    >
      <div class="relative mb-8">
        <div class="absolute inset-0 bg-primary-container opacity-20 blur-2xl rounded-full"></div>
        <div
          class="relative w-24 h-24 bg-surface-container-highest rounded-3xl flex items-center justify-center border border-primary/20 rotate-12 hover:rotate-0 transition-transform duration-500"
        >
          <span
            class="material-symbols-outlined fill text-[48px] text-primary-container"
            style="font-variation-settings: 'FILL' 1"
          >
            mark_email_unread
          </span>
        </div>
      </div>

      <h2 class="font-headline-lg text-headline-lg mb-4 text-on-surface">Verify your email</h2>
      <p class="font-body-lg text-body-lg text-on-surface-variant mb-10 max-w-sm">
        We've sent a verification link to your email address. Please check your inbox and click the link to
        activate your account.
      </p>

      <div class="w-full space-y-4">
        <button
          type="button"
          :disabled="!canResend"
          class="w-full bg-primary-container text-on-primary-container font-bold py-4 rounded-xl text-body-lg transition-all active:scale-95 hover:shadow-[0_0_20px_rgba(255,85,64,0.3)] disabled:opacity-50 disabled:cursor-not-allowed"
          @click="handleResend"
        >
          Resend Verification Link
        </button>
        <router-link
          to="/login"
          class="block w-full text-primary font-bold py-2 text-label-md hover:underline underline-offset-4 transition-all"
        >
          Change email address
        </router-link>
      </div>

      <div
        v-if="!canResend"
        class="mt-8 flex items-center gap-2 text-on-surface-variant/60 font-label-md text-label-md"
      >
        <span class="material-symbols-outlined text-[16px]">schedule</span>
        <span>Didn't receive it? You can resend in <span class="text-primary tabular-nums">{{ timerLabel }}</span></span>
      </div>
    </div>
  </div>
</template>
