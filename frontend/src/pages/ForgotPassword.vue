<script setup>
import { ref } from 'vue'
import AppFooter from '../components/layout/AppFooter.vue'

const step = ref('forgot') // 'forgot' | 'recover'
const email = ref('')
const securityQuestion = ref('What was the name of your first channel?')
const securityAnswer = ref('')
const backupEmail = ref('')

const questions = [
  'What was the name of your first channel?',
  'In which city did you record your first video?',
  'What was your childhood nickname?'
]

function goTo(next) {
  step.value = next
}

function handleRecover() {
  // Wire this up to your account-recovery API.
}
</script>

<template>
  <div class="flex flex-col min-h-screen">
    <main class="flex-grow flex items-center justify-center pt-20 pb-10 px-margin-mobile">
      <div class="relative z-10 w-full max-w-[480px]">
        <!-- Step 1: forgot password -->
        <div v-if="step === 'forgot'" class="step-transition glass-panel rounded-xl p-8 shadow-2xl">
          <div class="flex flex-col gap-6">
            <div class="flex flex-col gap-2">
              <h1 class="font-headline-lg text-on-surface">Forgot Password</h1>
              <p class="font-body-lg text-on-surface-variant">
                Enter the email associated with your Djtube account and we'll send you a recovery link.
              </p>
            </div>

            <div class="flex flex-col gap-4">
              <div class="flex flex-col gap-2">
                <label for="email" class="font-label-md text-on-surface-variant ml-1">Email Address</label>
                <input
                  id="email"
                  v-model="email"
                  type="email"
                  placeholder="creator@djtube.com"
                  class="bg-surface-container-low border border-outline-variant rounded-lg p-4 font-body-lg text-on-surface focus:outline-none focus:border-primary-container primary-glow transition-all"
                />
              </div>
              <button
                type="button"
                class="bg-[#FF0000] hover:bg-[#D00000] text-white font-headline-md py-4 rounded-lg transition-all transform active:scale-95 shadow-lg shadow-red-900/20"
                @click="goTo('recover')"
              >
                Send Recovery Link
              </button>
            </div>

            <div class="flex flex-col items-center gap-4 mt-2">
              <div class="flex items-center gap-2 w-full">
                <div class="h-px bg-outline-variant flex-grow"></div>
                <span class="font-label-sm text-on-surface-variant uppercase tracking-widest">Or</span>
                <div class="h-px bg-outline-variant flex-grow"></div>
              </div>
              <button
                type="button"
                class="font-label-md text-primary hover:text-primary-container transition-colors flex items-center gap-2"
                @click="goTo('recover')"
              >
                <span class="material-symbols-outlined text-[18px]">account_circle</span>
                Try recovering account email instead
              </button>
            </div>
          </div>
        </div>

        <!-- Step 2: recover via security question -->
        <div v-else class="step-transition glass-panel rounded-xl p-8 shadow-2xl">
          <div class="flex flex-col gap-6">
            <div class="flex flex-col gap-2">
              <div class="flex items-center gap-2 mb-2">
                <button
                  type="button"
                  class="p-1 -ml-2 rounded-full hover:bg-surface-container-high transition-colors"
                  aria-label="Back"
                  @click="goTo('forgot')"
                >
                  <span class="material-symbols-outlined text-on-surface-variant">arrow_back</span>
                </button>
                <span class="font-label-sm text-primary uppercase tracking-widest">Security Check</span>
              </div>
              <h1 class="font-headline-lg text-on-surface">Recover Account</h1>
              <p class="font-body-lg text-on-surface-variant">
                We need to verify your identity to find your associated creator account.
              </p>
            </div>

            <div class="space-y-4">
              <div class="flex flex-col gap-2">
                <label class="font-label-md text-on-surface-variant ml-1">Security Question</label>
                <select
                  v-model="securityQuestion"
                  class="bg-surface-container-low border border-outline-variant rounded-lg p-4 font-body-lg text-on-surface focus:outline-none focus:border-primary-container transition-all cursor-pointer appearance-none"
                >
                  <option v-for="question in questions" :key="question" :value="question">{{ question }}</option>
                </select>
              </div>
              <div class="flex flex-col gap-2">
                <label class="font-label-md text-on-surface-variant ml-1">Your Answer</label>
                <input
                  v-model="securityAnswer"
                  type="text"
                  placeholder="Enter your answer"
                  class="bg-surface-container-low border border-outline-variant rounded-lg p-4 font-body-lg text-on-surface focus:outline-none focus:border-primary-container primary-glow transition-all"
                />
              </div>
              <div class="flex flex-col gap-2 mt-4">
                <label class="font-label-md text-on-surface-variant ml-1">Backup Email (Optional)</label>
                <input
                  v-model="backupEmail"
                  type="email"
                  placeholder="backup@example.com"
                  class="bg-surface-container-low border border-outline-variant rounded-lg p-4 font-body-lg text-on-surface focus:outline-none focus:border-primary-container primary-glow transition-all"
                />
              </div>
            </div>

            <button
              type="button"
              class="bg-[#FF0000] hover:bg-[#D00000] text-white font-headline-md py-4 rounded-lg transition-all transform active:scale-95 shadow-lg shadow-red-900/20"
              @click="handleRecover"
            >
              Verify &amp; Recover
            </button>

            <div class="bg-surface-container-highest p-4 rounded-lg flex gap-3 border border-outline-variant/30">
              <span class="material-symbols-outlined text-primary">info</span>
              <p class="font-label-sm text-on-surface-variant">
                If you can't access these recovery methods, contact our
                <a href="#" class="text-primary underline">creator support team</a> for manual verification.
              </p>
            </div>
          </div>
        </div>
      </div>
    </main>

    <AppFooter
      class="mt-auto"
      :links="['About', 'Press', 'Copyright', 'Contact us', 'Creators', 'Advertise', 'Terms', 'Privacy']"
    />
  </div>
</template>
