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
        <div class="chart-y-axis">
          <span>125</span>
          <span>115</span>
          <span>105</span>
          <span>95</span>
        </div>
        <div class="chart-area">
          <div class="chart-grid">
            <span>125</span>
            <span>115</span>
            <span>105</span>
            <span>95</span>
          </div>
          <div class="chart-label">[ CPI Benchmark Line + Your Price Line ]</div>
          <div class="chart-x-axis">
            <span>2021</span>
            <span>2022</span>
            <span>2023</span>
            <span>2024</span>
            <span>2025</span>
          </div>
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