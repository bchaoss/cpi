<template>
  <section class="price-upload">
    <h2>Your Price Data</h2>

    <div class="upload-box">
      <div class="upload-icon">↑</div>
      <p>Upload or paste your price data</p>
      <span>CSV or JSON</span>
      <button>Browse files</button>
    </div>
  </section>
</template>

<style scoped>
.price-upload {
  width: 100%;
}

.price-upload h2 {
  font-size: 18px;
  margin: 0 0 16px;
}

.upload-box {
  min-height: 220px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 24px;
  text-align: center;
  background: var(--color-surface);
  border: 2px dashed var(--color-border);
  border-radius: var(--radius-md);
}

.upload-icon {
  font-size: 28px;
  color: var(--color-text-secondary);
}

.upload-box p {
  margin: 0;
  font-size: 14px;
}

.upload-box span {
  color: var(--color-text-secondary);
  font-size: 12px;
}

.price-upload button {
  padding: 8px 18px;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  background: var(--color-surface);
  color: var(--color-text);
  cursor: pointer;
}
</style>