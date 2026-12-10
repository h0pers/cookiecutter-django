<script setup lang="ts">
import { CircleCheck } from '@lucide/vue'
import { ref } from 'vue'

import { Button } from '@/components/ui/button'
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from '@/components/ui/card'
import { Separator } from '@/components/ui/separator'
import { Switch } from '@/components/ui/switch'
import { cn } from '@/lib/utils'

interface PricingFeature {
  text: string
}

interface PricingPlan {
  id: string
  name: string
  description: string
  monthlyPrice: string
  yearlyPrice: string
  features: PricingFeature[]
  button: {
    text: string
    url: string
  }
}

interface Props {
  heading?: string
  description?: string
  plans?: PricingPlan[]
  class?: string
}

const props = withDefaults(defineProps<Props>(), {
  heading: 'Pricing',
  description: 'Check out our affordable pricing plans',
  plans: () => [
    {
      id: 'plus',
      name: 'Plus',
      description: 'For personal use',
      monthlyPrice: '$19',
      yearlyPrice: '$179',
      features: [
        { text: 'Up to 5 team members' },
        { text: 'Basic components library' },
        { text: 'Community support' },
        { text: '1GB storage space' },
      ],
      button: {
        text: 'Purchase',
        url: '#',
      },
    },
    {
      id: 'pro',
      name: 'Pro',
      description: 'For professionals',
      monthlyPrice: '$49',
      yearlyPrice: '$359',
      features: [
        { text: 'Unlimited team members' },
        { text: 'Advanced components' },
        { text: 'Priority support' },
        { text: 'Unlimited storage' },
      ],
      button: {
        text: 'Purchase',
        url: '#',
      },
    },
  ],
})

const isYearly = ref(false)
</script>

<template>
  <section :class="cn('py-32', props.class)">
    <div class="container">
      <div class="mx-auto flex max-w-5xl flex-col items-center gap-6 text-center">
        <h2 class="text-4xl font-semibold text-pretty lg:text-6xl">
          {{ heading }}
        </h2>
        <p class="text-muted-foreground lg:text-xl">{{ description }}</p>
        <div class="flex items-center gap-3 text-lg">
          Monthly
          <Switch v-model="isYearly" />
          Yearly
        </div>
        <div class="flex flex-col items-stretch gap-6 md:flex-row">
          <Card
            v-for="plan in plans"
            :key="plan.id"
            class="flex w-80 flex-col justify-between text-left"
          >
            <CardHeader>
              <CardTitle>
                <p>{{ plan.name }}</p>
              </CardTitle>
              <p class="text-sm text-muted-foreground">
                {{ plan.description }}
              </p>
              <div class="flex items-end">
                <span class="text-4xl font-semibold">
                  {{ isYearly ? plan.yearlyPrice : plan.monthlyPrice }}
                </span>
                <span class="text-2xl font-semibold text-muted-foreground">
                  {{ isYearly ? '/yr' : '/mo' }}
                </span>
              </div>
            </CardHeader>
            <CardContent>
              <Separator class="mb-6" />
              <p v-if="plan.id === 'pro'" class="mb-3 font-semibold">Everything in Plus, and:</p>
              <ul class="space-y-4">
                <li
                  v-for="(feature, index) in plan.features"
                  :key="index"
                  class="flex items-center gap-2 text-sm"
                >
                  <CircleCheck class="size-4" />
                  <span>{{ feature.text }}</span>
                </li>
              </ul>
            </CardContent>
            <CardFooter class="mt-auto">
              <Button as-child class="w-full">
                <a :href="plan.button.url">{{ plan.button.text }}</a>
              </Button>
            </CardFooter>
          </Card>
        </div>
      </div>
    </div>
  </section>
</template>
