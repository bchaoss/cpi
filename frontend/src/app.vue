<script setup lang="ts">
import CategorySelection from './components/category-selection.vue'
import PriceUpload from './components/price-upload.vue'
import PricingComparison from './components/pricing-comparison.vue'
</script>

<template>
  <main class="dashboard">
    <header>
      <h1>CPI Price Benchmark</h1>
      <p>Compare your product price trends against the CPI benchmark.</p>
    </header>

    <div class="input-grid">
      <CategorySelection />
      <PriceUpload />
    </div>

    <PricingComparison />
  </main>
</template>

<style>
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background: #fafafa;
  color: #292929;
  font-family: Arial, sans-serif;
}

.dashboard {
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 32px;
}

.input-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
  margin: 32px 0;
}

.panel {
  background: white;
  border: 1px solid #e5e5e5;
  border-radius: 8px;
  padding: 24px;
  margin-bottom: 24px;
}

.field {
  margin: 20px 0;
}

.field label {
  display: block;
  font-size: 13px;
  margin-bottom: 8px;
  font-weight: 600;
}

input, select {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 5px;
  background: white;
}

.selection-box,
.selected-box,
.info-box,
.preview-box,
.upload-status,
.upload-box,
.kpi-box,
.chart-box,
.exploration-chart {
  border: 1px solid #e5e5e5;
  border-radius: 5px;
  padding: 16px;
}

.selection-box {
  display: grid;
  gap: 8px;
}

.selection-box span {
  padding: 9px;
  background: #f7f7f7;
}

.selected-box span {
  display: block;
  color: #777;
  font-size: 12px;
  margin-top: 8px;
}

.upload-box {
  text-align: center;
  border-style: dashed;
  padding: 28px;
}

button {
  padding: 9px 16px;
  border: 1px solid #ddd;
  border-radius: 5px;
  background: white;
  cursor: pointer;
}

.filter-row,
.kpi-row,
.exploration-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}

.kpi-row {
  margin: 24px 0;
}

.kpi-box span,
.kpi-box strong {
  display: block;
}

.kpi-box strong {
  font-size: 24px;
  margin-top: 12px;
}

.toggle {
  display: flex;
}

.toggle button {
  flex: 1;
}

.toggle .active {
  background: #292929;
  color: white;
}

.chart-box {
  margin-top: 24px;
  padding: 24px;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 24px;
}

.chart-placeholder {
  min-height: 280px;
  background: #fafafa;
  border: 1px dashed #ccc;
  display: grid;
  place-items: center;
  color: #888;
}

.chart-legend {
  display: flex;
  gap: 24px;
  justify-content: center;
  padding: 20px;
  font-size: 13px;
}

.exploration-grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.exploration-chart .chart-placeholder {
  margin-top: 16px;
  min-height: 240px;
}

@media (max-width: 700px) {
  .input-grid,
  .exploration-grid {
    grid-template-columns: 1fr;
  }

  .filter-row,
  .kpi-row {
    grid-template-columns: 1fr;
  }
}
</style>