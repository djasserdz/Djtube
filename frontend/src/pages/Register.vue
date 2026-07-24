<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import IconInput from '../components/form/IconInput.vue'
import OrDivider from '../components/form/OrDivider.vue'
import SocialLoginButtons from '../components/form/SocialLoginButtons.vue'
import { useAuthStore } from '../stores/AuthStore.js'

const router = useRouter()
const AuthStore = useAuthStore()

const fullName = ref('')
const email = ref('')
const password = ref('')
const agreedToTerms = ref(false)

const isSubmitting = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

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

    // Show success message and redirect to login
    successMessage.value = "Registration successful! Please check your email to verify your account before logging in.";
    setTimeout(() => {
      router.push("/login");
    }, 3000);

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
  <div class="flex items-center justify-center min-h-screen">
    <div
      class="w-full max-w-[440px] glass-card rounded-xl p-8 md:p-10 shadow-2xl flex flex-col gap-8 transition-transform"
    >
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

        <div
          v-if="successMessage"
          class="text-green-500 text-sm bg-green-500/10 border border-green-500/30 rounded-lg px-4 py-3"
          role="alert"
        >
          {{ successMessage }}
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
</template>