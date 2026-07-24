<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import IconInput from '../components/form/IconInput.vue'
import OrDivider from '../components/form/OrDivider.vue'
import SocialLoginButtons from '../components/form/SocialLoginButtons.vue'
import { useAuthStore } from '../stores/AuthStore.js'

const router = useRouter()
const AuthStore = useAuthStore()

const email = ref('')
const password = ref('')
const rememberMe = ref(false)
const errorMessage = ref('')
const isSubmitting = ref(false)

// Check if user is already authenticated and redirect
onMounted(() => {
  if (AuthStore.token && AuthStore.user) {
    if (AuthStore.user.email_verified_at) {
      router.push('/home')
    } else {
      router.push('/verify-email')
    }
  }
})

async function handleSubmit() {
  errorMessage.value = '';

  if (!email.value || !password.value) {
    errorMessage.value = 'Please enter your email and password.';
    return;
  }

  isSubmitting.value = true;

  try {
    const data = await AuthStore.login({
      email: email.value,
      password: password.value,
      rememberMe: rememberMe.value,
    });

    console.log("login successfully", data);

    // Check if email is verified
    if (data.user && data.user.email_verified_at) {
      // Redirect to the page the user was trying to access, or home
      const redirectPath = router.currentRoute.value.query.redirect || '/home'
      router.push(redirectPath);
    } else {
      // Redirect to verify email page only if email is not verified
      router.push("/verify-email");
    }

  } catch (e) {
    errorMessage.value =
      e.response?.data?.message || e.message || 'Invalid email or password.';
    console.log(e);
  } finally {
    isSubmitting.value = false;
  }
}

function handleSocialLogin(provider) {
  // Wire this up to your OAuth flow.
  console.log('social login:', provider)
}
</script>

<template>
  <div class="min-h-screen flex items-center justify-center">
    <div
      class="w-full max-w-[440px] glass-card rounded-xl p-8 md:p-10 shadow-2xl flex flex-col gap-8 transition-transform"
    >
      <div class="text-center space-y-2">
        <h1 class="font-headline-lg text-headline-lg font-extrabold text-primary tracking-tight">Djtube</h1>
        <p class="font-body-sm text-body-sm text-on-surface-variant">Elevate your creative journey</p>
        <div
            v-if="errorMessage"
            class="text-red-500 text-sm bg-red-500/10 border border-red-500/30 rounded-lg px-4 py-3"
            role="alert"
          >
            {{ errorMessage }}
          </div>
      </div>

      <form class="flex flex-col gap-5" @submit.prevent="handleSubmit">
        <IconInput
          id="identity"
          v-model="email"
          label="Email"
          icon="alternate_email"
          type="email"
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

        <RouterLink to="/forgot-password">Forgot Password ?</RouterLink>
        

        <button
          type="submit"
          :disabled="isSubmitting"
          class="w-full bg-primary-container text-on-primary-container font-headline-md text-headline-md py-3.5 rounded-lg hover:brightness-110 active:scale-[0.98] transition-all shadow-lg shadow-primary-container/20 mt-2 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:brightness-100 disabled:active:scale-100"
        >
          {{ isSubmitting ? 'Signing in…' : 'Sign In' }}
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
  </div>
</template>