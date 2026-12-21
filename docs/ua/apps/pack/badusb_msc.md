---
title: "BadUSB MSC"
description: "Скрипти BadUSB та ізольований USB-накопичувач (Mass Storage)."
pack: extra
category: "USB"
appid: "badusb_msc"
lastUpdated: false
original: ["https://github.com/ZombieDolphin/BadUSB_MSC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc"]
---
# BadUSB MSC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/badusb_msc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Скрипти BadUSB та ізольований USB-накопичувач (Mass Storage).

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | USB |
| **Шлях на SD** | `/ext/apps/USB/badusb_msc.fap` |
| **Автор** | ZombieDolphin |
| **Версія** | `0.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/ZombieDolphin/BadUSB_MSC" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Розмістіть DuckyScript-скрипти `.txt` у `/ext/badusb` і відкрийте `Apps → USB → BadUSB MSC`, щоб запустити HID-клавіатуру разом із постійним віртуальним диском FAT16 на 8 МіБ (`drive.img`, мітка `BADUSBMSC` у Windows).
- У `BadUSB` виберіть скрипт і налаштуйте розкладку клавіатури (55 розкладок `.kl` встановлюються автоматично без перезапису власних), USB-ідентифікатори або транспорт USB/BLE HID (MSC-диск працює лише через USB).
- У `Files` переглядайте й керуйте локальними файлами на ізольованому томі FAT16; дані застосунку зберігаються в `/ext/apps_data/badusb_msc`.
- Безпечно виймайте `BADUSBMSC` на хості перед закриттям застосунку або від'єднанням USB, щоб уникнути пошкодження віртуального диска.

## Примітки пакету

Композитний USB HID BadUSB + ізольований диск FAT16 USB Mass Storage із вбудованим файловим менеджером. Виправлення RAM/OOM, стабільності USB HID/MSC, повторного монтування FAT16, `assets/layouts` та налаштування імені накопичувача від @xMasterX.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Усі застосунки пакетів](/ua/apps/pack/)
