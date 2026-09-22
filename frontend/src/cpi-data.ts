export interface CategoryRow {
  category1_code: string
  category1_name: string
  category2_code: string | null
  category2_name: string | null
  category3_code: string | null
  category3_name: string | null
  category4_code: string | null
  category4_name: string | null
  category_code: string
}

export interface CPIRow {
  month_date: string
  category_code: string
  cpi: number
  relative_importance: number
}

export interface SelectedCategory {
  code: string
  name: string
  level: 1 | 2 | 3 | 4
}

function getRows<T>(json: unknown): T[] {
  if (Array.isArray(json)) return json as T[]

  if (
    json !== null &&
    typeof json === 'object' &&
    'data' in json &&
    Array.isArray((json as { data: unknown }).data)
  ) {
    return (json as { data: T[] }).data
  }

  throw new Error('Invalid JSON data format: expected an array.')
}

async function loadJson<T>(path: string): Promise<T[]> {
  const response = await fetch(path)

  if (!response.ok) {
    throw new Error(`Failed to load ${path}: ${response.status}`)
  }

  return getRows<T>(await response.json())
}

export async function loadCPIData() {
  const [categories, cpi] = await Promise.all([
    loadJson<CategoryRow>('/data/item_structure.json'),
    loadJson<CPIRow>('/data/cpi.json'),
  ])

  return { categories, cpi }
}