<script setup lang="ts">
import { ArrowRight, ArrowUpRight } from '@lucide/vue'

import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { cn } from '@/lib/utils'

interface Props {
  badge?: string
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
  image?: {
    src: string
    alt: string
  }
  class?: string
}

const props = withDefaults(defineProps<Props>(), {
  badge: 'Your Website Builder',
  heading: 'Blocks Built With Shadcn & Tailwind',
  description:
    'Finely crafted components built with Vue, Tailwind and Shadcn UI. Developers can copy and paste these blocks directly into their project.',
  buttons: () => ({
    primary: {
      text: 'Discover all components',
      url: '#',
    },
    secondary: {
      text: 'View on GitHub',
      url: '#',
    },
  }),
  image: () => ({
    src: 'https://deifkwefumgah.cloudfront.net/shadcnblocks/block/placeholder-1.svg',
    alt: 'Hero section demo image showing interface components',
  }),
})
</script>

<template>
  <section :class="cn('py-32', props.class)">
    <div class="container">
      <div class="grid items-center gap-6 lg:grid-cols-2 lg:gap-12">
        <div class="flex flex-col items-center gap-5 text-center lg:items-start lg:text-left">
          <Badge v-if="badge" variant="outline">
            {{ badge }}
            <ArrowUpRight class="ml-2 size-4" />
          </Badge>
          <h1 class="text-4xl font-bold text-pretty lg:text-6xl">
            {{ heading }}
          </h1>
          <p class="max-w-xl text-muted-foreground lg:text-xl">
            {{ description }}
          </p>
          <div class="flex w-full flex-col justify-center gap-2 sm:flex-row lg:justify-start">
            <Button v-if="buttons.primary" as-child class="w-full sm:w-auto">
              <a :href="buttons.primary.url">{{ buttons.primary.text }}</a>
            </Button>
            <Button v-if="buttons.secondary" as-child variant="outline" class="w-full sm:w-auto">
              <a :href="buttons.secondary.url">
                {{ buttons.secondary.text }}
                <ArrowRight class="size-4" />
              </a>
            </Button>
          </div>
        </div>
        <img
          :src="image.src"
          :alt="image.alt"
          class="aspect-video w-full rounded-md object-cover"
        />
      </div>
    </div>
  </section>
</template>
