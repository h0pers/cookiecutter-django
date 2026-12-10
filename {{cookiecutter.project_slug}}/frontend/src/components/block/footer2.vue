<script setup lang="ts">
import { cn } from '@/lib/utils'

interface MenuItem {
  title: string
  links: {
    text: string
    url: string
  }[]
}

interface Props {
  logo?: {
    url: string
    src: string
    alt: string
    title: string
  }
  class?: string
  tagline?: string
  menuItems?: MenuItem[]
  copyright?: string
  bottomLinks?: {
    text: string
    url: string
  }[]
}

const props = withDefaults(defineProps<Props>(), {
  logo: () => ({
    src: 'https://deifkwefumgah.cloudfront.net/shadcnblocks/block/block-1.svg',
    alt: 'blocks for shadcn/ui',
    title: 'Shadcnblocks.com',
    url: '#',
  }),
  tagline: 'Components made easy.',
  menuItems: () => [
    {
      title: 'Product',
      links: [
        { text: 'Overview', url: '#' },
        { text: 'Pricing', url: '#' },
        { text: 'Marketplace', url: '#' },
        { text: 'Features', url: '#' },
        { text: 'Integrations', url: '#' },
        { text: 'Pricing', url: '#' },
      ],
    },
    {
      title: 'Company',
      links: [
        { text: 'About', url: '#' },
        { text: 'Team', url: '#' },
        { text: 'Blog', url: '#' },
        { text: 'Careers', url: '#' },
        { text: 'Contact', url: '#' },
        { text: 'Privacy', url: '#' },
      ],
    },
    {
      title: 'Resources',
      links: [
        { text: 'Help', url: '#' },
        { text: 'Sales', url: '#' },
        { text: 'Advertise', url: '#' },
      ],
    },
    {
      title: 'Social',
      links: [
        { text: 'Twitter', url: '#' },
        { text: 'Instagram', url: '#' },
        { text: 'LinkedIn', url: '#' },
      ],
    },
  ],
  copyright: '© 2024 Shadcnblocks.com. All rights reserved.',
  bottomLinks: () => [
    { text: 'Terms and Conditions', url: '#' },
    { text: 'Privacy Policy', url: '#' },
  ],
})
</script>

<template>
  <section :class="cn('py-32', props.class)">
    <div class="container">
      <footer>
        <div class="grid grid-cols-2 gap-8 lg:grid-cols-6">
          <div class="col-span-2 mb-8 lg:mb-0">
            <div class="flex items-center gap-2 lg:justify-start">
              <a href="#" class="flex max-h-8 items-center gap-2">
                <img
                  :src="logo.src"
                  :alt="logo.alt"
                  :title="logo.title"
                  class="block h-10 dark:invert"
                />
                <span class="text-xl font-semibold tracking-tighter">{{ logo.title }}</span>
              </a>
            </div>
            <p class="mt-4 font-bold">{{ tagline }}</p>
          </div>
          <div v-for="(section, sectionIdx) in menuItems" :key="sectionIdx">
            <h3 class="mb-4 font-bold">{{ section.title }}</h3>
            <ul class="space-y-4 text-muted-foreground">
              <li
                v-for="(link, linkIdx) in section.links"
                :key="linkIdx"
                class="font-medium hover:text-primary"
              >
                <a :href="link.url">{{ link.text }}</a>
              </li>
            </ul>
          </div>
        </div>
        <div
          class="mt-24 flex flex-col justify-between gap-4 border-t pt-8 text-sm font-medium text-muted-foreground md:flex-row md:items-center"
        >
          <p>{{ copyright }}</p>
          <ul class="flex gap-4">
            <li
              v-for="(link, linkIdx) in bottomLinks"
              :key="linkIdx"
              class="underline hover:text-primary"
            >
              <a :href="link.url">{{ link.text }}</a>
            </li>
          </ul>
        </div>
      </footer>
    </div>
  </section>
</template>
