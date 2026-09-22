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

      <div v-if="errorMessage || warnings.length || rowErrors.length">
        <p v-if="errorMessage" class="error-message">
          {{ errorMessage }}
        </p>

        <p v-else-if="rowErrors.length" class="error-message">
          {{ warnings[0] }}
          <button
            type="button"
            class="details-button"
            @click.stop="showDetails = true"
          >
            See details
          </button>
        </p>
      </div>
    </div>

    <div v-if="showDetails" class="feedback-overlay" @click.self="showDetails = false">
      <div class="feedback-modal">
        <button
          type="button"
          class="modal-close"
          aria-label="Close"
          @click="showDetails = false"
        >
          ×
        </button>

        <p class="modal-message">{{ warnings[0] }}</p>

        <div class="parse-table-wrap">
          <table>
            <thead>
              <tr>
                <th>Row</th>
                <th>Column</th>
                <th>Issue</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="error in rowErrors" :key="error.row">
                <td>{{ error.row }}</td>
                <td>{{ getErrorColumn(error.reason) }}</td>
                <td>{{ getErrorIssue(error.reason) }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { parsePriceFile } from '../data/price'
import type { PriceParseResult, PriceRowError } from '../data/price'
import Papa from 'papaparse'

const emit = defineEmits<{
  'data-parsed': [result: PriceParseResult]
}>()

const warnings = ref<string[]>([])
const rowErrors = ref<PriceRowError[]>([])
const showDetails = ref(false)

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

function parseContent(content: string, format: 'csv' | 'json') {
  showDetails.value = false
  const outcome = parsePriceFile(content, format)

  warnings.value = []
  rowErrors.value = []

  if (!outcome.success) {
    errorMessage.value = outcome.error.message
    return
  }

  if (outcome.result.data.length === 0) {
    errorMessage.value = 'No valid data found.'
    return
  }

  errorMessage.value = ''
  warnings.value = outcome.result.warnings
  rowErrors.value = outcome.result.errors

  emit('data-parsed', outcome.result)
}

function getErrorColumn(reason: string) {
  const match = reason.match(/column "([^"]+)"/i)

  if (match) return match[1]
  if (reason.toLowerCase().includes('date')) return 'Date'

  return '—'
}

function getErrorIssue(reason: string) {
  if (reason.includes('Duplicate date')) return 'Duplicate date'
  if (reason.includes('Missing or invalid date')) return 'Invalid date'
  if (reason.includes('Invalid value')) return 'Invalid value'

  return reason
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

    const format = file.name.toLowerCase().endsWith('.json')
      ? 'json'
      : 'csv'

    parseContent(content, format)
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
}

function handleInput() {
  if (!pasteArea.value) return

  const content = pasteArea.value.value

  inputContent.value = content
  errorMessage.value = ''

  fileRequestId++

  if (!content.trim()) return

  const trimmedContent = content.trimStart()
  const format = trimmedContent.startsWith('{')
    || trimmedContent.startsWith('[')
    ? 'json'
    : 'csv'

  parseContent(content, format)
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

.error-message:has(.details-button) {
  color: #856404;
}

.details-button {
  display: inline;
  margin-left: 4px;
  padding: 0;
  border: none;
  background: none;
  color: inherit;
  font: inherit;
  text-decoration: underline;
  cursor: pointer;
}

.feedback-overlay {
  position: fixed;
  inset: 0;
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
  background: rgb(0 0 0 / 35%);
}

.feedback-modal {
  position: relative;
  width: min(680px, 100%);
  max-height: 80vh;
  overflow-y: auto;
  padding: 28px;
  background: #fff;
  border-radius: 6px;
  box-shadow: 0 8px 30px rgb(0 0 0 / 12%);
}

.modal-close {
  position: absolute;
  top: 12px;
  right: 16px;
  border: none;
  background: none;
  color: #777;
  font-size: 24px;
  cursor: pointer;
}

.modal-message {
  margin: 0 30px 20px 0;
  color: #856404;
  font-size: 13px;
  line-height: 1.6;
}

.parse-table-wrap {
  overflow-x: auto;
}

.parse-table-wrap table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-size: 13px;
}

.parse-table-wrap th,
.parse-table-wrap td {
  padding: 10px 12px;
  border-bottom: 1px solid #eee;
}

.parse-table-wrap th {
  color: #888;
  font-weight: 500;
}

.parse-table-wrap td {
  color: #555;
}

.parse-table-wrap th:first-child,
.parse-table-wrap td:first-child {
  width: 60px;
}

.parse-table-wrap th:nth-child(2),
.parse-table-wrap td:nth-child(2) {
  width: 120px;
}
</style>