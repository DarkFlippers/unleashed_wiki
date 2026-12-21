---
title: "USB Floppy"
description: "Емулює USB-дисковод гнучких дисків (UFI) з образу дискети 720K або 1.44M."
pack: extra
category: "USB"
appid: "usb_floppy"
lastUpdated: false
original: ["https://github.com/piersroberts/flipperfloppy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy"]
---
# USB Floppy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_floppy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Емулює USB-дисковод гнучких дисків (UFI) з образу дискети 720K або 1.44M.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | USB |
| **Шлях на SD** | `/ext/apps/USB/usb_floppy.fap` |
| **Автор** | piersroberts |
| **Версія** | `0.1.3` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/piersroberts/flipperfloppy" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Розмістіть `.img`-образи дискет точного розміру (`1,474,560` байт для 1.44M або `737,280` байт для 720K) на SD-карті.
- Відкрийте `Apps → USB → USB Floppy`, задайте `Transport` (спершу `CBI`, або `Bulk-Only`, якщо BIOS його не бачить) і `Write protect` (лише читання), потім виберіть `Select disk image`.
- Щоб завантажити старіший ПК, спершу завантажте образ, підключіть напряму в задній USB-порт (без хабів), увімкніть USB legacy support і виберіть `USB-FDD` або `USB Floppy`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/piersroberts/flipperfloppy)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy)
- [← Усі застосунки пакетів](/ua/apps/pack/)
