<script setup lang="ts">
import { computed } from 'vue'
import {
  ArrowLeftRight,
  CreditCard,
  Headset,
  Landmark,
  LockKeyhole,
  ShieldCheck,
  Users,
  Wallet,
} from '@lucide/vue'

import avatarMaya from '@/assets/landing/avatar-maya.svg'
import heroDashboard from '@/assets/landing/hero-dashboard.svg'
import logoMark from '@/assets/landing/logo.svg'
import payoutBatch from '@/assets/landing/payout-batch.svg'
import Compare7 from '@/components/block/compare7.vue'
import Cta10 from '@/components/block/cta10.vue'
import Faq1 from '@/components/block/faq1.vue'
import Feature1 from '@/components/block/feature1.vue'
import Footer2 from '@/components/block/footer2.vue'
import Hero1 from '@/components/block/hero1.vue'
import Navbar1 from '@/components/block/navbar1.vue'
import Pricing2 from '@/components/block/pricing2.vue'
import Stats8 from '@/components/block/stats8.vue'
import Testimonial10 from '@/components/block/testimonial10.vue'
import TrustStrip1 from '@/components/block/trust-strip1.vue'
import { useSessionStore } from '@/stores/session'

// Sample landing page built from shadcnblocksvue blocks. Tallymint and its figures are fictional.

const session = useSessionStore()
const seePricing = { text: 'See pricing', url: '#pricing' }
// When sign-up is closed, "Sign in" is the only account link, so link to pricing beside it.
const secondaryAction = computed(() => session.secondaryAction ?? seePricing)

const navAuth = computed(() => ({
  login: { title: secondaryAction.value.text, url: secondaryAction.value.url },
  signup: { title: session.primaryAction.text, url: session.primaryAction.url },
}))

const logo = { url: '/app/', src: logoMark, alt: 'Tallymint logo', title: 'Tallymint' }

const menu = [
  {
    title: 'Product',
    url: '#features',
    items: [
      {
        title: 'Global accounts',
        description: 'Hold and convert USD, EUR and GBP in one place',
        icon: Wallet,
        url: '#features',
      },
      {
        title: 'Contractor payouts',
        description: 'Pay people in 60+ countries in a single batch',
        icon: Users,
        url: '#features',
      },
      {
        title: 'Corporate cards',
        description: 'Virtual and physical cards with per-team limits',
        icon: CreditCard,
        url: '#pricing',
      },
      {
        title: 'Currency exchange',
        description: 'Mid-market rates with a flat, visible markup',
        icon: ArrowLeftRight,
        url: '#compare',
      },
    ],
  },
  { title: 'Compare', url: '#compare' },
  { title: 'Pricing', url: '#pricing' },
  { title: 'FAQ', url: '#faq' },
]

const trustItems = [
  {
    icon: ShieldCheck,
    title: 'Funds safeguarded',
    description: 'Segregated accounts at tier-1 banks',
  },
  { icon: LockKeyhole, title: 'SOC 2 Type II', description: 'Independently audited controls' },
  { icon: Landmark, title: 'Regulated', description: 'Licensed e-money institution' },
  { icon: Headset, title: 'Human support', description: 'Real people, 24/7, in 9 languages' },
]

const stats = [
  { id: 'volume', value: '$4.2B', label: 'moved across borders for 9,000+ companies' },
  { id: 'countries', value: '60+', label: 'countries where contractors get paid locally' },
  { id: 'fx', value: '0.35%', label: 'flat markup on top of the mid-market rate' },
  { id: 'speed', value: '92%', label: 'of payouts land the same business day' },
]

const compareRows = [
  {
    feature: 'Currency exchange',
    primary: 'Mid-market rate + 0.35%',
    secondary: '2–4% hidden in the rate',
    secondaryTooltip: {
      title: 'Why it adds up',
      description: 'Banks rarely show their markup: it sits inside the exchange rate they quote.',
    },
  },
  {
    feature: 'International transfer fee',
    primary: 'Free on Scale, $2 on Starter',
    secondary: '$25–$50 per wire',
  },
  {
    feature: 'Opening an account',
    primary: '10 minutes, online',
    secondary: '2–6 weeks, often in a branch',
  },
  {
    feature: 'Payout speed',
    primary: 'Same day to 60+ countries',
    secondary: '2–5 business days',
    secondaryTooltip: {
      title: 'Correspondent banks',
      description: 'Wires often pass through intermediary banks, each adding time and a fee.',
    },
  },
  { feature: 'Currencies you can hold', primary: '30+', secondary: 'Usually one' },
  {
    feature: 'Corporate cards',
    primary: 'Unlimited virtual cards',
    secondary: 'A few physical cards',
  },
]

const plans = computed(() => [
  {
    id: 'starter',
    name: 'Starter',
    description: 'For small teams paying a few contractors',
    monthlyPrice: '$0',
    yearlyPrice: '$0',
    features: [
      { text: 'Accounts in USD, EUR and GBP' },
      { text: '10 contractor payouts a month' },
      { text: '$2 per international transfer' },
      { text: '3 virtual cards' },
    ],
    button: session.primaryAction,
  },
  {
    id: 'scale',
    name: 'Scale',
    description: 'For growing teams paying people worldwide',
    monthlyPrice: '$49',
    yearlyPrice: '$470',
    features: [
      { text: 'Accounts in 30+ currencies' },
      { text: 'Unlimited batch payouts' },
      { text: 'Free international transfers' },
      { text: 'Unlimited cards with team limits' },
    ],
    button: session.primaryAction,
  },
])

const faqs = [
  {
    id: 'safety',
    question: 'Is my money safe?',
    answer:
      "Customer funds are safeguarded: they're held in segregated accounts at tier-1 banks, apart from Tallymint's own money, so they stay protected even if something happens to us.",
  },
  {
    id: 'fx',
    question: 'What does it cost to convert currencies?',
    answer:
      'You get the mid-market rate plus a flat 0.35% markup, shown before you confirm. There are no hidden spreads and no monthly minimums.',
  },
  {
    id: 'countries',
    question: 'Which countries can I pay?',
    answer:
      'Local payouts reach 60+ countries in their own currency, and SWIFT covers most others. You can check any country before you add a contractor.',
  },
  {
    id: 'speed',
    question: 'How fast do payouts arrive?',
    answer:
      'Batches approved before 2 pm UTC go out the same day, and 92% of payouts land that business day. Later batches go out the next morning.',
  },
  {
    id: 'onboarding',
    question: 'How long does opening an account take?',
    answer:
      "Most companies are verified in about 10 minutes. We'll ask for your company registration and details of its directors, all online.",
  },
]

const footerMenu = computed(() => [
  {
    title: 'Product',
    links: [
      { text: 'Global accounts', url: '#features' },
      { text: 'Payouts', url: '#features' },
      { text: 'Compare', url: '#compare' },
      { text: 'Pricing', url: '#pricing' },
    ],
  },
  {
    title: 'Company',
    links: [
      { text: 'About', url: '#' },
      { text: 'Careers', url: '#' },
      { text: 'Security', url: '#faq' },
    ],
  },
  {
    title: 'Resources',
    links: [
      { text: 'Help center', url: '#faq' },
      { text: 'API docs', url: '#' },
      { text: 'Status', url: '#' },
    ],
  },
  { title: 'Get started', links: [session.primaryAction, secondaryAction.value] },
])

const copyright = `© ${new Date().getFullYear()} Tallymint, a fictional company. Sample page built with shadcnblocksvue.`
</script>

<template>
  <div class="min-h-screen bg-background">
    <header class="sticky top-0 z-40 border-b bg-background/80 backdrop-blur-md">
      <Navbar1 :logo="logo" :menu="menu" :auth="navAuth" class="py-3" />
    </header>

    <main>
      <Hero1
        badge="Now paying out to 60+ countries"
        heading="The business account built for global teams"
        description="Hold USD, EUR and GBP, pay contractors anywhere in one batch, and convert at the mid-market rate plus a flat 0.35%. No branch visits, no surprise fees."
        :buttons="{ primary: session.primaryAction, secondary: seePricing }"
        :image="{
          src: heroDashboard,
          alt: 'Tallymint dashboard with balances in three currencies and recent contractor payouts',
        }"
        class="py-20 lg:py-28"
      />

      <TrustStrip1 :items="trustItems" />

      <Stats8
        heading="Trusted with the money that keeps teams running"
        description="Figures from the last 12 months across all Tallymint accounts."
        :link="{ text: 'Read how we keep funds safe', url: '#faq' }"
        :stats="stats"
        class="py-24"
      />

      <Feature1
        id="features"
        title="Pay every contractor in one batch"
        description="Upload a CSV or sync from your HR tool, review amounts in each contractor's currency, and approve once. Tallymint locks the exchange rate for 24 hours and sends local transfers, so people get paid in full."
        :image-src="payoutBatch"
        image-alt="A payout batch of five contractors in five countries, ready to approve"
        :button-primary="{ text: session.primaryAction.text, href: session.primaryAction.url }"
        :button-secondary="{ text: 'Compare with banks', href: '#compare' }"
        class="scroll-mt-20 bg-muted/40 py-24"
      />

      <!-- Compare7 renders no root element of its own, so the anchor id goes on this wrapper. -->
      <div id="compare" class="scroll-mt-20">
        <Compare7
          heading="Tallymint vs. a traditional bank"
          description="What a typical international payment costs, and how long it takes."
          primary-label="Tallymint"
          secondary-label="Traditional bank"
          :rows="compareRows"
          class="py-24"
        />
      </div>

      <Testimonial10
        quote="We pay 140 contractors in 23 countries. Payroll used to take our finance team two days of wires and spreadsheets. With Tallymint it takes twenty minutes, and nobody asks where their money is."
        :author="{
          name: 'Maya Rodriguez',
          role: 'CFO at Northloop',
          avatar: { src: avatarMaya, alt: 'Maya Rodriguez' },
        }"
        class="bg-muted/40 py-24"
      />

      <Pricing2
        id="pricing"
        heading="Simple pricing, no hidden FX"
        description="Start free and upgrade when your team grows. Save 20% with yearly billing."
        :plans="plans"
        class="scroll-mt-20 py-24"
      />

      <Faq1
        id="faq"
        heading="Questions finance teams ask"
        :items="faqs"
        class="scroll-mt-20 bg-muted/40 py-24"
      />

      <Cta10
        heading="Move money across borders in minutes"
        description="Free to start, no card required. Send your first payout today."
        :buttons="{ primary: session.primaryAction, secondary: secondaryAction }"
        class="py-24"
      />
    </main>

    <footer class="border-t">
      <Footer2
        :logo="logo"
        tagline="Business accounts for global teams."
        :menu-items="footerMenu"
        :copyright="copyright"
        :bottom-links="[
          { text: 'Terms', url: '#' },
          { text: 'Privacy', url: '#' },
        ]"
        class="py-16"
      />
    </footer>
  </div>
</template>
