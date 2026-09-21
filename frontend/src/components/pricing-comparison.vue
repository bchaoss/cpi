<template>
  <section class="panel">
    <h2>Pricing Comparison</h2>
    <p>Compare your price movements against the CPI benchmark.</p>

    <div class="filter-row">
      <div class="field">
        <label>Time range</label>
        <select>
          <option>Last 6 months</option>
          <option>Last 12 months</option>
          <option>All available data</option>
        </select>
      </div>

      <div class="field">
        <label>Display mode</label>
        <div class="toggle">
          <button class="active">Combined</button>
          <button>Side by side</button>
        </div>
      </div>
    </div>

    <div class="chart-box">
      <div class="chart-header">
        <strong>Price Index Over Time</strong>
        <span>Index (First period = 100)</span>
      </div>

      <div class="chart-placeholder">
        <div class="chart-area">
          <div class="chart-label">[ CPI Benchmark Line + Your Price Line ]</div>
        </div>
      </div>
    </div>

    <div class="kpi-row">
      <div class="kpi-box">
        <span>Our Price Change</span>
        <strong>+18.5%</strong>
      </div>
      <div class="kpi-box">
        <span>CPI Change</span>
        <strong>+12.3%</strong>
      </div>
      <div class="kpi-box">
        <span>Difference</span>
        <strong>+6.2 pp</strong>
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

.chart-placeholder {
  display: flex;
  height: 320px;
  gap: 12px;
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