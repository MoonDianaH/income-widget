<script setup lang="ts">
import { reactive } from 'vue'
import { useTheme } from '../composables/useTheme'
import type { AppConfig } from '../composables/useIncome'

const props = defineProps<{ config: AppConfig }>()
const emit = defineEmits<{ save: [cfg: AppConfig]; close: [] }>()

const { setTheme } = useTheme()

const form = reactive({
  theme: props.config.theme,
  monthly_income: String(props.config.monthly_income),
  is_new_hire: props.config.is_new_hire,
  month_start_day: String(props.config.month_start_day),
  work_start: props.config.work_start,
  work_end: props.config.work_end,
  lunch_start: props.config.lunch_start,
  lunch_end: props.config.lunch_end,
  payday: String(props.config.payday),
})

const fields = [
  { key: 'monthly_income', label: '月收入 (¥)' },
  { key: 'work_start', label: '上班时间' },
  { key: 'work_end', label: '下班时间' },
  { key: 'lunch_start', label: '午休开始' },
  { key: 'lunch_end', label: '午休结束' },
  { key: 'payday', label: '发薪日' },
]

function handleSave() {
  const cfg: AppConfig = {
    theme: form.theme,
    monthly_income: parseFloat(form.monthly_income),
    is_new_hire: form.is_new_hire,
    month_start_day: form.is_new_hire ? parseInt(form.month_start_day) : 1,
    work_start: form.work_start,
    work_end: form.work_end,
    lunch_start: form.lunch_start,
    lunch_end: form.lunch_end,
    payday: parseInt(form.payday),
  }
  setTheme(cfg.theme)
  emit('save', cfg)
}
</script>

<template>
  <div class="settings-overlay" @click.self="emit('close')">
    <div class="settings-dialog">
      <h3>设置</h3>
      <div class="field-list">
        <div class="field-row">
          <label>主题</label>
          <select v-model="form.theme">
            <option value="dark">深色</option>
            <option value="light">浅色</option>
          </select>
        </div>
        <div class="field-row" v-for="f in fields" :key="f.key">
          <label>{{ f.label }}</label>
          <input v-model="form[f.key as keyof typeof form]" type="text" />
        </div>
        <div class="field-row">
          <label>本月刚入职</label>
          <select v-model="form.is_new_hire">
            <option :value="false">否</option>
            <option :value="true">是</option>
          </select>
        </div>
        <div class="field-row" v-if="form.is_new_hire">
          <label>入职日期</label>
          <input v-model="form.month_start_day" type="text" />
        </div>
      </div>
      <div class="btn-row">
        <button class="btn-cancel" @click="emit('close')">取消</button>
        <button class="btn-save" @click="handleSave">保存</button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.settings-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.settings-dialog {
  background: var(--bg);
  border-radius: var(--radius-md);
  padding: 24px;
  width: 320px;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

h3 {
  font-size: 15px;
  font-weight: bold;
  margin-bottom: 16px;
  color: var(--text-primary);
}

.field-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.field-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.field-row label {
  font-size: 13px;
  color: var(--text-secondary);
}

.field-row input,
.field-row select {
  width: 160px;
  padding: 6px 8px;
  border: 1px solid var(--entry-border);
  border-radius: var(--radius-sm);
  background: var(--entry-bg);
  color: var(--entry-fg);
  font-family: var(--font-mono);
  font-size: 13px;
  text-align: right;
}

.btn-row {
  display: flex;
  justify-content: flex-end;
  gap: 8px;
  margin-top: 20px;
}

.btn-cancel {
  padding: 6px 16px;
  border: none;
  border-radius: var(--radius-sm);
  background: var(--btn-cancel-bg);
  color: var(--btn-cancel-fg);
  font-size: 13px;
  cursor: pointer;
}

.btn-save {
  padding: 6px 16px;
  border: none;
  border-radius: var(--radius-sm);
  background: var(--btn-save-bg);
  color: var(--btn-save-fg);
  font-size: 13px;
  cursor: pointer;
}
</style>
