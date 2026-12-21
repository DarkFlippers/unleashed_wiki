---
title: "Theme Manager"
description: "Керування темами анімацій дельфіна із SD-карти."
pack: extra
category: "Tools"
appid: "theme_manager"
lastUpdated: false
original: ["https://github.com/Hoasker/flipper-theme-manager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager"]
---
# Theme Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/theme_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти</span>
</div>

Керування темами анімацій дельфіна із SD-карти.

![Скриншот Theme Manager на Flipper Zero](/pack/screens/theme_manager.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Шлях на SD** | `/ext/apps/Tools/theme_manager.fap` |
| **Автор** | Hoasker |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/theme_manager) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Hoasker/flipper-theme-manager" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Розмістіть папки тем у `/ext/animation_packs/` (Pack `[P]` із `manifest.txt`, Anim Pack `[A]` із `Anims/` або Single `[S]` із `meta.txt` + `frame_*.bm`).
- Відкрийте `Apps → Tools → Theme Manager`, щоб переглядати анімовані прев'ю, розмір і перевірку коректності (невалідні пакети позначаються `[!P]` і не застосовуються).
- Натисніть `Up` на екрані Info теми, щоб додати/прибрати з обраного (`*`), видалити непотрібні пакети або застосувати тему в `/ext/dolphin/`.
- Застосування автоматично створює резервну копію `/ext/dolphin/` і запускає 5-секундний відлік до перезавантаження (виберіть `Later` для скасування); для відкату скористайтеся `Restore Previous`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Hoasker/flipper-theme-manager)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/theme_manager)
- [← Усі застосунки пакетів](/ua/apps/pack/)
