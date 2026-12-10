<script setup lang="ts">
import { type Component, computed } from 'vue'
import { RotateCcw, Shield, Star, Truck } from '@lucide/vue'

import { cn } from '@/lib/utils'

type TrustItem = {
  icon: Component
  title: string
  description?: string
}

const DEFAULT_ITEMS: TrustItem[] = [
  {
    icon: Truck,
    title: 'Free Shipping',
    description: 'On orders over $50',
  },
  {
    icon: RotateCcw,
    title: 'Easy Returns',
    description: '30-day return policy',
  },
  {
    icon: Shield,
    title: 'Secure Payment',
    description: '100% protected',
  },
  {
    icon: Star,
    title: '4.9/5 Rating',
    description: 'From 10,000+ reviews',
  },
]

interface Props {
  items?: TrustItem[]
  class?: string
}

const props = defineProps<Props>()

const displayItems = computed(() => props.items ?? DEFAULT_ITEMS)
</script>

<template>
  <section :class="cn('border-y bg-muted/30 py-6', props.class)">
    <div class="container">
      <div class="grid grid-cols-2 gap-6 md:grid-cols-4">
        <div v-for="(item, index) in displayItems" :key="index" class="flex items-center gap-3">
          <div
            class="flex size-10 shrink-0 items-center justify-center rounded-full bg-primary/10 text-primary"
          >
            <component :is="item.icon" class="size-5" />
          </div>
          <div>
            <p class="leading-tight font-medium">{{ item.title }}</p>
            <p v-if="item.description" class="text-sm text-muted-foreground">
              {{ item.description }}
            </p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>
