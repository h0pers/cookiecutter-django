<script setup lang="ts">
import { Button } from '@/components/ui/button'
import { cn } from '@/lib/utils'

interface Props {
  heading?: string
  description?: string
  buttons?: {
    primary?: {
      text: string
      url: string
    }
    secondary?: {
      text: string
      url: string
    }
  }
  class?: string
}

const props = withDefaults(defineProps<Props>(), {
  heading: 'Call to Action',
  description:
    'Build faster with our collection of pre-built blocks. Speed up your development and ship features in record time.',
  buttons: () => ({
    primary: {
      text: 'Buy Now',
      url: '#',
    },
  }),
})
</script>

<template>
  <section :class="cn('py-32', props.class)">
    <div class="container">
      <div
        class="flex w-full flex-col gap-16 overflow-hidden rounded-lg bg-accent p-8 md:rounded-xl lg:flex-row lg:items-center lg:p-12"
      >
        <div class="flex-1">
          <h3 class="mb-3 text-2xl font-semibold md:mb-4 md:text-4xl lg:mb-6">
            {{ heading }}
          </h3>
          <p class="max-w-xl text-muted-foreground lg:text-lg">
            {{ description }}
          </p>
        </div>
        <div class="flex shrink-0 flex-col gap-2 sm:flex-row">
          <Button v-if="buttons.secondary" variant="outline" as-child>
            <a :href="buttons.secondary.url">{{ buttons.secondary.text }}</a>
          </Button>
          <Button v-if="buttons.primary" as-child variant="default" size="lg">
            <a :href="buttons.primary.url">{{ buttons.primary.text }}</a>
          </Button>
        </div>
      </div>
    </div>
  </section>
</template>
