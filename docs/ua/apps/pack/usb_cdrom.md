---
title: "USB CD-ROM"
description: "Емулює USB CD/DVD-ROM привід із .iso-образів на SD-карті."
pack: extra
category: "USB"
appid: "usb_cdrom"
lastUpdated: false
original: ["https://github.com/piersroberts/flippercd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom"]
---
# USB CD-ROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_cdrom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Емулює USB CD/DVD-ROM привід із .iso-образів на SD-карті.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | USB |
| **Шлях на SD** | `/ext/apps/USB/usb_cdrom.fap` |
| **Автор** | piersroberts |
| **Версія** | `0.1.2` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/piersroberts/flippercd" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Розмістіть звичайні `.iso`-образи із секторами по 2048 байт розміром до 4 ГБ на SD-карті (`.bin`/`.cue`, `.nrg`, `.mdf` та аудіо-CD не підтримуються).
- Відкрийте `Apps → USB → USB CD-ROM`, за потреби перевизначте `Disc type` (образи >912 МБ типово визначаються як DVD-ROM), виберіть `Insert disc` і підключіться через USB.
- Натисніть `OK`, щоб вийняти диск (або утримуйте `OK` для примусового виймання, коли BIOS/DOS встановив `Locked`), натисніть `OK` ще раз для гарячої заміни `.iso` і `Back` для відключення.
- Щоб завантажити ПК, спершу виберіть `.iso`, підключіть напряму в задній USB-порт (без хабів) і виберіть `USB CDROM` або `USB CD/DVD` у меню завантаження.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/piersroberts/flippercd)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom)
- [← Усі застосунки пакетів](/ua/apps/pack/)
