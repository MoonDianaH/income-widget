<script setup lang="ts">
import { ref } from 'vue'
import IncomeCard from './IncomeCard.vue'
import SettingsPanel from './SettingsPanel.vue'
import ThemeToggle from './ThemeToggle.vue'
import { formatRemaining } from '../composables/useIncome'
import type { Summary, AppConfig } from '../composables/useIncome'

defineProps<{ summary: Summary; config: AppConfig }>()
const emit = defineEmits<{ expand: []; saveConfig: [cfg: AppConfig] }>()

const showSettings = ref(false)
</script>

<template>
  <div class="compact-widget">
    <div class="widget-header">
      <span class="widget-title">⏱ 收入计算器</span>
      <div class="header-actions">
        <ThemeToggle />
        <button class="gear-btn" @click="showSettings = true" title="设置">⚙</button>
        <button class="expand-btn" @click="emit('expand')" title="展开">⛶</button>
      </div>
    </div>
    <div class="cards">
      <IncomeCard type="today" :value="summary.today_earned" :progress="summary.today_progress_pct" label="今日已赚" />
      <IncomeCard type="month" :value="summary.month_earned" :progress="summary.month_progress_pct" :label="summary.month_label" />
    </div>
    <div class="countdown-bar">
      <div class="countdown-header">
        <span class="countdown-label">距下班</span>
        <span class="countdown-pct">{{ summary.work_time_progress_pct }}%</span>
      </div>
      <div class="countdown-time">{{ formatRemaining(summary.work_time_remaining) }}</div>
      <div class="progress-track">
        <div class="progress-fill" :style="{ width: summary.work_time_progress_pct + '%' }" />
      </div>
    </div>
    <div class="widget-footer">
      <span>{{ summary.payday_label }}</span>
      <span>时薪 ¥{{ summary.hourly_rate.toFixed(2) }}</span>
    </div>
    <SettingsPanel v-if="showSettings" :config="config" @save="emit('saveConfig', $event); showSettings = false" @close="showSettings = false" />
  </div>
</template>

<style scoped>
.compact-widget {
  width: 280px;
  padding: 12px;
}

.widget-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}

.widget-title {
  font-size: 12px;
  color: var(--text-secondary);
}

.header-actions {
  display: flex;
  gap: 4px;
}

.gear-btn, .expand-btn {
  background: none;
  border: 1px solid var(--entry-border);
  border-radius: var(--radius-sm);
  padding: 2px 6px;
  cursor: pointer;
  font-size: 12px;
  color: var(--text-secondary);
  transition: background var(--transition);
}

.gear-btn:hover, .expand-btn:hover {
  background: var(--entry-bg);
}

.cards {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.countdown-bar {
  background: var(--surface);
  border-radius: var(--radius-sm);
  padding: 8px 10px;
  margin-top: 6px;
}

.countdown-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 2px;
}

.countdown-label {
  font-size: 10px;
  color: var(--text-muted);
}

.countdown-pct {
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--text-secondary);
}

.countdown-time {
  font-family: var(--font-mono);
  font-size: 20px;
  font-weight: bold;
  color: var(--text-primary);
}

.progress-track {
  height: 4px;
  background: var(--bar-bg);
  border-radius: 2px;
  margin-top: 6px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: #FF9800;
  border-radius: 2px;
  transition: width 0.5s ease;
}

.widget-footer {
  display: flex;
  justify-content: space-between;
  margin-top: 4px;
  font-size: 10px;
  color: var(--text-muted);
}
</style>
