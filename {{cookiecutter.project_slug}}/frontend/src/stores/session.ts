import { computed, ref } from 'vue'
import { defineStore } from 'pinia'

import { appConfig } from '@/lib/django'

export interface Action {
  text: string
  url: string
}

/** The current user and account URLs, from the config Django embeds in the page. */
export const useSessionStore = defineStore('session', () => {
  const user = ref(appConfig.user)
  const urls = appConfig.urls

  const isAuthenticated = computed(() => user.value.is_authenticated)
  const canSignUp = computed(() => !isAuthenticated.value && urls.signup !== null)

  /** The main call to action: account for signed-in users, otherwise sign-up or sign-in. */
  const primaryAction = computed<Action>(() => {
    if (isAuthenticated.value) {
      return { text: 'Go to your account', url: urls.profile }
    }
    if (urls.signup) {
      return { text: 'Open an account', url: urls.signup }
    }
    return { text: 'Sign in', url: urls.login }
  })

  /** The link shown beside the primary action, or `null` when there is nothing to add. */
  const secondaryAction = computed<Action | null>(() => {
    if (isAuthenticated.value) {
      return { text: 'Sign out', url: urls.logout }
    }
    if (canSignUp.value) {
      return { text: 'Sign in', url: urls.login }
    }
    return null
  })

  return { user, urls, isAuthenticated, canSignUp, primaryAction, secondaryAction }
})
