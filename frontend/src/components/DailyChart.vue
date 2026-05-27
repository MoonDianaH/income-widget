<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{
  completedDays: number
  totalWorkDays: number
  todayProgressPct: number
}>()

interface Bar {
  label: string
  pct: number
  state: 'completed' | 'today' | 'future'
}

const bars = computed<Bar[]>(() => {
  const result: Bar[] = []
  for (let i = 1; i <= props.totalWorkDays; i++) {
    if (i < props.completedDays) {
      result.push({ label: `D${i}`, pct: 100, state: 'completed' })
    } else if (i === props.completedDays) {
      result.push({ label: `D${i}`, pct: props.todayProgressPct, state: 'today' })
    } else {
      result.push({ label: `D${i}`, pct: 4, state: 'future' })
    }
  }
  return result
})
</script>

<template>
  <div class="daily-chart">
    <div class="chart-title">本月每日收入</div>
    <div class="chart-bars">
      <div
        v-for="(bar, idx) in bars"
        :key="idx"
        class="bar-wrapper"
        :title="bar.label"
      >
        <div
          :class="['bar', `bar-${bar.state}`]"
          :style="{ height: bar.pct + '%' }"
        />
      </div>
    </div>
    <div class="chart-legend">
      <span class="legend-item"><span class="dot dot-completed" /> 已完成</span>
      <span class="legend-item"><span class="dot dot-today" /> 今天</span>
      <span class="legend-item"><span class="dot dot-future" /> 未完成</span>
    </div>
  </div>
</template>

<style scoped>
.daily-chart {
  background: var(--surface);
  border-radius: var(--radius-md);
  padding: 16px;
}

.chart-title {
  font-size: 12px;
  color: var(--text-secondary);
  margin-bottom: 12px;
}

.chart-bars {
  display: flex;
  align-items: flex-end;
  gap: 3px;
  height: 80px;
}

.bar-wrapper {
  flex: 1;
  display: flex;
  align-items: flex-end;
  height: 100%;
}

.bar {
  width: 100%;
  border-radius: 2px 2px 0 0;
  transition: height 0.5s ease;
}

.bar-completed {
  background: var(--card-today-border);
  opacity: 0.4;
}

.bar-today {
  background: #FF9800;
}

.bar-future {
  background: var(--bar-bg);
  opacity: 0.5;
}

.chart-legend {
  display: flex;
  gap: 16px;
  margin-top: 10px;
  justify-content: center;
}

.legend-item {
  font-size: 11px;
  color: var(--text-muted);
  display: flex;
  align-items: center;
  gap: 4px;
}

.dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}

.dot-completed {
  background: var(--card-today-border);
  opacity: 0.4;
}

.dot-today {
  background: #FF9800;
}

.dot-future {
  background: var(--bar-bg);
  opacity: 0.5;
}
</style>
