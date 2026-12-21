---
title: "ATM player"
description: "Музичний плеєр ATM із гри Arduventure."
pack: extra
category: "Media"
appid: "atm"
lastUpdated: false
original: ["https://github.com/apfxtech/FlipperATM", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM"]
---
# ATM player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/atm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Медіа / Players</span>
</div>

Музичний плеєр ATM із гри Arduventure.

![Скриншот ATM player на Flipper Zero](/pack/screens/atm.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Медіа |
| **Підтека** | `Players` |
| **Шлях на SD** | `/ext/apps/Media/Players/atm.fap` |
| **Автор** | @apfxtech |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/apfxtech/FlipperATM" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Media → Players → ATM player`, щоб відтворювати 4-канальні чиптюн-треки ATMsynth.
- Розмістіть текстові файли треків `.atm` (DSL) у `/ext/apps_assets/ATM/`; плеєр компілює їх у байткод ATM під час завантаження.
- Синтаксис треку використовує `ATM1`, необов'язковий `NAME`, `ENTRY a b c d`, `TRACK ... ENDTRACK` і `END` (із коментарями `#`, `NOTE 0..63`, `DELAY`, циклами, темпом/гучністю/вібрато та сирими байтами `DB`).
- Керуйте відтворенням за допомогою хрестовини й `OK` та натисніть `Back` для виходу.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/apfxtech/FlipperATM)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM)
- [← Усі застосунки пакетів](/ua/apps/pack/)
