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

- Помістіть Ducky `.txt`-скрипти у `/ext/badusb` і відкрийте `Apps → USB → BadUSB MSC`, щоб запускати BadUSB разом з ізольованим диском FAT16 USB Mass Storage.
- У налаштуваннях задайте `Connection`, `Keyboard Layout (global)` (`.kl`), `Storage Name`, USB-дескриптори (`Set Manufacturer/Product Name`) або параметри BLE.
- Керуйте файлами на ізольованому диску FAT16 через вбудований файловий менеджер; дані застосунку зберігаються у `/ext/apps_data/badusb_msc`.

## Примітки пакету

Композитний USB HID BadUSB + ізольований диск FAT16 USB Mass Storage із вбудованим файловим менеджером. Виправлення RAM/OOM, стабільності USB HID/MSC, повторного монтування FAT16, `assets/layouts` та налаштування імені накопичувача від @xMasterX.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Усі застосунки пакетів](/ua/apps/pack/)
