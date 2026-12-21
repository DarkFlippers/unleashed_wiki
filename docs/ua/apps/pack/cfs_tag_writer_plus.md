---
title: "CFS Tag Writer+"
description: "Читання, запис і клонування NFC-міток котушок філаменту CFS."
pack: extra
category: "NFC"
appid: "cfs_tag_writer_plus"
lastUpdated: false
original: ["https://github.com/BaniMun/cfs-tag-writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus"]
---
# CFS Tag Writer+

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/cfs_tag_writer_plus.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Читання, запис і клонування NFC-міток котушок філаменту CFS.

![Скриншот CFS Tag Writer+ на Flipper Zero](/pack/screens/cfs_tag_writer_plus.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/cfs_tag_writer_plus.fap` |
| **Автор** | BaniMun |
| **Версія** | `1.5` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/cfs_tag_writer_plus) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/BaniMun/cfs-tag-writer" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → CFS Tag Writer+` і прикладіть мітку котушки Creality CFS — або будь-яку перезаписувану мітку `MIFARE Classic 1K` — до задньої панелі Flipper.
- Використовуйте `Reading tags` для перегляду бренду, матеріалу, кольору, ваги, довжини, серійного номера, UID і 48-байтного ASCII+hex вмісту `Raw / Details`.
- Використовуйте `Writing tags` (`brand → material → color → weight`, 240 іменованих відтінків кольорів), `Clone & Edit`, `Dual tag (x2)` (із підказкою заміни для обох міток котушки) або `Erasing`.
- Керуйте збереженими стандартними `.nfc`-мітками та шаблонами в `Saved Tags` і `Template` у каталозі `/ext/apps_data/cfs_tag_writer_plus`.

## Примітки пакету

Читання, запис, клонування та стирання NFC-міток котушок філаменту CFS — вибір бренду/матеріалу/кольору/ваги, бібліотека збережених міток і багаторазові шаблони котушок.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/BaniMun/cfs-tag-writer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/cfs_tag_writer_plus)
- [← Усі застосунки пакетів](/ua/apps/pack/)
