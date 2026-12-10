/**
 * Config that Django's SpaView embeds in the page as JSON (`#app-config`).
 * Keep in sync with `SpaView.get_context_data`.
 */
export interface AppConfig {
  user: {
    is_authenticated: boolean
    username: string | null
  }
  urls: {
    login: string
    logout: string
    /** `null` when sign-up is closed */
    signup: string | null
    profile: string
  }
}

function readAppConfig(): AppConfig {
  const element = document.getElementById('app-config')
  if (!element?.textContent) {
    throw new Error('#app-config is missing: open the app through Django, at /app/')
  }
  return JSON.parse(element.textContent) as AppConfig
}

export const appConfig = readAppConfig()
