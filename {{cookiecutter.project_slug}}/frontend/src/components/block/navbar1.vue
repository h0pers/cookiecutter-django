<script setup lang="ts">
import { computed } from 'vue'
import type { Component } from 'vue'
import { Book, Menu, Sunset, Trees, Zap } from '@lucide/vue'

import {
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from '@/components/ui/accordion'
import { Button } from '@/components/ui/button'
import {
  NavigationMenu,
  NavigationMenuContent,
  NavigationMenuItem,
  NavigationMenuLink,
  NavigationMenuList,
  NavigationMenuTrigger,
} from '@/components/ui/navigation-menu'
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from '@/components/ui/sheet'
import { cn } from '@/lib/utils'

interface MenuItem {
  title: string
  url: string
  description?: string
  icon?: Component
  items?: MenuItem[]
}

interface Props {
  class?: string
  logo?: {
    url: string
    src: string
    alt: string
    title: string
    class?: string
  }
  menu?: MenuItem[]
  auth?: {
    login: { title: string; url: string }
    signup: { title: string; url: string }
  }
}

const props = withDefaults(defineProps<Props>(), {
  logo: () => ({
    url: '#',
    src: 'https://deifkwefumgah.cloudfront.net/shadcnblocks/block/logos/shadcnblocksvue-logo-word.svg',
    alt: 'logo',
    title: 'Shadcnblocks.com',
  }),
  menu: () => [
    { title: 'Home', url: '#' },
    {
      title: 'Products',
      url: '#',
      items: [
        {
          title: 'Blog',
          description: 'The latest industry news, updates, and info',
          url: '#',
        },
        {
          title: 'Company',
          description: 'Our mission is to innovate and empower the world',
          url: '#',
        },
        {
          title: 'Careers',
          description: 'Browse job listing and discover our workspace',
          url: '#',
        },
        {
          title: 'Support',
          description: 'Get in touch with our support team or visit our community forums',
          url: '#',
        },
      ],
    },
    {
      title: 'Resources',
      url: '#',
      items: [
        {
          title: 'Help Center',
          description: 'Get all the answers you need right here',
          url: '#',
        },
        {
          title: 'Contact Us',
          description: 'We are here to help you with any questions you have',
          url: '#',
        },
        {
          title: 'Status',
          description: 'Check the current status of our services and APIs',
          url: '#',
        },
        {
          title: 'Terms of Service',
          description: 'Our terms and conditions for using our services',
          url: '#',
        },
      ],
    },
    { title: 'Pricing', url: '#' },
    { title: 'Blog', url: '#' },
  ],
  auth: () => ({
    login: { title: 'Login', url: '#' },
    signup: { title: 'Sign up', url: '#' },
  }),
})
</script>

<template>
  <section :class="cn('py-4', props.class)">
    <div class="container">
      <nav class="hidden items-center justify-between lg:flex">
        <div class="flex items-center gap-6">
          <a :href="logo.url" class="flex items-center gap-2">
            <img :src="logo.src" class="max-h-8 dark:invert" :alt="logo.alt" />
            <span class="text-lg font-semibold tracking-tighter">{{ logo.title }}</span>
          </a>
          <div class="flex items-center">
            <NavigationMenu>
              <NavigationMenuList>
                <template v-for="item in menu" :key="item.title">
                  <NavigationMenuItem v-if="item.items">
                    <NavigationMenuTrigger>{{ item.title }}</NavigationMenuTrigger>
                    <NavigationMenuContent class="bg-popover text-popover-foreground">
                      <NavigationMenuLink
                        v-for="subItem in item.items"
                        :key="subItem.title"
                        as-child
                        class="w-80"
                      >
                        <a
                          :href="subItem.url"
                          class="flex min-w-80 flex-row gap-4 rounded-md p-3 leading-none no-underline transition-colors outline-none select-none hover:bg-muted hover:text-accent-foreground"
                        >
                          <div class="text-foreground">
                            <component
                              :is="subItem.icon"
                              v-if="subItem.icon"
                              class="size-5 shrink-0"
                            />
                          </div>
                          <div>
                            <div class="text-sm font-semibold">
                              {{ subItem.title }}
                            </div>
                            <p
                              v-if="subItem.description"
                              class="text-sm leading-snug text-muted-foreground"
                            >
                              {{ subItem.description }}
                            </p>
                          </div>
                        </a>
                      </NavigationMenuLink>
                    </NavigationMenuContent>
                  </NavigationMenuItem>
                  <NavigationMenuItem v-else>
                    <NavigationMenuLink as-child>
                      <a
                        :href="item.url"
                        class="group inline-flex h-10 w-max items-center justify-center rounded-md bg-background px-4 py-2 text-sm font-medium transition-colors hover:bg-muted hover:text-accent-foreground"
                      >
                        {{ item.title }}
                      </a>
                    </NavigationMenuLink>
                  </NavigationMenuItem>
                </template>
              </NavigationMenuList>
            </NavigationMenu>
          </div>
        </div>
        <div class="flex gap-2">
          <Button as-child variant="outline" size="sm">
            <a :href="auth.login.url">{{ auth.login.title }}</a>
          </Button>
          <Button as-child size="sm">
            <a :href="auth.signup.url">{{ auth.signup.title }}</a>
          </Button>
        </div>
      </nav>

      <div class="block lg:hidden">
        <div class="flex items-center justify-between">
          <a :href="logo.url" class="flex items-center gap-2">
            <img :src="logo.src" class="max-h-8 dark:invert" :alt="logo.alt" />
          </a>
          <Sheet>
            <SheetTrigger as-child>
              <Button variant="outline" size="icon">
                <Menu class="size-4" />
              </Button>
            </SheetTrigger>
            <SheetContent class="overflow-y-auto">
              <SheetHeader>
                <SheetTitle>
                  <a :href="logo.url" class="flex items-center gap-2">
                    <img :src="logo.src" class="max-h-8 dark:invert" :alt="logo.alt" />
                  </a>
                </SheetTitle>
              </SheetHeader>
              <div class="flex flex-col gap-6 p-4">
                <Accordion type="single" collapsible class="flex w-full flex-col gap-4">
                  <template v-for="item in menu" :key="item.title">
                    <AccordionItem v-if="item.items" :value="item.title" class="border-b-0">
                      <AccordionTrigger class="text-md py-0 font-semibold hover:no-underline">
                        {{ item.title }}
                      </AccordionTrigger>
                      <AccordionContent class="mt-2">
                        <a
                          v-for="subItem in item.items"
                          :key="subItem.title"
                          :href="subItem.url"
                          class="flex min-w-80 flex-row gap-4 rounded-md p-3 leading-none no-underline transition-colors outline-none select-none hover:bg-muted hover:text-accent-foreground"
                        >
                          <div class="text-foreground">
                            <component
                              :is="subItem.icon"
                              v-if="subItem.icon"
                              class="size-5 shrink-0"
                            />
                          </div>
                          <div>
                            <div class="text-sm font-semibold">
                              {{ subItem.title }}
                            </div>
                            <p
                              v-if="subItem.description"
                              class="text-sm leading-snug text-muted-foreground"
                            >
                              {{ subItem.description }}
                            </p>
                          </div>
                        </a>
                      </AccordionContent>
                    </AccordionItem>
                    <a v-else :href="item.url" class="text-md font-semibold">{{ item.title }}</a>
                  </template>
                </Accordion>

                <div class="flex flex-col gap-3">
                  <Button as-child variant="outline">
                    <a :href="auth.login.url">{{ auth.login.title }}</a>
                  </Button>
                  <Button as-child>
                    <a :href="auth.signup.url">{{ auth.signup.title }}</a>
                  </Button>
                </div>
              </div>
            </SheetContent>
          </Sheet>
        </div>
      </div>
    </div>
  </section>
</template>
