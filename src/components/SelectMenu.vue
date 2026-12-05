<template>
  <div ref="root" class="relative" @keydown="onKeydown">
    <!-- الزرار: الاختيار الحالي (أو الـ placeholder) + سهم — بنفس شكل حقول فورم الحجز -->
    <button :id="id" ref="trigger" type="button"
      class="w-full h-14 pr-14 pl-5 flex items-center justify-between gap-3 text-right bg-medical-sky-light border-2 border-medical-sky rounded-2xl text-[14px] font-semibold text-medical-navy-deep focus:outline-none focus:border-medical-blue transition-colors cursor-pointer"
      :class="{ 'trigger-open': open }" :disabled="disabled" aria-haspopup="listbox" :aria-expanded="open"
      :aria-controls="listId" @click="toggle">
      <!-- أيقونة الحقل على اليمين -->
      <span v-if="$slots.icon" class="absolute inset-y-0 right-4 flex items-center pointer-events-none">
        <slot name="icon" />
      </span>
      <span class="truncate" :class="{ 'text-medical-navy/40': !selected }">{{ selected ? selected.label : placeholder
        }}</span>
      <svg class="h-4 w-4 shrink-0 text-medical-navy/50 transition-transform" :class="{ 'rotate-180': open }"
        fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.5" aria-hidden="true">
        <path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6" />
      </svg>
    </button>

    <!-- القائمة: الاختيار الحالي بلون الهوية وجنبه علامة صح (نفس دروب داون كفاءة) -->
    <ul v-if="open" :id="listId" ref="list" class="panel-pop" role="listbox"
      :aria-activedescendant="`${listId}-${activeIndex}`">
      <li v-for="(option, index) in options" :id="`${listId}-${index}`" :key="String(option.value)" role="option"
        :aria-selected="option.value === modelValue" class="option"
        :class="{ 'option-selected': option.value === modelValue, 'option-active': index === activeIndex }"
        @mousemove="activeIndex = index" @click="choose(option)">
        <span class="truncate">{{ option.label }}</span>
        <svg v-if="option.value === modelValue" class="h-4 w-4 shrink-0" fill="none" viewBox="0 0 24 24"
          stroke="currentColor" stroke-width="2.5" aria-hidden="true">
          <path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7" />
        </svg>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'

// قائمة منسدلة بديلة للـ <select> (منقولة من SelectMenu في كفاءة): options [{ value, label }]، والـ v-model هو الـ value
const props = defineProps({
  modelValue: { type: [String, Number, null], default: '' },
  options: { type: Array, default: () => [] },
  placeholder: { type: String, default: '' },
  id: { type: String, default: null },
  disabled: { type: Boolean, default: false }
})
const emit = defineEmits(['update:modelValue', 'change'])

const listId = `select-menu-${Math.random().toString(36).slice(2, 9)}`
const root = ref(null)
const trigger = ref(null)
const list = ref(null)
const open = ref(false)
const activeIndex = ref(0)

const selected = computed(() => props.options.find((option) => option.value === props.modelValue) || null)

const close = () => { open.value = false }
const show = async () => {
  if (props.disabled || !props.options.length) return
  open.value = true
  activeIndex.value = Math.max(props.options.indexOf(selected.value), 0)
  await nextTick()
  list.value?.children[activeIndex.value]?.scrollIntoView({ block: 'nearest' })
}
const toggle = () => (open.value ? close() : show())
const choose = (option) => {
  emit('update:modelValue', option.value)
  emit('change', option.value)
  close()
  trigger.value?.focus()
}

const move = (step) => {
  const count = props.options.length
  activeIndex.value = (activeIndex.value + step + count) % count
  list.value?.children[activeIndex.value]?.scrollIntoView({ block: 'nearest' })
}
const onKeydown = (event) => {
  if (!open.value) {
    if (['ArrowDown', 'ArrowUp'].includes(event.key)) { event.preventDefault(); show() }
    return
  }
  if (event.key === 'ArrowDown') { event.preventDefault(); move(1) }
  else if (event.key === 'ArrowUp') { event.preventDefault(); move(-1) }
  else if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); choose(props.options[activeIndex.value]) }
  else if (event.key === 'Escape') { event.stopPropagation(); close() }
  else if (event.key === 'Tab') close()
}

const onDocumentClick = (event) => {
  if (open.value && !root.value?.contains(event.target)) close()
}
onMounted(() => document.addEventListener('mousedown', onDocumentClick))
onBeforeUnmount(() => document.removeEventListener('mousedown', onDocumentClick))
</script>

<style scoped>
.trigger-open {
  border-color: #0E74C8;
  box-shadow: 0 0 0 3px rgb(14 116 200 / 12%);
}

.panel-pop {
  position: absolute;
  inset-inline: 0;
  top: calc(100% + 0.4rem);
  z-index: 30;
  max-height: 16rem;
  overflow-y: auto;
  border-radius: 1rem;
  border: 1px solid #E8F3FF;
  background-color: white;
  padding: 0.35rem 0;
  box-shadow: 0 10px 30px rgb(8 44 112 / 12%);
}

.option {
  display: flex;
  cursor: pointer;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 0.6rem 1rem;
  font-size: 0.875rem;
  font-weight: 600;
  color: rgb(11 61 145 / 75%);
}

.option-active {
  background-color: #F4F9FE;
  color: #082C70;
}

.option-selected {
  background-color: #E8F3FF;
  font-weight: 800;
  color: #082C70;
}
</style>
