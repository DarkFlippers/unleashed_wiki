---
title: "Pinball0"
description: "Настільний пінбол із фліперами, бамперами та таблицею рекордів."
pack: extra
category: "Games"
appid: "pinball0"
lastUpdated: false
original: ["https://github.com/rdefeo/pinball0", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0"]
---
# Pinball0

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pinball0.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Ігри / Arcade</span>
</div>

Настільний пінбол із фліперами, бамперами та таблицею рекордів.

![Скриншот Pinball0 на Flipper Zero](/pack/screens/pinball0.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Ігри |
| **Підтека** | `Arcade` |
| **Шлях на SD** | `/ext/apps/Games/Arcade/pinball0.fap` |
| **Автор** | Roberto De Feo |
| **Версія** | `0.5.2` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/pinball0) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/rdefeo/pinball0" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Games → Arcade → Pinball0` і виберіть стіл (стандартні та власні JSON-столи зберігаються у `/apps_assets/pinball0/tables`).
- Керування: `OK` запускає кульку, `Left`/`Right` керує фліперами, `Back` повертає в меню або виходить, а `Up` штовхає стіл (макс. 1/с; третій поштовх викликає tilt і втрату кульки, якщо ввімкнено `tilt_detect`).
- Виберіть `SETTINGS` (останній пункт у списку столів), щоб перемикати Sound, LED, Vibration і Debug mode (`Up`/`Down` — навігація, `OK` — перемикання; зберігається у `/data/.pinball0.conf`).
- Меню автоматично закривається після ~2 хвилин бездіяльності для економії заряду.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/rdefeo/pinball0)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pinball0)
- [← Усі застосунки пакетів](/ua/apps/pack/)
