<script setup lang="ts">
import { ref, watch, onMounted } from 'vue'
import CompactWidget from './components/CompactWidget.vue'
import DashboardView from './components/DashboardView.vue'
import { useIncome } from './composables/useIncome'
import { useTheme } from './composables/useTheme'
import type { AppConfig } from './composables/useIncome'

const { summary, config, saveConfig } = useIncome()
const { setTheme } = useTheme()

const isCompact = ref(false)

onMounted(() => {
  const params = new URLSearchParams(window.location.search)
  const mode = params.get('mode')
  if (mode === 'dashboard') isCompact.value = false
})

watch(config, (cfg) => {
  if (cfg) setTheme(cfg.theme)
})

async function handleSaveConfig(cfg: AppConfig) {
  await saveConfig(cfg)
}
</script>

<template>
  <div v-if="summary && config" :class="['app', isCompact ? 'app-compact' : 'app-dashboard']">
    <CompactWidget
      v-if="isCompact"
      :summary="summary"
      :config="config"
      @save-config="handleSaveConfig"
      @expand="isCompact = false"
    />
    <DashboardView
      v-else
      :summary="summary"
      :config="config"
      @save-config="handleSaveConfig"
      @collapse="isCompact = true"
    />
  </div>
  <div v-else class="loading">
    <p>加载中...</p>
  </div>
</template>

<style scoped>
.app-compact {
  display: flex;
  justify-content: center;
  padding-top: 40px;
}

.app-dashboard {
  min-height: 100vh;
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  color: var(--text-muted);
  font-size: 14px;
}
</style>
