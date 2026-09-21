<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import type {
  CategoryRow,
  SelectedCategory,
} from '../cpi-data'

const props = defineProps<{
  categories: CategoryRow[]
}>()

const emit = defineEmits<{
  select: [category: SelectedCategory]
}>()

interface Option {
  code: string
  name: string
  level: 1 | 2 | 3 | 4
}

const selectedPath = ref<Option[]>([])

watch(
  () => props.categories.length,
  () => {
    if (selectedPath.value.length || !props.categories.length) return

    const row = props.categories[0]

    selectedPath.value = [{
      code: row.category1_code,
      name: row.category1_name,
      level: 1,
    }]

    emit('select', {
      code: row.category1_code,
      name: row.category1_name,
      level: 1,
    })
  },
  { immediate: true },
)

const columns = computed(() => {
  const fields = [
    { code: 'category1_code', name: 'category1_name' },
    { code: 'category2_code', name: 'category2_name' },
    { code: 'category3_code', name: 'category3_name' },
    { code: 'category4_code', name: 'category4_name' },
  ] as const

  return fields.map((field, index) => {
    const matchingRows = props.categories.filter((row) => {
      return selectedPath.value
        .slice(0, index)
        .every((selected, parentIndex) => {
          const parentField = fields[parentIndex]
          return row[parentField.code] === selected.code
        })
    })

    const options = new Map<string, Option>()

    matchingRows.forEach((row) => {
      const code = row[field.code]
      const name = row[field.name]

      if (code && name && !options.has(code)) {
        options.set(code, {
          code,
          name,
          level: (index + 1) as Option['level'],
        })
      }
    })

    return [...options.values()]
  })
})

const hasUserSelected = ref(false)

const selectedName = computed(() => {
  if (!hasUserSelected.value) return ''
  return selectedPath.value.map((item) => item.name).join(' / ')
})

function selectOption(option: Option, index: number) {
  hasUserSelected.value = true
  const row = props.categories.find((row) => {
    const field = `category${index + 1}_code` as
      | 'category1_code'
      | 'category2_code'
      | 'category3_code'
      | 'category4_code'

    return row[field] === option.code
  })

  if (!row) return

  const fields = [
    { code: 'category1_code', name: 'category1_name' },
    { code: 'category2_code', name: 'category2_name' },
    { code: 'category3_code', name: 'category3_name' },
    { code: 'category4_code', name: 'category4_name' },
  ] as const

  selectedPath.value = fields
    .slice(0, index + 1)
    .flatMap((field, i) => {
      const code = row[field.code]
      const name = row[field.name]

      if (!code || !name) return []

      return [{
        code,
        name,
        level: (i + 1) as Option['level'],
      }]
    })

  emit('select', {
    code: option.code,
    name: option.name,
    level: option.level,
  })
}
</script>

<template>
  <section class="category-selection">
    <h2>CPI Category</h2>

    <div class="cascader">
      <button class="cascader-trigger">
        <span>{{ selectedName || 'Select a category' }}</span>
        <span>▾</span>
      </button>

      <div class="cascader-panel">
        <div
          v-for="(options, index) in columns"
          :key="index"
          class="cascader-column"
        >
          <div
            v-for="option in options"
            :key="option.code"
            class="option"
            :class="{
              active: selectedPath[index]?.code === option.code,
            }"
            @click="selectOption(option, index)"
          >
            {{ option.name }}
            <span v-if="index < 3">›</span>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.category-selection {
  width: 100%;
}

.category-selection h2 {
  font-size: 18px;
  margin: 0 0 16px;
}

.cascader {
  width: 100%;
  position: relative;
}

.cascader-trigger {
  width: 100%;
  display: flex;
  justify-content: space-between;
  padding: 12px 14px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text-secondary);
  font-size: 14px;
  cursor: pointer;
}

.cascader-panel {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  height: 165px;
  margin-top: 4px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  overflow: hidden;
  position: absolute;
  top: calc(100% + 4px);
  left: 0;
  right: 0;
  z-index: 1;
  transition: height 0.2s ease;
}

.cascader:hover .cascader-panel {
  height: 405px;
  z-index: 10;
}

.cascader-column {
  padding: 8px;
  border-right: 1px solid var(--color-border);
  overflow-wrap: anywhere;
  overflow-y: hidden;
  scrollbar-width: none;
}

.cascader-column:nth-child(n + 3) {
  overflow-y: hidden;
}

.cascader:hover .cascader-column:nth-child(n + 3) {
  overflow-y: auto;
}

.cascader-column::-webkit-scrollbar {
  display: none;
}

.cascader-column:last-child {
  border-right: none;
}

.option {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 8px;
  font-size: 13px;
  cursor: pointer;
}

.option.active,
.option:hover {
  background: #f0f3f4;
  color: var(--color-text);
}
</style>