<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref, watch, nextTick} from 'vue'
import * as echarts from 'echarts'
import type {
  CPIRow,
  SelectedCategory,
} from '../cpi-data'

import type { PriceParseResult } from '../data/price'

const props = defineProps<{
  cpiData: CPIRow[]
  selectedCategory: SelectedCategory | null
  priceData: PriceParseResult | null
}>()

const timeRange = ref('12')
const displayMode = ref<'combined' | 'side-by-side'>('side-by-side')

const combinedChart = ref<HTMLDivElement | null>(null)
const cpiChart = ref<HTMLDivElement | null>(null)
const priceChart = ref<HTMLDivElement | null>(null)

let combinedInstance: echarts.ECharts | null = null
let cpiInstance: echarts.ECharts | null = null
let priceInstance: echarts.ECharts | null = null

const sortedCategoryCPIRows = computed(() => {
  if (!props.selectedCategory) return []
  return props.cpiData
    .filter((row) => row.category_code === props.selectedCategory?.code)
    .sort((a, b) => a.month_date.localeCompare(b.month_date))
})

const filteredCPIData = computed(() => {
  const rows = sortedCategoryCPIRows.value
  let filtered = rows

  if (props.priceData) {
    const priceRows = filteredPriceData.value.flatMap((series) => series.prices)
    if (!priceRows.length) return []

    const firstDate = priceRows.reduce(
      (min, row) => row.date < min ? row.date : min,
      priceRows[0].date,
    )
    const lastDate = priceRows.reduce(
      (max, row) => row.date > max ? row.date : max,
      priceRows[0].date,
    )

    filtered = rows.filter(
      (row) => row.month_date >= firstDate && row.month_date <= lastDate,
    )
  } else {
    filtered = timeRange.value === 'all'
      ? rows
      : rows.slice(-Number(timeRange.value))
  }

  const baseCPI = filtered[0]?.cpi
  const scale = baseCPI > 0 ? 100 / baseCPI : 0

  return filtered.map((row) => ({
    ...row,
    cpi: baseCPI > 0 ? Number((row.cpi * scale).toFixed(2)) : null,
  }))
})

const sortedPriceRows = computed(() => {
  if (!props.priceData?.data) return []
  return [...props.priceData.data].sort((a, b) => a.date.localeCompare(b.date))
})

const filteredPriceData = computed(() => {
  if (!props.priceData) return []

  const rows = sortedPriceRows.value
  const filtered = timeRange.value === 'all'
    ? rows
    : rows.slice(-Number(timeRange.value))

  return props.priceData.seriesNames.map((name) => {
    const basePrice = Number(filtered[0]?.[name])
    const scale = basePrice > 0 ? 100 / basePrice : 0
    return {
      name,
      prices: filtered.map((row) => ({
        date: row.date,
        index: basePrice > 0 ? Number((Number(row[name]) * scale).toFixed(2)) : null,
      })),
    }
  })
})

const cpiChange = computed(() => {
  const rows = filteredCPIData.value
  if (rows.length < 2) return null

  const first = rows[0].cpi
  const last = rows[rows.length - 1].cpi

  if (first === 0) return null

  if (first === null || last === null || first === 0) return null
  return ((last / first) - 1) * 100
})

function createBaseChartOption(
  minDate: string,
  maxDate: string,
): echarts.EChartsOption {
  return {
    tooltip: {
      trigger: 'axis',
    },
    grid: {
      left: 55,
      right: 25,
      top: 45,
      bottom: 35,
    },
    xAxis: {
      type: 'time',
      min: minDate,
      max: maxDate,
    },
    yAxis: {
      type: 'value',
      scale: true,
    },
  }
}

function getChartDateRange() {
  const seriesList = filteredPriceData.value
  const priceDates = seriesList.flatMap(series =>
    series.prices.map(row => row.date)
  )

  if (priceDates.length) {
    priceDates.sort()
    return {
      minDate: priceDates[0],
      maxDate: priceDates[priceDates.length - 1],
    }
  }

  const rows = filteredCPIData.value
  return {
    minDate: rows[0]?.month_date,
    maxDate: rows[rows.length - 1]?.month_date,
  }
}

function drawCPIChart(instance: echarts.ECharts | null) {
  if (!instance) return

  const rows = filteredCPIData.value

  instance.setOption(
    {
      ...createBaseChartOption(
        getChartDateRange().minDate,
        getChartDateRange().maxDate
      ),
      series: [
        {
          name: 'CPI',
          type: 'line',
          data: rows.map((row) => [
            row.month_date,
            row.cpi,
          ]),
          showSymbol: false,
          smooth: false,
        },
      ],
    },
    true,
  )
}

function drawPriceChart(instance: echarts.ECharts | null) {
  if (!instance) return

  const seriesList = filteredPriceData.value

  if (!seriesList.length || !seriesList.some(series => series.prices.length)) {
    instance.clear()
    return
  }

  instance.setOption(
    {
      ...createBaseChartOption(
        getChartDateRange().minDate,
        getChartDateRange().maxDate
      ),
      legend: {
        top: 5,
        type: 'scroll',
      },
      series: seriesList.map((series) => ({
        name: series.name,
        type: 'line',
        data: series.prices.map((row) => [
          row.date,
          row.index,
        ]),
        showSymbol: false,
        smooth: false,
      })),
    },
    true,
  )
}

function disposeCharts() {
  combinedInstance?.dispose()
  cpiInstance?.dispose()
  priceInstance?.dispose()

  combinedInstance = null
  cpiInstance = null
  priceInstance = null
}

async function initCharts() {
  await nextTick()
  disposeCharts()

  if (displayMode.value === 'combined' && combinedChart.value) {
    combinedInstance = echarts.init(combinedChart.value)
  }

  if (displayMode.value === 'side-by-side') {
    if (cpiChart.value) {
      cpiInstance = echarts.init(cpiChart.value)
      drawCPIChart(cpiInstance)
    }

    if (priceChart.value) {
      priceInstance = echarts.init(priceChart.value)
      drawPriceChart(priceInstance)
    }
  }
}

function updateChart() {
  if (displayMode.value === 'side-by-side') {
    drawCPIChart(cpiInstance)
    drawPriceChart(priceInstance)
  }
}

function handleResize() {
  combinedInstance?.resize()
  cpiInstance?.resize()
  priceInstance?.resize()
}

watch(displayMode, initCharts)
watch([filteredCPIData, filteredPriceData], updateChart)

onMounted(() => {
  initCharts()
  window.addEventListener('resize', handleResize)
})

onBeforeUnmount(() => {
  window.removeEventListener('resize', handleResize)
  disposeCharts()
})
</script>


<template>
  <section class="panel">
    <h2>Pricing Comparison</h2>
    <p>Compare your price movements against the CPI benchmark.</p>

    <div class="filter-row">
      <div class="field">
        <label>Time range</label>
        <select v-model="timeRange">
          <option value="6">Last 6 months</option>
          <option value="12">Last 12 months</option>
          <option value="all">All available data</option>
        </select>
      </div>

      <div class="field">
        <label>Display mode</label>
        <div class="toggle">
          <button
            :class="{ active: displayMode === 'combined' }"
            @click="displayMode = 'combined'"
          >
            Combined
          </button>
          <button
            :class="{ active: displayMode === 'side-by-side' }"
            @click="displayMode = 'side-by-side'"
          >
            Side by side
          </button>
        </div>
      </div>
    </div>

    <div class="chart-box">
      <div class="chart-header">
        <strong>Price Index Over Time</strong>
        <span>Index (First period = 100)</span>
      </div>

      <div class="chart-container">
        <!-- <div class="chart-area"> -->
          <!-- Combined: one chart with two series -->
          <div
            v-if="displayMode === 'combined'"
            ref="combinedChart"
            class="combined-chart"
          ></div>

          <!-- Side by side: two independent charts -->
          <div
            v-else
            class="chart-grid"
          >
            <div class="chart-panel">
              <div class="chart-subheader">
                <strong>CPI Benchmark</strong>
              </div>
              <div ref="cpiChart" class="cpi-chart"></div>
            </div>

            <div class="chart-panel">
              <div class="chart-subheader">
                <strong>Price</strong>
              </div>
              <div class="price-chart-container">
                <div ref="priceChart" class="price-chart"></div>
                <p v-if="!priceData?.data.length" class="empty-state">
                  Upload price data to view your price trends.
                </p>
              </div>
            </div>
          </div>
        </div>
      <!-- </div> -->
    </div>

    <div class="kpi-row">
      <div class="kpi-box">
        <span>Our Price Change</span>
        <strong>+xx.x%</strong>
      </div>
      <div class="kpi-box">
        <span>CPI Change</span>
        <strong>
          {{ cpiChange === null ? '—' : `${cpiChange.toFixed(1)}%` }}
        </strong>
      </div>
      <div class="kpi-box">
        <span>Difference</span>
        <strong>+x.x pp</strong>
      </div>
    </div>
  </section>
</template>


<style scoped>
.panel {
  width: 100%;
  padding: 32px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
}

.panel h2 {
  margin: 0 0 8px;
  font-size: 20px;
}

.panel > p {
  margin: 0 0 0px;
  color: var(--color-text-secondary);
  font-size: 14px;
}

.filter-row {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 24px;
  margin-bottom: 28px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.field label {
  font-size: 13px;
  font-weight: 500;
  color: var(--color-text-secondary);
}

.field select {
  min-width: 205px;
  padding: 10px 12px;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  background: var(--color-surface);
  color: var(--color-text);
}

.toggle {
  display: flex;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  overflow: hidden;
  white-space: nowrap;
}

.toggle button {
  min-width: 112px;
  padding: 10px 16px;
  border: none;
  background: var(--color-surface);
  color: var(--color-text-secondary);
  font-size: 13px;
  cursor: pointer;
}

.toggle button + button {
  border-left: 1px solid var(--color-border);
}

.toggle button.active {
  background: #e8eef1;
  color: var(--color-text);
}

.chart-box {
  padding: 24px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 16px;
  margin-bottom: 24px;
}

.chart-header strong {
  font-size: 16px;
}

.chart-header span {
  color: var(--color-text-secondary);
  font-size: 12px;
}

.chart-container {
  display: flex;
  width: 100%;
  height: 320px;
  gap: 12px;
}

.chart-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  width: 100%;
  height: 100%;
  gap: 12px;
}

.chart-panel {
  min-width: 0;
  height: 100%;
}

.cpi-chart,
.price-chart,
.combined-chart {
  width: 100%;
  height: 280px;
}

.price-chart-container {
  position: relative;
}

.empty-state {
  position: absolute;
  inset: 0;
  display: grid;
  place-items: center;
  color: var(--color-text-secondary);
  font-size: 16px;
  text-align: center;
}

.kpi-row {
  display: flex;
  margin-top: 24px;
  padding: 18px 0;
  border-top: 1px solid var(--color-border);
  border-bottom: 1px solid var(--color-border);
}

.kpi-box {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 4px;
  padding: 0 24px;
  border: none;
  border-radius: 0;
  background: transparent;
}

.kpi-box:first-child {
  padding-left: 0;
}

.kpi-box + .kpi-box {
  border-left: 1px solid var(--color-border);
}

.kpi-box span {
  color: var(--color-text-secondary);
  font-size: 12px;
}

.kpi-box strong {
  font-size: 20px;
  font-weight: 600;
}

@media (max-width: 768px) {
  .filter-row {
    flex-wrap: wrap;
    gap: 20px;
  }

  .chart-box {
    padding: 16px;
  }

  .chart-grid {
    grid-template-columns: 1fr;
  }

  .kpi-box {
    padding: 0 12px;
  }
}

@media (max-width: 480px) {
  .chart-header {
    flex-direction: column;
    gap: 4px;
  }

  .kpi-box {
    padding: 0 8px;
  }

  .kpi-box span {
    font-size: 11px;
  }

  .kpi-box strong {
    font-size: 15px;
  }
}
</style>