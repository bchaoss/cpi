<template>
  <section class="category-selection">
    <h2>CPI Category</h2>

    <div class="cascader">
      <button class="cascader-trigger">
        <span>Select a category</span>
        <span>▾</span>
      </button>

      <div class="cascader-panel">
        <div class="cascader-column">
          <div class="option active">
            All Items <span>›</span>
          </div>
        </div>

        <div class="cascader-column">
          <div class="option active">
            Food <span>›</span>
          </div>
          <div class="option">Housing</div>
          <div class="option">Transportation</div>
          <div class="option">Medical Care</div>
        </div>

        <div class="cascader-column">
          <div class="option active">
            Food at home <span>›</span>
          </div>
          <div class="option">Food away from home</div>
          <div class="option">Cereals and bakery products</div>
          <div class="option">Meats, poultry, fish, and eggs</div>
          <div class="option">Fruits and vegetables</div>
        </div>

        <div class="cascader-column">
          <div class="option">Fresh fruits</div>
          <div class="option">Fresh vegetables</div>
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
  min-height: 220px;
  margin-top: 8px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  overflow: hidden;
}

.cascader-column {
  padding: 8px;
  border-right: 1px solid var(--color-border);
  overflow-wrap: anywhere;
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