import { ref, onMounted, onUnmounted } from 'vue'

export interface Summary {
  today_earned: number
  month_earned: number
  daily_rate: number
  hourly_rate: number
  today_progress_pct: number
  month_progress_pct: number
  month_label: string
  payday_label: string
  work_days: number
  effective_work_days: number
  work_time_remaining: number
  work_time_progress_pct: number
}

export function formatRemaining(seconds: number): string {
  if (seconds <= 0) return '已下班'
  const h = Math.floor(seconds / 3600)
  const m = Math.floor((seconds % 3600) / 60)
  const s = seconds % 60
  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`
}

export interface AppConfig {
  theme: string
  monthly_income: number
  is_new_hire: boolean
  month_start_day: number
  work_start: string
  work_end: string
  lunch_start: string
  lunch_end: string
  payday: number
}

const BASE = '/api'

export function useIncome() {
  const summary = ref<Summary | null>(null)
  const config = ref<AppConfig | null>(null)
  const error = ref<string | null>(null)
  let timer: ReturnType<typeof setInterval> | null = null

  async function fetchSummary() {
    try {
      const res = await fetch(`${BASE}/summary`)
      if (!res.ok) throw new Error(`HTTP ${res.status}`)
      summary.value = await res.json()
      error.value = null
    } catch (e) {
      error.value = (e as Error).message
    }
  }

  async function fetchConfig() {
    try {
      const res = await fetch(`${BASE}/config`)
      if (!res.ok) throw new Error(`HTTP ${res.status}`)
      config.value = await res.json()
      error.value = null
    } catch (e) {
      error.value = (e as Error).message
    }
  }

  async function saveConfig(cfg: AppConfig) {
    const res = await fetch(`${BASE}/config`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(cfg),
    })
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    config.value = cfg
    await fetchSummary()
  }

  onMounted(() => {
    fetchSummary()
    fetchConfig()
    timer = setInterval(fetchSummary, 1000)
  })

  onUnmounted(() => {
    if (timer) clearInterval(timer)
  })

  return { summary, config, error, fetchSummary, fetchConfig, saveConfig }
}
