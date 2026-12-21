// Auto-generates the sidebar from the file system.
// Page order inside a section = frontmatter `order` (then title).
// Section index page = <section>/index.md.
import fs from 'node:fs'
import path from 'node:path'
import type { DefaultTheme } from 'vitepress'
import { SECTIONS } from './i18n/sections'
import type { LocaleStrings } from './i18n'

const DOCS = path.resolve(__dirname, '..')
const PACK_META_FILE = path.resolve(__dirname, 'data/pack-meta.json')

interface PackMeta {
  total: number
  base: number
  extra: number
  categories: { name: string; slug: string; count: number }[]
  ui: Record<string, {
    packSection: string
    allPacks: string
    basePack: string
    extraPack: string
    backToApps: string
    categoriesTitle: string
    categories: Record<string, string>
  }>
}

function loadPackMeta(): PackMeta | null {
  try {
    return JSON.parse(fs.readFileSync(PACK_META_FILE, 'utf8')) as PackMeta
  } catch {
    return null
  }
}

function front(file: string): Record<string, string> {
  const src = fs.readFileSync(file, 'utf8')
  const m = src.match(/^---\r?\n([\s\S]*?)\r?\n---/)
  const fm: Record<string, string> = {}
  if (m) for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^(\w+):\s*(.*)$/)
    if (kv) fm[kv[1]] = kv[2].replace(/^['"]|['"]$/g, '')
  }
  if (!fm.title) fm.title = (src.match(/^#\s+(.+)$/m) || [])[1] || path.basename(file, '.md')
  return fm
}

export function buildSidebar(loc: LocaleStrings): DefaultTheme.SidebarItem[] {
  const base = loc.prefix ? `/${loc.prefix}/` : '/'
  const packMeta = loadPackMeta()
  const packUi = packMeta?.ui?.[loc.code] ?? packMeta?.ui?.en

  return SECTIONS.flatMap((sec) => {
    const dir = path.join(DOCS, loc.prefix, sec)
    if (!fs.existsSync(dir)) return []
    const pages: DefaultTheme.SidebarItem[] = fs.readdirSync(dir)
      .filter((f) => f.endsWith('.md') && f !== 'index.md')
      .map((f) => ({ f, fm: front(path.join(dir, f)) }))
      .filter((p) => p.fm.sidebar !== 'false')
      .sort((a, b) => (+a.fm.order || 999) - (+b.fm.order || 999) || a.fm.title.localeCompare(b.fm.title))
      .map((p) => ({ text: p.fm.sidebarTitle || p.fm.title, link: `${base}${sec}/${p.f.replace(/\.md$/, '')}` }))

    // Add collapsible App Packs subcategory at the top of the Apps section without cluttering default items
    if (sec === 'apps' && packMeta && packUi) {
      pages.unshift({
        text: `${packUi.packSection} (${packMeta.total})`,
        link: `${base}apps/pack/`,
        collapsed: true,
        items: [
          { text: `${packUi.basePack} (${packMeta.base})`, link: `${base}apps/pack/?pack=base` },
          { text: `${packUi.extraPack} (${packMeta.extra})`, link: `${base}apps/pack/?pack=extra` },
          ...packMeta.categories.map((c) => ({
            text: `${packUi.categories[c.name] || c.name} (${c.count})`,
            link: `${base}apps/pack/?cat=${c.slug}`
          }))
        ]
      })
    }

    const hasIndex = fs.existsSync(path.join(dir, 'index.md'))
    return [{
      text: loc.sections[sec], collapsed: false,
      ...(hasIndex ? { link: `${base}${sec}/` } : {}),
      items: pages
    }]
  })
}

/**
 * Dedicated compact sidebar for /apps/pack/* pages.
 * Keeps generated HTML pages small (~30 KB instead of ~230 KB) while giving
 * fast access to Base/Extra packs, all 11 categories, and back to main Apps.
 */
export function buildPackSidebar(loc: LocaleStrings): DefaultTheme.SidebarItem[] {
  const base = loc.prefix ? `/${loc.prefix}/` : '/'
  const packMeta = loadPackMeta()
  const packUi = packMeta?.ui?.[loc.code] ?? packMeta?.ui?.en
  if (!packMeta || !packUi) return buildSidebar(loc)

  return [
    {
      text: packUi.packSection,
      collapsed: false,
      link: `${base}apps/pack/`,
      items: [
        { text: packUi.backToApps, link: `${base}apps/` },
        { text: `${packUi.allPacks} (${packMeta.total})`, link: `${base}apps/pack/` },
        { text: `${packUi.basePack} (${packMeta.base})`, link: `${base}apps/pack/?pack=base` },
        { text: `${packUi.extraPack} (${packMeta.extra})`, link: `${base}apps/pack/?pack=extra` }
      ]
    },
    {
      text: packUi.categoriesTitle,
      collapsed: false,
      items: packMeta.categories.map((c) => ({
        text: `${packUi.categories[c.name] || c.name} (${c.count})`,
        link: `${base}apps/pack/?cat=${c.slug}`
      }))
    }
  ]
}
