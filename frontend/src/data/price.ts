import Papa from 'papaparse'

export interface PricePoint {
  date: string
  [seriesName: string]: string | number
}

export interface PriceRowError {
  row: number
  reason: string
}

export interface PriceParseResult {
  data: PricePoint[]
  seriesNames: string[]
  totalRows: number
  failedRows: number
  errors: PriceRowError[]
  warnings: string[]
}

export interface PriceParseError {
  type: 'structure'
  message: string
}

export type PriceParseOutcome =
  | { success: true; result: PriceParseResult }
  | { success: false; error: PriceParseError }

type DateGranularity = 'day' | 'month' | 'quarter' | 'year'

interface ParsedDate {
  date: string
  granularity: DateGranularity
}

type DataRow = Record<string, unknown>

function parseDate(value: unknown): ParsedDate | null {
  if (typeof value !== 'string' && typeof value !== 'number') {
    return null
  }

  const input = String(value).trim()

  if (!input) return null

  let match: RegExpMatchArray | null

  match = input.match(/^(\d{4})[-/](\d{1,2})[-/](\d{1,2})$/)

  if (match) {
    const year = Number(match[1])
    const month = Number(match[2])
    const day = Number(match[3])

    if (!isValidDate(year, month, day)) return null

    return {
      date: formatDate(year, month, day),
      granularity: 'day',
    }
  }

  match = input.match(/^(\d{4})[-/](\d{1,2})$/)

  if (match) {
    const year = Number(match[1])
    const month = Number(match[2])

    if (!isValidDate(year, month, 1)) return null

    return {
      date: formatDate(year, month, 1),
      granularity: 'month',
    }
  }

  match = input.match(/^(\d{4})[- ]?Q([1-4])$/i)
    ?? input.match(/^Q([1-4])[- ](\d{4})$/i)

  if (match) {
    const year = Number(
      input.match(/^Q/i) ? match[2] : match[1],
    )

    const quarter = Number(
      input.match(/^Q/i) ? match[1] : match[2],
    )

    const month = (quarter - 1) * 3 + 1

    return {
      date: formatDate(year, month, 1),
      granularity: 'quarter',
    }
  }

  if (/^\d{4}$/.test(input)) {
    const year = Number(input)

    if (year < 1) return null

    return {
      date: formatDate(year, 1, 1),
      granularity: 'year',
    }
  }

  return null
}

function isValidDate(
  year: number,
  month: number,
  day: number,
): boolean {
  if (year < 1 || month < 1 || month > 12 || day < 1) {
    return false
  }

  const daysInMonth = new Date(
    Date.UTC(year, month, 0),
  ).getUTCDate()

  return day <= daysInMonth
}

function formatDate(
  year: number,
  month: number,
  day: number,
): string {
  return [
    String(year).padStart(4, '0'),
    String(month).padStart(2, '0'),
    String(day).padStart(2, '0'),
  ].join('-')
}

function parseNumber(value: unknown): number | null {
  if (typeof value === 'number') {
    return Number.isFinite(value) && value > 0
      ? value
      : null
  }

  if (typeof value !== 'string' || !value.trim()) {
    return null
  }

  const input = value.trim()

  if (!/^[+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?$/i.test(input)) {
    return null
  }

  const number = Number(input)

  return Number.isFinite(number) && number > 0
    ? number
    : null
}

export function parsePriceFile(
  content: string,
  format: 'csv' | 'json',
): PriceParseOutcome {
  let columns: string[]
  let rows: DataRow[]

  if (format === 'csv') {
    const parsed = Papa.parse<Record<string, string>>(
      content,
      {
        header: true,
        skipEmptyLines: 'greedy',
        transformHeader: (header) => header.trim(),
      },
    )

    if (parsed.errors.length > 0) {
      return {
        success: false,
        error: {
          type: 'structure',
          message: `CSV parsing failed: ${parsed.errors[0].message}`,
        },
      }
    }

    columns = parsed.meta.fields ?? []
    rows = parsed.data
  } else {
    let parsed: unknown

    try {
      parsed = JSON.parse(content)
    } catch {
      return {
        success: false,
        error: {
          type: 'structure',
          message: 'Invalid JSON format.',
        },
      }
    }

    if (!Array.isArray(parsed)) {
      return {
        success: false,
        error: {
          type: 'structure',
          message: 'JSON must contain an array of objects.',
        },
      }
    }

    if (!parsed.every(
      (row) =>
        typeof row === 'object' &&
        row !== null &&
        !Array.isArray(row),
    )) {
      return {
        success: false,
        error: {
          type: 'structure',
          message: 'Every JSON row must be an object.',
        },
      }
    }

    rows = parsed as DataRow[]

    columns = [
      ...new Set(rows.flatMap((row) => Object.keys(row))),
    ]
  }

  if (columns.length === 0) {
    return structureError('No columns found.')
  }

  if (new Set(columns).size !== columns.length) {
    return structureError('Duplicate column names found.')
  }

  if (rows.length === 0) {
    return structureError('No data rows found.')
  }

  const dateColumns = columns.filter((column) =>
    rows.some((row) => parseDate(row[column]) !== null),
  )

  if (dateColumns.length === 0) {
    return structureError('No recognizable date column found.')
  }

  if (dateColumns.length > 1) {
    return structureError('Multiple date columns found.')
  }

  const dateColumn = dateColumns[0]

  const parsedDates = rows
    .map((row) => parseDate(row[dateColumn]))
    .filter((date): date is ParsedDate => date !== null)

  const granularities = new Set(
    parsedDates.map((date) => date.granularity),
  )

  if (granularities.size > 1) {
    return structureError(
      'Mixed date granularities found. Use consistent date intervals.',
    )
  }

  const granularity = parsedDates[0].granularity

  if (granularity === 'year') {
    return structureError(
      'Annual data is not supported. Please provide at least monthly data.',
    )
  }

  const seriesNames = columns.filter(
    (column) => column !== dateColumn,
  )

  if (seriesNames.length === 0) {
    return structureError('No numerical data columns found.')
  }

  const data: PricePoint[] = []
  const errors: PriceRowError[] = []
  const seenDates = new Set<string>()

  rows.forEach((row, index) => {
    const rowNumber = format === 'csv'
      ? index + 2
      : index + 1

    const parsedDate = parseDate(row[dateColumn])

    if (!parsedDate) {
      errors.push({
        row: rowNumber,
        reason: 'Missing or invalid date.',
      })
      return
    }

    const point: PricePoint = {
      date: parsedDate.date,
    }

    for (const seriesName of seriesNames) {
      const value = parseNumber(row[seriesName])

      if (value === null) {
        errors.push({
          row: rowNumber,
          reason: `Invalid value in column "${seriesName}". Expected a number greater than zero.`,
        })
        return
      }

      point[seriesName] = value
    }

    if (seenDates.has(parsedDate.date)) {
      errors.push({
        row: rowNumber,
        reason: `Duplicate date: ${parsedDate.date}.`,
      })
      return
    }

    seenDates.add(parsedDate.date)
    data.push(point)
  })

  const totalRows = rows.length
  const failedRows = errors.length

  const warnings = failedRows > 0
    ? [
        `${failedRows} of ${totalRows} rows were skipped due to invalid data.`,
      ]
    : []

  return {
    success: true,
    result: {
      data,
      seriesNames,
      totalRows,
      failedRows,
      errors,
      warnings,
    },
  }
}

function structureError(message: string): PriceParseOutcome {
  return {
    success: false,
    error: {
      type: 'structure',
      message,
    },
  }
}
