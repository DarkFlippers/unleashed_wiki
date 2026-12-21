#!/usr/bin/env node
/**
 * Generate Pack Apps index, data JSONs, and per-app Markdown pages across all 8 locales.
 *
 * Inputs:
 *   scripts/pack-apps/raw-apps.json
 *   scripts/pack-apps/i18n/<locale>.json (en, ru, ua, de, fr, es, it, hr)
 *   docs/public/pack/screens/<appid>.png (detected live on disk)
 *   docs/public/pack/icons/<appid>.png (detected live on disk)
 *
 * Outputs:
 *   docs/.vitepress/data/pack-meta.json
 *   docs/.vitepress/data/pack-index.<locale>.json
 *   docs/[<locale>/]apps/pack/index.md
 *   docs/[<locale>/]apps/pack/<appid>.md
 */
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const ROOT = path.resolve(__dirname, '../..')
const DOCS = path.join(ROOT, 'docs')
const DATA_DIR = path.join(DOCS, '.vitepress/data')
const SCREENS_DIR = path.join(DOCS, 'public/pack/screens')
const ICONS_DIR = path.join(DOCS, 'public/pack/icons')

const LOCALES = [
  { code: 'en', prefix: '' },
  { code: 'ru', prefix: 'ru' },
  { code: 'ua', prefix: 'ua' },
  { code: 'de', prefix: 'de' },
  { code: 'fr', prefix: 'fr' },
  { code: 'es', prefix: 'es' },
  { code: 'it', prefix: 'it' },
  { code: 'hr', prefix: 'hr' },
]

const CATEGORY_ORDER = [
  'Sub-GHz', 'NFC', 'RFID', 'Infrared', 'iButton',
  'GPIO', 'Bluetooth', 'USB', 'Tools', 'Media', 'Games',
]

function yamlEscape(s) {
  return JSON.stringify(String(s ?? ''))
}

function mdCellEscape(s) {
  return String(s ?? '').replace(/\|/g, '\\|').replace(/\r?\n/g, ' ').trim()
}

function formatInstallHtml(template) {
  const eBadge = '<span class="ul-build-tag ul-build-e">e</span>'
  const cBadge = '<span class="ul-build-tag ul-build-c">c</span>'
  const releasesLink = '[xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest)'
  return String(template || '')
    .replaceAll('{e}', eBadge)
    .replaceAll('{c}', cBadge)
    .replaceAll('{releases}', releasesLink)
}
function htmlEscape(s) {
  return String(s ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
}

const USAGE_HEADINGS = {
  en: 'How to use',
  ru: 'Как пользоваться',
  ua: 'Як користуватися',
  de: 'Verwendung',
  fr: 'Utilisation',
  es: 'Cómo usarla',
  it: 'Come usarla',
  hr: 'Kako koristiti',
}

function loadLocaleJson(code) {
  const file = path.join(__dirname, 'i18n', `${code}.json`)
  if (!fs.existsSync(file)) {
    throw new Error(`Missing locale file: ${file}`)
  }
  return JSON.parse(fs.readFileSync(file, 'utf8'))
}

function loadUsageJson(code) {
  const file = path.join(__dirname, 'i18n', `usage.${code}.json`)
  if (fs.existsSync(file)) {
    return JSON.parse(fs.readFileSync(file, 'utf8'))
  }
  const enFile = path.join(__dirname, 'i18n', 'usage.en.json')
  return fs.existsSync(enFile) ? JSON.parse(fs.readFileSync(enFile, 'utf8')) : {}
}

function main() {
  const rawApps = JSON.parse(fs.readFileSync(path.join(__dirname, 'raw-apps.json'), 'utf8'))
  const enLocale = loadLocaleJson('en')
  const enUsage = loadUsageJson('en')
  const upstreamSrcPath = path.join(__dirname, 'upstream-sources.json')
  const upstreamSources = fs.existsSync(upstreamSrcPath)
    ? JSON.parse(fs.readFileSync(upstreamSrcPath, 'utf8'))
    : {}

  // Refresh hasScreen / hasIcon dynamically from disk so newly captured screenshots appear immediately
  const apps = rawApps.map((a) => ({
    ...a,
    hasScreen: fs.existsSync(path.join(SCREENS_DIR, `${a.appid}.png`)),
    hasIcon: fs.existsSync(path.join(ICONS_DIR, `${a.appid}.png`)),
  }))

  const baseCount = apps.filter((a) => a.pack === 'base').length
  const extraCount = apps.filter((a) => a.pack === 'extra').length
  const screenCount = apps.filter((a) => a.hasScreen).length

  const catCounts = new Map()
  for (const a of apps) {
    const cur = catCounts.get(a.category)
    if (cur) cur.count++
    else catCounts.set(a.category, { name: a.category, slug: a.categorySlug, count: 1 })
  }
  const categories = CATEGORY_ORDER.map((c) => catCounts.get(c)).filter(Boolean)

  fs.mkdirSync(DATA_DIR, { recursive: true })

  const packMeta = {
    total: apps.length,
    base: baseCount,
    extra: extraCount,
    screens: screenCount,
    categories,
    ui: {},
  }

  for (const loc of LOCALES) {
    const locData = loc.code === 'en' ? enLocale : loadLocaleJson(loc.code)
    const locUsage = loc.code === 'en' ? enUsage : loadUsageJson(loc.code)
    const usageHeading = locData.ui?.usageHeading || USAGE_HEADINGS[loc.code] || USAGE_HEADINGS.en
    const ui = { ...enLocale.ui, ...(locData.ui || {}) }
    ui.categories = { ...enLocale.ui.categories, ...(locData.ui?.categories || {}) }

    packMeta.ui[loc.code] = {
      packSection: ui.packSection,
      allPacks: ui.allPacks,
      basePack: ui.basePack,
      extraPack: ui.extraPack,
      backToApps: ui.backToApps,
      categoriesTitle: ui.categoriesTitle,
      categories: ui.categories,
    }

    const basePrefix = loc.prefix ? `/${loc.prefix}` : ''
    const outDir = path.join(DOCS, loc.prefix, 'apps/pack')
    fs.mkdirSync(outDir, { recursive: true })

    // Clean stale generated .md files
    const validFiles = new Set(['index.md', ...apps.map((a) => `${a.appid}.md`)])
    for (const f of fs.readdirSync(outDir)) {
      if (f.endsWith('.md') && !validFiles.has(f)) {
        fs.unlinkSync(path.join(outDir, f))
      }
    }

    // Write Pack Browser data JSON for this locale
    const indexItems = apps.map((a) => {
      const tr = locData.apps?.[a.appid] || enLocale.apps[a.appid] || { desc: '', notes: '' }
      return {
        id: a.appid,
        name: a.name,
        pack: a.pack,
        cat: a.category,
        catSlug: a.categorySlug,
        sub: a.subcategory,
        author: a.author,
        ver: a.version,
        desc: tr.desc || enLocale.apps[a.appid]?.desc || '',
        hasScreen: a.hasScreen,
        hasIcon: a.hasIcon,
        catalog: a.catalogBadge,
      }
    })

    fs.writeFileSync(
      path.join(DATA_DIR, `pack-index.${loc.code}.json`),
      JSON.stringify({
        ui: {
          allPacks: ui.allPacks,
          basePack: ui.basePack,
          extraPack: ui.extraPack,
          searchPlaceholder: ui.searchPlaceholder,
          showingCount: ui.showingCount,
          noResults: ui.noResults,
          resetFilters: ui.resetFilters,
          onlyWithScreenshots: ui.onlyWithScreenshots,
          allCategories: ui.allCategories,
          categories: ui.categories,
        },
        apps: indexItems,
      }),
      'utf8'
    )

    // Write pack directory index.md
    const intro = ui.browserIntro
      .replace('{total}', String(apps.length))
      .replace('{base}', String(baseCount))
      .replace('{extra}', String(extraCount))

    const indexMd = [
      '---',
      `title: ${yamlEscape(ui.browserTitle)}`,
      `description: ${yamlEscape(intro)}`,
      'aside: false',
      'lastUpdated: false',
      '---',
      `# ${ui.browserTitle}`,
      '',
      intro,
      '',
      '<PackBrowser />',
      '',
    ].join('\n')
    fs.writeFileSync(path.join(outDir, 'index.md'), indexMd, 'utf8')

    // Write per-app small pages
    for (const a of apps) {
      const tr = locData.apps?.[a.appid] || enLocale.apps[a.appid] || { desc: '', notes: '' }
      const desc = (tr.desc || enLocale.apps[a.appid]?.desc || '').trim()
      const notes = (tr.notes || '').trim()
      const packLabel = a.pack === 'base' ? ui.basePack : ui.extraPack
      const catLabel = ui.categories[a.category] || a.category
      const sdPath = a.subcategory
        ? `/ext/apps/${a.category}/${a.subcategory}/${a.appid}.fap`
        : `/ext/apps/${a.category}/${a.appid}.fap`

      const catalogText = {
        official: ui.catalogOfficial,
        ufw: ui.catalogUfw,
        author: ui.catalogAuthor,
        none: ui.catalogNone,
      }[a.catalogBadge] || ui.catalogNone

      const packSourceUrl = `https://github.com/xMasterX/all-the-plugins/tree/dev/${a.sourceDir}`
      const originals = []
      if (a.repoUrl && a.repoUrl.startsWith('http')) originals.push(a.repoUrl)
      originals.push(packSourceUrl)

      const lines = [
        '---',
        `title: ${yamlEscape(a.name)}`,
        `description: ${yamlEscape(desc)}`,
        `pack: ${a.pack}`,
        `category: ${yamlEscape(a.category)}`,
        `appid: ${yamlEscape(a.appid)}`,
        'lastUpdated: false',
        `original: [${originals.map((u) => yamlEscape(u)).join(', ')}]`,
        '---',
        `# ${a.name}`,
        '',
        '<div class="ul-pack-app-meta">',
      ]

      if (a.hasIcon) {
        lines.push(`  <span class="ul-pack-icon-chip"><img src="/pack/icons/${a.appid}.png" alt="" width="10" height="10" /></span>`)
      }
      lines.push(`  <span class="ul-pack-badge ${a.pack}">${htmlEscape(packLabel)}</span>`)
      lines.push(`  <span class="ul-pack-cat-pill">${htmlEscape(catLabel)}${a.subcategory ? ` / ${htmlEscape(a.subcategory)}` : ''}</span>`)
      lines.push('</div>', '', desc, '')

      if (a.hasScreen) {
        const alt = ui.screenAlt.replace('{name}', a.name)
        lines.push(`![${alt}](/pack/screens/${a.appid}.png)`, '')
      }

      lines.push(
        '| | |',
        '|---|---|',
        `| **${mdCellEscape(ui.fieldPack)}** | ${mdCellEscape(packLabel)} |`,
        `| **${mdCellEscape(ui.fieldCategory)}** | ${mdCellEscape(catLabel)} |`
      )
      if (a.subcategory) {
        lines.push(`| **${mdCellEscape(ui.fieldSubcategory)}** | \`${mdCellEscape(a.subcategory)}\` |`)
      }
      lines.push(`| **${mdCellEscape(ui.fieldPath)}** | \`${sdPath}\` |`)
      if (a.author) {
        lines.push(`| **${mdCellEscape(ui.fieldAuthor)}** | ${mdCellEscape(a.author)} |`)
      }
      if (a.version) {
        lines.push(`| **${mdCellEscape(ui.fieldVersion)}** | \`${mdCellEscape(a.version)}\` |`)
      }
      if (a.catalogUrl) {
        lines.push(`| **${mdCellEscape(ui.fieldCatalog)}** | [${mdCellEscape(catalogText)}](${a.catalogUrl}) |`)
      } else {
        lines.push(`| **${mdCellEscape(ui.fieldCatalog)}** | ${mdCellEscape(catalogText)} |`)
      }
      lines.push('')

      const howto = locUsage[a.appid] || enUsage[a.appid]
      if (Array.isArray(howto) && howto.length) {
        lines.push(`## ${usageHeading}`, '')
        const upstreamSrc = upstreamSources[a.appid]
        if (upstreamSrc && ui.manualSourceNote) {
          const noteHtml = ui.manualSourceNote.replace(
            /\[([^\]]+)\]\(\{url\}\)/g,
            `<a href="${htmlEscape(upstreamSrc)}" target="_blank" rel="noopener">$1</a>`
          )
          lines.push(`<p class="ul-pack-manual-src">${noteHtml}</p>`, '')
        }
        for (const step of howto) {
          lines.push(`- ${String(step).trim()}`)
        }
        lines.push('')
      }

      if (notes) {
        lines.push(`## ${ui.notesHeading}`, '', notes, '')
      }

      if (a.wikiPage) {
        // Ensure target exists in this locale (fallback to EN if missing)
        const targetRel = a.wikiPage.replace(/^\//, '') + '.md'
        const localizedExists = fs.existsSync(path.join(DOCS, loc.prefix, targetRel))
        const targetHref = localizedExists ? `${basePrefix}${a.wikiPage}` : a.wikiPage
        lines.push(`## ${ui.guideHeading}`, '', `- [${ui.guideLinkText}](${targetHref})`, '')
      }

      const installLine = formatInstallHtml(a.pack === 'base' ? ui.installBase : ui.installExtra)
      lines.push(
        `## ${ui.installHeading}`,
        '',
        '<div class="ul-pack-install-box">',
        '',
        installLine,
        '',
        '</div>',
        '',
        `## ${ui.linksHeading}`,
        ''
      )
      if (a.repoUrl && a.repoUrl.startsWith('http')) {
        lines.push(`- [${ui.linkUpstream}](${a.repoUrl})`)
      }
      lines.push(`- [${ui.linkPackSource}](${packSourceUrl})`)
      if (a.catalogUrl) {
        lines.push(`- [${ui.linkCatalog}](${a.catalogUrl})`)
      }
      lines.push(`- [${ui.backToPack}](${basePrefix}/apps/pack/)`, '')

      fs.writeFileSync(path.join(outDir, `${a.appid}.md`), lines.join('\n'), 'utf8')
    }
  }

  fs.writeFileSync(path.join(DATA_DIR, 'pack-meta.json'), JSON.stringify(packMeta, null, 2) + '\n', 'utf8')
  console.log(
    `Generated ${apps.length} app pages x ${LOCALES.length} locales = ${apps.length * LOCALES.length} pages (+ ${LOCALES.length} index pages). Screenshots: ${screenCount}/${apps.length}.`
  )
}

main()
