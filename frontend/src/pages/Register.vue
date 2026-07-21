<script setup>
import { ref, computed } from 'vue'
import IconInput from '../components/form/IconInput.vue'
import OrDivider from '../components/form/OrDivider.vue'
import SocialLoginButtons from '../components/form/SocialLoginButtons.vue'
import AppFooter from '../components/layout/AppFooter.vue'

const fullName = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const agreedToTerms = ref(false)

const passwordsMatch = computed(() => {
  if (!password.value || !confirmPassword.value) return null
  return password.value === confirmPassword.value
})

const confirmBorderClass = computed(() => {
  if (passwordsMatch.value === null) return ''
  return passwordsMatch.value ? 'border-primary' : 'border-error'
})

const perks = [
  { icon: 'movie', title: 'Cinema Quality', description: 'Upload up to 8K HDR content seamlessly.' },
  { icon: 'monetization_on', title: 'Creator-First', description: 'Industry leading revenue share models.' }
]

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

function handleSubmit() {
  // Wire this up to your registration API.
}

function handleSocialSignup(provider) {
  console.log('social signup:', provider)
}
</script>

<template>
  <div class="font-body-lg text-body-lg overflow-x-hidden min-h-screen flex flex-col">
    <main class="relative z-10 flex-grow flex items-center justify-center px-margin-mobile py-12">
      <div
        class="w-full max-container-max max-w-5xl grid md:grid-cols-2 bg-surface-container-low rounded-xl overflow-hidden shadow-2xl border border-outline-variant/30"
      >
        <!-- Left: pitch panel -->
        <div class="hidden md:flex flex-col justify-between p-12 bg-surface-container-high relative overflow-hidden">
          <div class="relative z-10">
            <h1 class="font-display-lg text-display-lg text-on-surface leading-tight mb-6">
              Start your <span class="text-primary">creator</span> journey.
            </h1>
            <p class="font-body-lg text-body-lg text-on-surface-variant max-w-sm">
              Join the next generation of high-fidelity video streaming. Share your vision with a professional
              global audience.
            </p>
          </div>

          <div class="mt-auto relative z-10 space-y-6">
            <div v-for="perk in perks" :key="perk.title" class="flex items-center gap-4 group">
              <div
                class="w-12 h-12 rounded-full bg-primary/10 flex items-center justify-center text-primary group-hover:bg-primary group-hover:text-on-primary transition-all duration-300"
              >
                <span class="material-symbols-outlined">{{ perk.icon }}</span>
              </div>
              <div>
                <p class="font-label-md text-label-md text-on-surface uppercase tracking-widest">
                  {{ perk.title }}
                </p>
                <p class="text-on-surface-variant text-sm">{{ perk.description }}</p>
              </div>
            </div>
          </div>

          <div class="absolute -bottom-24 -left-24 w-64 h-64 bg-primary/10 blur-[120px] rounded-full"></div>
          <div class="absolute top-10 right-10 w-32 h-32 bg-primary/5 blur-[60px] rounded-full"></div>
        </div>

        <!-- Right: the form -->
        <div class="p-8 md:p-12 bg-surface-container-low">
          <div class="mb-8">
            <h2
              class="font-headline-lg-mobile text-headline-lg-mobile md:font-headline-md md:text-headline-md text-on-surface"
            >
              Create your account
            </h2>
            <p class="text-on-surface-variant font-body-sm text-body-sm mt-1">
              Already have an account?
              <router-link to="/login" class="text-primary hover:underline font-semibold">Sign in</router-link>
            </p>
          </div>

          <form class="space-y-5" @submit.prevent="handleSubmit">
            <IconInput
              id="full_name"
              v-model="fullName"
              label="Full Name"
              icon="person"
              placeholder="Enter your full name"
              uppercase-label
            />

            <IconInput
              id="email"
              v-model="email"
              label="Email Address"
              icon="mail"
              type="email"
              placeholder="name@company.com"
              uppercase-label
            />

            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
              <IconInput
                id="password"
                v-model="password"
                label="Password"
                icon="lock"
                type="password"
                placeholder="••••••••"
                uppercase-label
              />
              <div class="space-y-2">
                <label
                  for="confirm_password"
                  class="font-label-md text-label-md text-on-surface-variant uppercase tracking-wider ml-1"
                  >Confirm Password</label
                >
                <div class="relative group">
                  <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-on-surface-variant">
                    <span class="material-symbols-outlined text-[20px]">verified_user</span>
                  </div>
                  <input
                    id="confirm_password"
                    v-model="confirmPassword"
                    type="password"
                    placeholder="••••••••"
                    class="w-full bg-surface-container-high border rounded-lg py-3.5 pl-11 pr-4 focus:outline-none focus:ring-1 focus:ring-primary/30 transition-all placeholder:text-on-surface-variant/50"
                    :class="confirmBorderClass || 'border-outline-variant focus:border-primary'"
                  />
                </div>
              </div>
            </div>

            <div class="flex items-start gap-3 py-2">
              <div class="flex items-center h-5">
                <input
                  id="terms"
                  v-model="agreedToTerms"
                  type="checkbox"
                  class="w-4 h-4 bg-surface-container-high border-outline-variant rounded text-primary focus:ring-primary focus:ring-offset-surface-container-low transition-colors"
                />
              </div>
              <label for="terms" class="text-body-sm font-body-sm text-on-surface-variant leading-snug">
                I agree to the <a href="#" class="text-primary hover:underline">Terms of Service</a> and
                <a href="#" class="text-primary hover:underline">Privacy Policy</a>, including how Djtube uses my
                data.
              </label>
            </div>

            <button
              type="submit"
              class="w-full bg-primary text-on-primary font-bold py-4 rounded-lg hover:brightness-110 active:scale-[0.98] transition-all flex items-center justify-center gap-2 mt-4 shadow-lg shadow-primary/20"
            >
              <span>Create Creator Account</span>
              <span class="material-symbols-outlined">arrow_forward</span>
            </button>

            <OrDivider label="Or sign up with" />

            <SocialLoginButtons @select="handleSocialSignup" />
          </form>
        </div>
      </div>
    </main>

    <AppFooter :links="footerLinks" />
  </div>
</template>
