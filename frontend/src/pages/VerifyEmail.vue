<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/AuthStore'
import { useEmailStore } from '../stores/EmailStore'

const route = useRoute()
const router = useRouter()
const authstore = useAuthStore()
const emailstore = useEmailStore()

const email = ref('')
const timeLeft = ref(0)
const isSubmitting = ref(false)
const verificationStatus = ref('idle') // idle, verifying, success, error
const errorMessage = ref('')
const verificationUrl = ref('') // For testing
let intervalId = null

const timerLabel = computed(() => {
  const minutes = Math.floor(timeLeft.value / 60)
  const seconds = String(timeLeft.value % 60).padStart(2, '0')
  return `0${minutes}:${seconds}`
})

const isValidEmail = computed(() => {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  return emailRegex.test(email.value)
})

const canResend = computed(() => timeLeft.value <= 0 && isValidEmail.value)

onMounted(() => {
  // Pre-fill email from auth store if user is logged in
  if (authstore.user?.email) {
    email.value = authstore.user.email
  }

  // Check if there's an error in the URL
  const error = route.query.error
  if (error === 'verification_failed') {
    verificationStatus.value = 'error'
    errorMessage.value = 'Verification failed. Please try again.'
  }
})

onUnmounted(() => {
  if (intervalId) clearInterval(intervalId)
})

function startTimer() {
  timeLeft.value = 59
  if (intervalId) clearInterval(intervalId)
  
  intervalId = setInterval(() => {
    if (timeLeft.value > 0) {
      timeLeft.value -= 1
    } else {
      clearInterval(intervalId)
    }
  }, 1000)
}

async function handleResend() {
  if (!canResend.value || isSubmitting.value) return
  
  isSubmitting.value = true
  try {
    const response = await emailstore.resendVerification(email.value)
    
    // Store verification URL for testing
    if (response?.verification_url) {
      verificationUrl.value = response.verification_url
    }
    
    alert(`Verification email sent to ${email.value}!`)
    startTimer()
  } catch (error) {
    console.error('Failed to send email:', error)
    alert(error.response?.data?.message || 'Failed to send verification email')
  } finally {
    isSubmitting.value = false
  }
}
</script>

<template>
  <div class="flex items-center justify-center min-h-screen px-4">
    <div
      class="glass-card cinematic-glow rounded-xl p-8 md:p-12 max-w-lg w-full flex flex-col items-center text-center z-10"
    >
      <!-- Error State -->
      <div v-if="verificationStatus === 'error'" class="flex flex-col items-center">
        <div class="relative mb-8">
          <div class="absolute inset-0 bg-error opacity-20 blur-2xl rounded-full"></div>
          <div
            class="relative w-24 h-24 bg-surface-container-highest rounded-3xl flex items-center justify-center border border-error/20"
          >
            <span class="material-symbols-outlined text-[48px] text-error">
              error
            </span>
          </div>
        </div>
        <h2 class="font-headline-lg text-headline-lg mb-4 text-on-surface">Verification failed</h2>
        <p class="font-body-lg text-body-lg text-on-surface-variant mb-8">{{ errorMessage }}</p>
        <button
          @click="verificationStatus = 'idle'"
          class="px-6 py-3 bg-primary text-on-primary rounded-xl font-bold hover:opacity-90 transition-all"
        >
          Try Again
        </button>
      </div>

      <!-- Default/Idle State -->
      <div v-else class="w-full">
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
        <p class="font-body-lg text-body-lg text-on-surface-variant mb-8 max-w-sm">
          Enter your email address below to receive your verification link.
        </p>

        <div class="w-full space-y-4">
          <div class="space-y-2 text-left">
            <label class="font-label-md text-label-md text-on-surface-variant">Email Address</label>
            <input 
              v-model="email"
              type="email"
              placeholder="name@example.com"
              class="w-full bg-surface-container-low border border-outline-variant rounded-xl p-3.5 text-on-surface focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-all text-body-md"
            />
          </div>

          <button
            type="button"
            :disabled="!canResend || isSubmitting"
            class="w-full bg-primary-container text-on-primary-container font-bold py-4 rounded-xl text-body-lg transition-all active:scale-95 hover:shadow-[0_0_20px_rgba(255,85,64,0.3)] disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
            @click="handleResend"
          >
            <span v-if="isSubmitting" class="material-symbols-outlined animate-spin text-[20px]">progress_activity</span>
            <span>{{ isSubmitting ? 'Sending...' : (timeLeft > 0 ? 'Resend Verification Link' : 'Send Verification Link') }}</span>
          </button>

          <router-link
            to="/login"
            class="block w-full text-primary font-bold py-2 text-label-md hover:underline underline-offset-4 transition-all"
          >
            Back to login
          </router-link>
        </div>

        <div
          v-if="timeLeft > 0"
          class="mt-8 flex items-center gap-2 text-on-surface-variant/60 font-label-md text-label-md"
        >
          <span class="material-symbols-outlined text-[16px]">schedule</span>
          <span>You can resend in <span class="text-primary tabular-nums">{{ timerLabel }}</span></span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.glass-card {
  background: rgba(30, 30, 30, 0.6);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(63, 63, 63, 0.3);
}
</style>