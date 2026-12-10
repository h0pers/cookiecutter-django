<script setup lang="ts">
import { Avatar, AvatarFallback, AvatarImage } from '@/components/ui/avatar'
import { cn } from '@/lib/utils'

interface Props {
  class?: string
  quote?: string
  author?: {
    name: string
    role: string
    avatar: {
      src: string
      alt: string
      class?: string
    }
  }
}

const props = withDefaults(defineProps<Props>(), {
  quote:
    'Lorem ipsum dolor sit amet consectetur adipisicing elit. Elig doloremque mollitia fugiat omnis! Porro facilis quo animi consequatur. Explicabo.',
  author: () => ({
    name: 'Customer Name',
    role: 'Role',
    avatar: {
      src: 'https://deifkwefumgah.cloudfront.net/shadcnblocks/block/avatar-1.webp',
      alt: 'Customer Name',
    },
  }),
})
</script>

<template>
  <section :class="cn('py-32', props.class)">
    <div class="container">
      <div class="flex flex-col items-center text-center">
        <p class="mb-16 max-w-4xl px-8 font-medium lg:text-3xl">“{{ quote }}”</p>
        <div class="flex items-center gap-2 md:gap-4">
          <Avatar class="size-12 md:size-16">
            <AvatarImage :src="author.avatar.src" :alt="author.avatar.alt" />
            <AvatarFallback>{{ author.name }}</AvatarFallback>
          </Avatar>
          <div class="text-left">
            <p class="text-sm font-medium md:text-base">{{ author.name }}</p>
            <p class="text-sm text-muted-foreground md:text-base">
              {{ author.role }}
            </p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>
