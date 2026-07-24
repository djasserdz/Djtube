<script setup>
import { onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useEmailStore } from '../stores/EmailStore'
import { useAuthStore } from '../stores/AuthStore'

const route = useRoute()
const router = useRouter()
const emailstore = useEmailStore()
const authstore = useAuthStore()

onMounted(async () => {
  const token = route.query.token
  
  console.log('EmailVerify page mounted, token:', token)
  
  if (token) {
    try {
      // Send POST request to backend to verify email
      // Backend endpoint is POST /api/v1/email/verify
      const response = await emailstore.verifyemail(token)
      console.log('Verification successful:', response)
      
      // Refresh user data to get updated verification status
      await authstore.fetchUser()
      
      // Redirect to home page after successful verification
      router.push('/home')
    } catch (error) {
      console.error('Verification failed:', error)
      console.error('Error details:', error.response?.data || error.message)
      // Show error message
      alert('Verification failed: ' + (error.response?.data?.message || error.message))
      // Redirect to verify email page with error
      router.push('/verify-email?error=verification_failed')
    }
  } else {
    console.log('No token provided')
    // No token provided, redirect to verify email page
    router.push('/verify-email')
  }
})
</script>

<template>
  <div class="flex items-center justify-center min-h-screen">
    <div class="text-center">
      <span class="material-symbols-outlined animate-spin text-4xl text-primary">progress_activity</span>
      <p class="mt-4 text-on-surface-variant">Verifying your email...</p>
    </div>
  </div>
</template>