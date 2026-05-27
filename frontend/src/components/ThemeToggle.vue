<script setup lang="ts">
import { useTheme } from '../composables/useTheme'

const { theme, toggleTheme } = useTheme()
</script>

<template>
  <button class="theme-toggle" @click="toggleTheme" :title="theme === 'dark' ? '切换浅色' : '切换深色'">
    <span v-if="theme === 'dark'">☀️</span>
    <span v-else>🌙</span>
  </button>
</template>

<style scoped>
.theme-toggle {
  background: none;
  border: 1px solid var(--entry-border);
  border-radius: var(--radius-sm);
  padding: 4px 6px;
  cursor: pointer;
  font-size: 14px;
  line-height: 1;
  transition: background var(--transition);
}

.theme-toggle:hover {
  background: var(--entry-bg);
}
</style>
