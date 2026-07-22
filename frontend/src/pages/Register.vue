<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import IconInput from '../components/form/IconInput.vue'
import OrDivider from '../components/form/OrDivider.vue'
import SocialLoginButtons from '../components/form/SocialLoginButtons.vue'
import AppFooter from '../components/layout/AppFooter.vue'
import { useAuthStore } from '../stores/AuthStore.js'

const router = useRouter()
const AuthStore = useAuthStore()

const fullName = ref('')
const email = ref('')
const password = ref('')
const agreedToTerms = ref(false)

const isSubmitting = ref(false)
const errorMessage = ref('')

const isNameValid = computed(() =>
  fullName.value.trim().length >= 3
);

const isEmailValid = computed(() =>
  /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)
);

const passwordValidation = computed(() => ({
  length: password.value.length >= 8,
  letter: /[a-zA-Z]/.test(password.value),
  number: /\d/.test(password.value),
  mixedCase: /(?=.*[a-z])(?=.*[A-Z])/.test(password.value),
}));

const isPasswordValid = computed(() =>
  Object.values(passwordValidation.value).every(Boolean)
);

const isFormValid = computed(() =>
  isNameValid.value &&
  isEmailValid.value &&
  isPasswordValid.value &&
  agreedToTerms.value
);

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

async function handleSubmit() {
  errorMessage.value = '';

  if (!isNameValid.value) {
    errorMessage.value = 'Please enter your full name (at least 3 characters).';
    return;
  }

  if (!isEmailValid.value) {
    errorMessage.value = 'Please enter a valid email address.';
    return;
  }

  if (!isPasswordValid.value) {
    errorMessage.value = 'Please meet all password requirements.';
    return;
  }

  if (!agreedToTerms.value) {
    errorMessage.value = 'You must agree to the Terms of Service and Privacy Policy to continue.';
    return;
  }

  isSubmitting.value = true;

  try {
    const data = await AuthStore.register({
      username: fullName.value,
      email: email.value,
      password: password.value,
    });

    console.log("Registration successful:", data);

    fullName.value = "";
    password.value = "";
    agreedToTerms.value = false;

    // Check if email is verified or redirect to verification URL
    if (data.user && data.user.emailVerified) {
      router.push("/home");
    } else {
      // Backend sends email with verification link
      // Redirect to verify-email page and pre-fill email
      router.push("/verify-email");
    }

  } catch (e) {
    errorMessage.value =
      e.response?.data?.message || e.message || 'Registration failed. Please try again.';
    console.error("Registration failed:", e.response?.data || e.message);
  } finally {
    isSubmitting.value = false;
  }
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
            <div
              v-if="errorMessage"
              class="text-red-500 text-sm bg-red-500/10 border border-red-500/30 rounded-lg px-4 py-3"
              role="alert"
            >
              {{ errorMessage }}
            </div>

            <div>
              <IconInput
                id="full_name"
                v-model="fullName"
                label="Full Name"
                icon="person"
                placeholder="Enter your full name"
                uppercase-label
              />
              <ul class="mt-2 text-sm">
                <li :class="isNameValid ? 'text-green-500' : 'text-red-500'">
                  ✔ At least 3 characters
                </li>
              </ul>
            </div>

            <div>
              <IconInput
                id="email"
                v-model="email"
                label="Email Address"
                icon="mail"
                type="email"
                placeholder="name@company.com"
                uppercase-label
              />
              <p v-if="email && !isEmailValid" class="text-red-500 text-sm mt-1">
                Please enter a valid email address.
              </p>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <IconInput
                  id="password"
                  v-model="password"
                  label="Password"
                  icon="lock"
                  type="password"
                  placeholder="••••••••"
                  uppercase-label
                />
                <ul class="mt-2 text-sm">
                  <li :class="passwordValidation.length ? 'text-green-500' : 'text-red-500'">
                    ✔ At least 8 characters
                  </li>
                  <li :class="passwordValidation.letter ? 'text-green-500' : 'text-red-500'">
                    ✔ Contains a letter
                  </li>
                  <li :class="passwordValidation.number ? 'text-green-500' : 'text-red-500'">
                    ✔ Contains a number
                  </li>
                  <li :class="passwordValidation.mixedCase ? 'text-green-500' : 'text-red-500'">
                    ✔ Contains uppercase and lowercase letters
                  </li>
                </ul>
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
              :disabled="!isFormValid || isSubmitting"
              class="w-full bg-primary text-on-primary font-bold py-4 rounded-lg hover:brightness-110 active:scale-[0.98] transition-all flex items-center justify-center gap-2 mt-4 shadow-lg shadow-primary/20 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:brightness-100 disabled:active:scale-100"
            >
              <span>{{ isSubmitting ? 'Creating account…' : 'Create Creator Account' }}</span>
              <span v-if="!isSubmitting" class="material-symbols-outlined">arrow_forward</span>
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