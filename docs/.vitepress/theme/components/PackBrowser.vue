<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import { useData, useRoute } from 'vitepress'

interface PackAppItem {
  id: string
  name: string
  pack: 'base' | 'extra'
  cat: string
  catSlug: string
  sub: string
  author: string
  ver: string
  desc: string
  hasScreen: boolean
  hasIcon: boolean
  catalog: string
}

interface PackLocaleData {
  ui: {
    allPacks: string
    basePack: string
    extraPack: string
    searchPlaceholder: string
    showingCount: string
    noResults: string
    resetFilters: string
    onlyWithScreenshots: string
    allCategories: string
    categories: Record<string, string>
  }
  apps: PackAppItem[]
}

const { localeIndex } = useData()
const route = useRoute()

const data = ref<PackLocaleData | null>(null)
const loading = ref(true)
const packFilter = ref<'all' | 'base' | 'extra'>('all')
const catFilter = ref<string>('all')
const query = ref<string>('')
const onlyScreens = ref<boolean>(false)

const langCode = computed(() => (localeIndex.value === 'root' ? 'en' : localeIndex.value))
const basePrefix = computed(() => (localeIndex.value === 'root' ? '' : `/${localeIndex.value}`))

const loaders: Record<string, () => Promise<{ default: PackLocaleData }>> = {
  en: () => import('../../data/pack-index.en.json'),
  ru: () => import('../../data/pack-index.ru.json'),
  ua: () => import('../../data/pack-index.ua.json'),
  de: () => import('../../data/pack-index.de.json'),
  fr: () => import('../../data/pack-index.fr.json'),
  es: () => import('../../data/pack-index.es.json'),
  it: () => import('../../data/pack-index.it.json'),
  hr: () => import('../../data/pack-index.hr.json'),
}

async function loadLocale() {
  loading.value = true
  const code = langCode.value
  const loader = loaders[code] || loaders.en
  try {
    const mod = await loader()
    data.value = mod.default
  } finally {
    loading.value = false
  }
}

function readQueryFromUrl() {
  if (typeof window === 'undefined') return
  const params = new URLSearchParams(window.location.search)
  const p = params.get('pack')
  packFilter.value = p === 'base' || p === 'extra' ? p : 'all'
  catFilter.value = params.get('cat') || 'all'
  query.value = params.get('q') || ''
  onlyScreens.value = params.get('screen') === '1'
}

function syncUrl() {
  if (typeof window === 'undefined') return
  const params = new URLSearchParams()
  if (packFilter.value !== 'all') params.set('pack', packFilter.value)
  if (catFilter.value !== 'all') params.set('cat', catFilter.value)
  if (query.value.trim()) params.set('q', query.value.trim())
  if (onlyScreens.value) params.set('screen', '1')
  const qs = params.toString()
  const next = window.location.pathname + (qs ? `?${qs}` : '')
  if (next !== window.location.pathname + window.location.search) {
    window.history.replaceState(null, '', next)
  }
}

watch(langCode, loadLocale, { immediate: true })
watch(() => route.path, readQueryFromUrl)

function onRouteSignal() {
  readQueryFromUrl()
}

function onSidebarClick(e: MouseEvent) {
  const target = e.target as HTMLElement | null
  const link = target?.closest?.('a[href*="/apps/pack/"]') as HTMLAnchorElement | null
  if (link) {
    setTimeout(readQueryFromUrl, 0)
  }
}

onMounted(() => {
  readQueryFromUrl()
  window.addEventListener('popstate', onRouteSignal)
  window.addEventListener('ul-route-change', onRouteSignal)
  document.addEventListener('click', onSidebarClick)
})

onUnmounted(() => {
  if (typeof window !== 'undefined') {
    window.removeEventListener('popstate', onRouteSignal)
    window.removeEventListener('ul-route-change', onRouteSignal)
    document.removeEventListener('click', onSidebarClick)
  }
})

// React to VitePress sidebar link clicks that only change search params on the same path
if (typeof window !== 'undefined') {
  watch([packFilter, catFilter, query, onlyScreens], syncUrl)
}

const apps = computed(() => data.value?.apps ?? [])
const ui = computed(() => data.value?.ui)

const baseCount = computed(() => apps.value.filter((a) => a.pack === 'base').length)
const extraCount = computed(() => apps.value.filter((a) => a.pack === 'extra').length)
const screenCount = computed(() => apps.value.filter((a) => a.hasScreen).length)

const categoryOrder = [
  'Sub-GHz', 'NFC', 'RFID', 'Infrared', 'iButton',
  'GPIO', 'Bluetooth', 'USB', 'Tools', 'Media', 'Games'
]

const categories = computed(() => {
  const inPack = packFilter.value === 'all'
    ? apps.value
    : apps.value.filter((a) => a.pack === packFilter.value)
  const map = new Map<string, { name: string; slug: string; count: number }>()
  for (const a of inPack) {
    const cur = map.get(a.cat)
    if (cur) cur.count++
    else map.set(a.cat, { name: a.cat, slug: a.catSlug, count: 1 })
  }
  return categoryOrder
    .map((name) => map.get(name))
    .filter((x): x is { name: string; slug: string; count: number } => !!x)
})

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase()
  return apps.value.filter((a) => {
    if (packFilter.value !== 'all' && a.pack !== packFilter.value) return false
    if (catFilter.value !== 'all' && a.catSlug !== catFilter.value) return false
    if (onlyScreens.value && !a.hasScreen) return false
    if (q) {
      const hay = `${a.name} ${a.id} ${a.desc} ${a.author} ${a.cat} ${a.sub}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    return true
  })
})

const showingText = computed(() => {
  if (!ui.value) return ''
  return ui.value.showingCount
    .replace('{shown}', String(filtered.value.length))
    .replace('{total}', String(apps.value.length))
})

function catLabel(name: string) {
  return ui.value?.categories?.[name] || name
}

function resetFilters() {
  packFilter.value = 'all'
  catFilter.value = 'all'
  query.value = ''
  onlyScreens.value = false
}
</script>

<template>
  <div class="ul-pack-browser" v-if="data && ui">
    <div class="ul-pack-toolbar">
      <div class="ul-pack-tabs" role="tablist">
        <button
          type="button"
          class="ul-pack-tab"
          :class="{ active: packFilter === 'all' }"
          @click="packFilter = 'all'"
        >
          {{ ui.allPacks }} <span>{{ apps.length }}</span>
        </button>
        <button
          type="button"
          class="ul-pack-tab"
          :class="{ active: packFilter === 'base' }"
          @click="packFilter = 'base'"
        >
          {{ ui.basePack }} <span>{{ baseCount }}</span>
        </button>
        <button
          type="button"
          class="ul-pack-tab"
          :class="{ active: packFilter === 'extra' }"
          @click="packFilter = 'extra'"
        >
          {{ ui.extraPack }} <span>{{ extraCount }}</span>
        </button>
      </div>

      <div class="ul-pack-search-row">
        <input
          v-model="query"
          type="search"
          class="ul-pack-search"
          :placeholder="ui.searchPlaceholder"
          :aria-label="ui.searchPlaceholder"
        />
        <label class="ul-pack-toggle">
          <input type="checkbox" v-model="onlyScreens" />
          <span>{{ ui.onlyWithScreenshots }} ({{ screenCount }})</span>
        </label>
      </div>

      <div class="ul-pack-cats">
        <button
          type="button"
          class="ul-pack-chip"
          :class="{ active: catFilter === 'all' }"
          @click="catFilter = 'all'"
        >
          {{ ui.allCategories }}
        </button>
        <button
          v-for="c in categories"
          :key="c.slug"
          type="button"
          class="ul-pack-chip"
          :class="{ active: catFilter === c.slug }"
          @click="catFilter = catFilter === c.slug ? 'all' : c.slug"
        >
          {{ catLabel(c.name) }} <em>{{ c.count }}</em>
        </button>
      </div>

      <div class="ul-pack-meta-bar">
        <span>{{ showingText }}</span>
        <button
          v-if="packFilter !== 'all' || catFilter !== 'all' || query || onlyScreens"
          type="button"
          class="ul-pack-reset"
          @click="resetFilters"
        >
          {{ ui.resetFilters }}
        </button>
      </div>
    </div>

    <div v-if="filtered.length" class="ul-pack-grid">
      <a
        v-for="app in filtered"
        :key="app.id"
        class="ul-pack-card"
        :href="`${basePrefix}/apps/pack/${app.id}`"
      >
        <div class="ul-pack-card-head">
          <span v-if="app.hasIcon" class="ul-pack-icon-chip">
            <img :src="`/pack/icons/${app.id}.png`" alt="" width="10" height="10" loading="lazy" />
          </span>
          <span class="ul-pack-card-title">{{ app.name }}</span>
          <span class="ul-pack-badge" :class="app.pack">
            {{ app.pack === 'base' ? ui.basePack : ui.extraPack }}
          </span>
        </div>

        <div v-if="app.hasScreen" class="ul-pack-card-screen">
          <img
            :src="`/pack/screens/${app.id}.png`"
            :alt="app.name"
            loading="lazy"
          />
        </div>
        <div v-else class="ul-pack-card-screen ul-pack-card-placeholder">
          <span v-if="app.hasIcon" class="ul-pack-placeholder-icon">
            <img :src="`/pack/icons/${app.id}.png`" alt="" width="10" height="10" loading="lazy" />
          </span>
          <span class="ul-pack-placeholder-name">{{ app.name }}</span>
        </div>

        <p class="ul-pack-card-desc">{{ app.desc }}</p>

        <div class="ul-pack-card-foot">
          <span class="ul-pack-cat-pill">
            {{ catLabel(app.cat) }}<template v-if="app.sub"> / {{ app.sub }}</template>
          </span>
          <span v-if="app.author" class="ul-pack-card-author">{{ app.author }}</span>
        </div>
      </a>
    </div>

    <div v-else class="ul-pack-empty">
      <p>{{ ui.noResults }}</p>
      <button type="button" class="ul-pack-reset" @click="resetFilters">
        {{ ui.resetFilters }}
      </button>
    </div>
  </div>
</template>
