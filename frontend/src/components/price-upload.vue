<template>
  <section class="price-upload">
    <div class="upload-header">
      <h2>Your Price Data</h2>
      <button
        type="button"
        class="browse-button"
        @click="openFilePicker"
      >
        Browse files
      </button>

      <input
        ref="fileInput"
        type="file"
        accept=".csv,.json"
        hidden
        @change="handleFile"
      />
    </div>

    <div
      class="upload-box"
      :class="{ 'is-dragging': isDragging, 'has-content': hasContent }"
      @click="focusPasteArea"
      @dragenter.prevent="isDragging = true"
      @dragover.prevent="isDragging = true"
      @dragleave.prevent="handleDragLeave"
      @drop.prevent="handleDrop"
    >
      <textarea
        ref="pasteArea"
        class="paste-area"
        :placeholder="isFocused ? placeholder : ''"
        spellcheck="false"
        wrap="off"
        @focus="isFocused = true"
        @blur="isFocused = false"
        @input="handleInput"
        @paste="handlePaste"
      ></textarea>

      <div
        v-if="!hasContent && !isDragging && !isFocused"
        class="upload-hint"
      >
        <div class="upload-icon">↑</div>
        <p>Drop files here or click to paste</p>
        <span>CSV or JSON</span>
      </div>

      <p v-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </p>
    </div>
  </section>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'

const emit = defineEmits<{
  'data-input': [
    input:
      | { type: 'file'; file: File }
      | { type: 'paste'; content: string }
  ]
}>()

const fileInput = ref<HTMLInputElement | null>(null)
const pasteArea = ref<HTMLTextAreaElement | null>(null)

const isDragging = ref(false)
const isFocused = ref(false)
const errorMessage = ref('')
const inputContent = ref('')

const hasContent = computed(() => !!inputContent.value.trim())

const placeholder = 'Paste your CSV or JSON data here...'

let fileRequestId = 0

function openFilePicker() {
  fileInput.value?.click()
}

function isSupportedFile(file: File) {
  return /\.(csv|json)$/i.test(file.name)
}

function updateContent(content: string) {
  inputContent.value = content

  if (pasteArea.value) {
    pasteArea.value.value = content
  }
}

async function processFile(file: File) {
  const requestId = ++fileRequestId

  errorMessage.value = ''

  if (!isSupportedFile(file)) {
    errorMessage.value = 'Unsupported file format. Please use CSV or JSON.'
    return
  }

  try {
    const content = await file.text()

    if (requestId !== fileRequestId) return

    updateContent(content)

    emit('data-input', {
      type: 'file',
      file,
    })
  } catch {
    if (requestId !== fileRequestId) return

    errorMessage.value = 'Unable to read file. Please try again.'
  }
}

function handleFile(event: Event) {
  const input = event.target as HTMLInputElement
  const file = input.files?.[0]

  if (file) {
    processFile(file)
  }

  input.value = ''
}

function handleDrop(event: DragEvent) {
  isDragging.value = false

  const files = event.dataTransfer?.files

  if (!files?.length) {
    errorMessage.value = 'Please drop a CSV or JSON file.'
    return
  }

  if (files.length > 1) {
    errorMessage.value = 'Please upload one file at a time.'
    return
  }

  processFile(files[0])
}

function focusPasteArea() {
  pasteArea.value?.focus()
}

function handlePaste() {
  errorMessage.value = ''
  // Allow the textarea to handle paste natively.
  // handleInput will emit the updated content.
}

function handleInput() {
  if (!pasteArea.value) return

  const content = pasteArea.value.value

  inputContent.value = content
  errorMessage.value = ''

  // Invalidate any pending file read.
  fileRequestId++

  emit('data-input', {
    type: 'paste',
    content,
  })
}

function handleDragLeave(event: DragEvent) {
  const relatedTarget = event.relatedTarget as Node | null
  const currentTarget = event.currentTarget as Node

  if (!relatedTarget || !currentTarget.contains(relatedTarget)) {
    isDragging.value = false
  }
}
</script>

<style scoped>
.price-upload {
  width: 100%;
}

.upload-header {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 16px;
}

.upload-header h2 {
  font-size: 18px;
  margin: 0;
}

.browse-button {
  padding: 6px 12px;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  background: var(--color-surface);
  color: var(--color-text);
  font-size: 12px;
  cursor: pointer;
}

.upload-box {
  position: relative;
  min-height: 220px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
  text-align: center;
  background: var(--color-surface);
  border: 2px dashed var(--color-border);
  border-radius: var(--radius-md);
  box-sizing: border-box;
  overflow: hidden;
  transition: border-color 0.2s;
}

.upload-box.is-dragging {
  border-color: var(--color-text-secondary);
  background: var(--color-background);
}

.upload-hint {
  z-index: 0;
  pointer-events: none;
}

.upload-icon {
  font-size: 28px;
  color: var(--color-text-secondary);
}

.upload-hint p {
  margin: 10px 0;
  font-size: 14px;
}

.upload-hint span {
  color: var(--color-text-secondary);
  font-size: 12px;
}

.paste-area {
  position: absolute;
  inset: 24px;
  z-index: 1;
  width: auto;
  height: auto;
  padding: 0;
  border: none;
  outline: none;
  resize: none;
  overflow: auto;
  background: transparent;
  white-space: pre;
  text-align: left;
  font-family: monospace;
  font-size: 12px;
  line-height: normal;
  color: var(--color-text);
  box-sizing: border-box;
  cursor: text;
}

.paste-area::placeholder {
  color: var(--color-text-secondary);
  opacity: 1;
}

.error-message {
  position: absolute;
  bottom: 8px;
  left: 12px;
  z-index: 2;
  margin: 0;
  color: var(--color-danger, #c44);
  font-size: 12px;
  pointer-events: none;
}
</style>