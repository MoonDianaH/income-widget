<script setup lang="ts">
import { ref, computed } from 'vue'
import IncomeCard from './IncomeCard.vue'
import DailyChart from './DailyChart.vue'
import SettingsPanel from './SettingsPanel.vue'
import ThemeToggle from './ThemeToggle.vue'
import { formatRemaining } from '../composables/useIncome'
import type { Summary, AppConfig } from '../composables/useIncome'

const props = defineProps<{ summary: Summary; config: AppConfig }>()
const emit = defineEmits<{ collapse: []; saveConfig: [cfg: AppConfig] }>()

const showSettings = ref(false)

const now = computed(() => {
  const d = new Date()
  return `${d.getFullYear()}年${d.getMonth() + 1}月${d.getDate()}日 ${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`
})

const completedDays = computed(() => {
  if (props.summary.month_progress_pct === 0) return 0
  const total = props.summary.effective_work_days
  return Math.max(1, Math.round((props.summary.month_progress_pct / 100) * total))
})
</script>

<template>
  <div class="dashboard">
    <header class="dash-header">
      <div>
        <h1>💰 收入计算器</h1>
        <span class="dash-date">{{ now }}</span>
      </div>
      <div class="header-actions">
        <ThemeToggle />
        <button class="icon-btn" @click="showSettings = true" title="设置">⚙ 设置</button>
        <button class="icon-btn" @click="emit('collapse')" title="紧凑模式">⊟</button>
      </div>
    </header>
    <div class="card-grid">
      <IncomeCard type="today" :value="summary.today_earned" :progress="summary.today_progress_pct" label="今日已赚" />
      <IncomeCard type="month" :value="summary.month_earned" :progress="summary.month_progress_pct" :label="summary.month_label" />
    </div>
    <div class="info-row">
      <div class="info-item">
        <span class="info-label">日薪</span>
        <span class="info-value">¥{{ summary.daily_rate.toFixed(2) }}</span>
      </div>
      <div class="info-item">
        <span class="info-label">时薪</span>
        <span class="info-value">¥{{ summary.hourly_rate.toFixed(2) }}</span>
      </div>
      <div class="info-item">
        <span class="info-label">发薪日</span>
        <span class="info-value">{{ summary.payday_label }}</span>
      </div>
      <div class="info-item">
        <span class="info-label">有效工作日</span>
        <span class="info-value">{{ summary.effective_work_days }} / {{ summary.work_days }} 天</span>
      </div>
    </div>
    <div class="countdown-bar">
      <div class="countdown-header">
        <span class="countdown-label">距下班</span>
        <span class="countdown-pct">{{ summary.work_time_progress_pct }}%</span>
      </div>
      <span class="countdown-time">{{ formatRemaining(summary.work_time_remaining) }}</span>
      <div class="progress-track">
        <div class="progress-fill" :style="{ width: summary.work_time_progress_pct + '%' }" />
      </div>
    </div>
    <DailyChart
      :completed-days="completedDays"
      :total-work-days="summary.work_days"
      :today-progress-pct="summary.today_progress_pct"
    />
    <SettingsPanel v-if="showSettings" :config="config" @save="emit('saveConfig', $event); showSettings = false" @close="showSettings = false" />
  </div>
</template>

<style scoped>
.dashboard {
  max-width: 600px;
  margin: 0 auto;
  padding: 32px 24px;
}

.dash-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 24px;
}

.dash-header h1 {
  font-size: 20px;
  font-weight: bold;
  color: var(--text-primary);
  margin-bottom: 4px;
}

.dash-date {
  font-size: 13px;
  color: var(--text-muted);
}

.header-actions {
  display: flex;
  gap: 8px;
}

.icon-btn {
  background: var(--surface);
  border: 1px solid var(--entry-border);
  border-radius: var(--radius-sm);
  padding: 6px 12px;
  font-size: 13px;
  color: var(--text-secondary);
  cursor: pointer;
  transition: background var(--transition);
}

.icon-btn:hover {
  background: var(--entry-bg);
}

.card-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.info-row {
  display: flex;
  gap: 24px;
  margin-top: 20px;
  margin-bottom: 24px;
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.info-label {
  font-size: 11px;
  color: var(--text-muted);
}

.info-value {
  font-family: var(--font-mono);
  font-size: 14px;
  color: var(--text-primary);
}

.info-sub {
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--text-muted);
}

.countdown-bar {
  background: var(--surface);
  border-radius: var(--radius-md);
  padding: 14px 16px;
  margin-bottom: 24px;
}

.countdown-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 4px;
}

.countdown-label {
  font-size: 12px;
  color: var(--text-muted);
}

.countdown-pct {
  font-family: var(--font-mono);
  font-size: 13px;
  color: var(--text-secondary);
}

.countdown-time {
  font-family: var(--font-mono);
  font-size: 32px;
  font-weight: bold;
  color: var(--text-primary);
}

.progress-track {
  height: 6px;
  background: var(--bar-bg);
  border-radius: 3px;
  margin-top: 10px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: #FF9800;
  border-radius: 3px;
  transition: width 0.5s ease;
}

@media (max-width: 500px) {
  .card-grid {
    grid-template-columns: 1fr;
  }
}
</style>
