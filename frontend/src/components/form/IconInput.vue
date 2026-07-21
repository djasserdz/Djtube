<script setup>
import { ref, computed } from 'vue'

const props = defineProps({
  modelValue: { type: String, default: '' },
  id: { type: String, required: true },
  label: { type: String, required: true },
  icon: { type: String, required: true },
  type: { type: String, default: 'text' },
  placeholder: { type: String, default: '' },
  uppercaseLabel: { type: Boolean, default: false },
  forgotLink: { type: Boolean, default: false }
})

defineEmits(['update:modelValue'])

const revealed = ref(false)
const isPassword = computed(() => props.type === 'password')
const inputType = computed(() => (isPassword.value && revealed.value ? 'text' : props.type))
</script>

<template>
  <div class="space-y-1.5">
    <div class="flex justify-between items-center px-1">
      <label
        :for="id"
        :class="[
          'text-on-surface-variant',
          uppercaseLabel ? 'font-label-md text-label-md uppercase tracking-wider' : 'font-label-md text-label-md/70'
        ]"
      >
        {{ label }}
      </label>
      <a v-if="forgotLink" href="#" class="font-label-md text-label-md text-primary hover:underline transition-all">
        Forgot?
      </a>
    </div>
    <div class="relative group">
      <span
        class="material-symbols-outlined absolute left-3 top-1/2 -translate-y-1/2 text-on-surface-variant group-focus-within:text-primary transition-colors text-[20px]"
      >
        {{ icon }}
      </span>
      <input
        :id="id"
        :type="inputType"
        :placeholder="placeholder"
        :value="modelValue"
        class="w-full bg-surface-container-low border border-outline-variant rounded-lg py-3 pl-10 text-on-surface placeholder:text-on-surface-variant/40 input-focus-ring transition-all"
        :class="isPassword ? 'pr-12' : 'pr-4'"
        @input="$emit('update:modelValue', $event.target.value)"
      />
      <button
        v-if="isPassword"
        type="button"
        class="absolute right-3 top-1/2 -translate-y-1/2 text-on-surface-variant hover:text-on-surface"
        @click="revealed = !revealed"
      >
        <span class="material-symbols-outlined">{{ revealed ? 'visibility_off' : 'visibility' }}</span>
      </button>
    </div>
  </div>
</template>
