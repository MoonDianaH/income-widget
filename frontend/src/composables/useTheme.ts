import { ref } from 'vue'

const theme = ref(document.documentElement.dataset.theme || 'dark')

export function useTheme() {
  function setTheme(name: string) {
    theme.value = name
    document.documentElement.dataset.theme = name
  }

  function toggleTheme() {
    setTheme(theme.value === 'dark' ? 'light' : 'dark')
  }

  return { theme, setTheme, toggleTheme }
}
