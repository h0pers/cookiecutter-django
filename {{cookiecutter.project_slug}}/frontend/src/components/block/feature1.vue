<script setup lang="ts">
import { Button } from '@/components/ui/button'
import { cn } from '@/lib/utils'

interface Props {
  title?: string
  description?: string
  imageSrc?: string
  imageAlt?: string
  buttonPrimary?: {
    text: string
    href: string
  }
  buttonSecondary?: {
    text: string
    href: string
  }
  class?: string
}

const props = withDefaults(defineProps<Props>(), {
  title: 'Blocks built with Shadcn & Tailwind',
  description:
    'Hundreds of finely crafted components built with React, Tailwind and Shadcn UI. Developers can copy and paste these blocks directly into their project.',
  imageSrc: 'https://deifkwefumgah.cloudfront.net/shadcnblocks/block/placeholder-1.svg',
  imageAlt: 'placeholder hero',
  buttonPrimary: () => ({
    text: 'Get Started',
    href: '#',
  }),
  buttonSecondary: () => ({
    text: 'Learn More',
    href: '#',
  }),
})
</script>

<template>
  <section :class="cn('py-32', props.class)">
    <div class="container">
      <div class="grid items-center gap-8 lg:grid-cols-2">
        <div class="flex flex-col items-center text-center lg:items-start lg:text-left">
          <h2 class="my-6 mt-0 text-4xl font-semibold text-balance lg:text-5xl">
            {{ title }}
          </h2>
          <p v-if="description" class="mb-8 max-w-xl text-muted-foreground lg:text-lg">
            {{ description }}
          </p>
          <div class="flex w-full flex-col justify-center gap-2 sm:flex-row lg:justify-start">
            <Button as-child>
              <a :href="buttonPrimary.href">
                {{ buttonPrimary.text }}
              </a>
            </Button>
            <Button variant="outline" as-child>
              <a :href="buttonSecondary.href">
                {{ buttonSecondary.text }}
              </a>
            </Button>
          </div>
        </div>
        <img :src="imageSrc" :alt="imageAlt" class="max-h-96 w-full rounded-md object-cover" />
      </div>
    </div>
  </section>
</template>
