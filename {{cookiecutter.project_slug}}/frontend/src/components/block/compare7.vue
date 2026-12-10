<script setup lang="ts">
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table'
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from '@/components/ui/tooltip'
import { cn } from '@/lib/utils'

interface CompareRow {
  feature: string
  primary: string
  secondary: string
  secondaryTooltip?: {
    title: string
    description: string
  }
}

interface Props {
  heading?: string
  description?: string
  primaryLabel?: string
  secondaryLabel?: string
  rows?: CompareRow[]
  class?: string
}

const props = withDefaults(defineProps<Props>(), {
  heading: 'Compare',
  description: 'A modern framework for building websites that is better than the competition.',
  primaryLabel: 'Shadcn',
  secondaryLabel: 'Bootstrap',
  rows: () => [
    {
      feature: 'Design System',
      primary: 'Modern, Utility-first',
      secondary: 'Classic, Component-based',
    },
    {
      feature: 'Customization',
      primary: 'Highly customizable',
      secondary: 'Limited by default',
    },
    {
      feature: 'Dark Mode',
      primary: 'Built-in',
      secondary: 'Requires extra setup',
    },
    {
      feature: 'TypeScript Support',
      primary: 'First-class',
      secondary: 'Partial',
    },
    {
      feature: 'Accessibility',
      primary: 'Focus on a11y',
      secondary: 'Basic',
    },
    {
      feature: 'Component Count',
      primary: '30+',
      secondary: '25+',
    },
    {
      feature: 'License',
      primary: 'MIT',
      secondary: 'MIT',
    },
    {
      feature: 'Premium Components',
      primary: 'Available',
      secondary: 'Not included',
      secondaryTooltip: {
        title: 'Premium Only',
        description:
          'Some advanced components are only available in paid versions or require third-party libraries.',
      },
    },
    {
      feature: 'Figma Kit',
      primary: 'Yes',
      secondary: 'No',
      secondaryTooltip: {
        title: 'Figma Kit Unavailable',
        description:
          'Bootstrap does not provide an official Figma kit, but community kits may exist.',
      },
    },
  ],
})
</script>

<template>
  <TooltipProvider>
    <section :class="cn('py-32', props.class)">
      <div class="container">
        <h2 class="mb-4 text-center text-4xl font-semibold">{{ heading }}</h2>
        <p class="mb-8 text-center text-muted-foreground">
          {{ description }}
        </p>
        <div class="mx-auto max-w-3xl overflow-x-auto">
          <Table class="rounded border text-left shadow-lg">
            <TableHeader>
              <TableRow>
                <TableHead class="px-6 py-4 font-semibold">Feature</TableHead>
                <TableHead class="bg-muted px-6 py-4 font-semibold">
                  {{ primaryLabel }}
                </TableHead>
                <TableHead class="px-6 py-4 font-semibold">
                  {{ secondaryLabel }}
                </TableHead>
              </TableRow>
            </TableHeader>
            <TableBody class="text-foreground">
              <TableRow v-for="(row, index) in rows" :key="index">
                <TableCell class="px-6 py-4">{{ row.feature }}</TableCell>
                <TableCell class="bg-muted px-6 py-4">{{ row.primary }}</TableCell>
                <TableCell class="relative px-6 py-4">
                  <Tooltip v-if="row.secondaryTooltip">
                    <TooltipTrigger as-child>
                      <span class="cursor-pointer underline decoration-dotted">
                        {{ row.secondary }}
                      </span>
                    </TooltipTrigger>
                    <TooltipContent :side-offset="8" class="max-w-xs">
                      <span class="mb-1 block font-semibold">
                        {{ row.secondaryTooltip.title }}
                      </span>
                      {{ row.secondaryTooltip.description }}
                    </TooltipContent>
                  </Tooltip>
                  <template v-else>{{ row.secondary }}</template>
                </TableCell>
              </TableRow>
            </TableBody>
          </Table>
        </div>
      </div>
    </section>
  </TooltipProvider>
</template>
