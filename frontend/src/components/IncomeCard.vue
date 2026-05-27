<script setup lang="ts">
defineProps<{
  type: 'today' | 'month'
  value: number
  progress: number
  label: string
}>()

const formatCurrency = (v: number): string => {
  return '¥ ' + v.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
}
</script>

<template>
  <div :class="['income-card', `card-${type}`]">
    <div class="card-accent" />
    <div class="card-body">
      <span class="card-label">{{ label }}</span>
      <span class="card-value">{{ formatCurrency(value) }}</span>
      <div class="progress-bar">
        <div class="progress-fill" :style="{ width: Math.min(progress, 100) + '%' }" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.income-card {
  display: flex;
  border-radius: var(--radius-md);
  overflow: hidden;
  transition: background var(--transition);
}

.card-today {
  background: var(--card-today-bg);
}

.card-month {
  background: var(--card-month-bg);
}

.card-accent {
  width: 3px;
  flex-shrink: 0;
}

.card-today .card-accent {
  background: var(--card-today-border);
}

.card-month .card-accent {
  background: var(--card-month-border);
}

.card-body {
  padding: 12px 14px;
  flex: 1;
  min-width: 0;
}

.card-label {
  display: block;
  font-size: 11px;
  margin-bottom: 2px;
}

.card-today .card-label {
  color: var(--card-today-label);
}

.card-month .card-label {
  color: var(--card-month-label);
}

.card-value {
  display: block;
  font-family: var(--font-mono);
  font-size: 22px;
  font-weight: bold;
  margin-bottom: 8px;
}

.card-today .card-value {
  color: var(--card-today-fg);
}

.card-month .card-value {
  color: var(--card-month-fg);
}

.progress-bar {
  height: 4px;
  background: var(--bar-bg);
  border-radius: 2px;
  overflow: hidden;
}

.card-today .progress-fill {
  height: 100%;
  background: var(--card-today-border);
  border-radius: 2px;
  transition: width 0.5s ease;
}

.card-month .progress-fill {
  height: 100%;
  background: var(--card-month-border);
  border-radius: 2px;
  transition: width 0.5s ease;
}
</style>
