---
title: "Nearby Files"
description: "Файловий менеджер із підтримкою GPS, який відображає файли, відсортовані за відстанню від вашого поточного місцезнаходження."
pack: base
category: "GPIO"
appid: "nearby_files"
lastUpdated: false
original: ["https://github.com/Stichoza/flipper-nearby-files", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files"]
---
# Nearby Files

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nearby_files.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Файловий менеджер із підтримкою GPS, який відображає файли, відсортовані за відстанню від вашого поточного місцезнаходження.

![Скриншот Nearby Files на Flipper Zero](/pack/screens/nearby_files.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `GPS` |
| **Шлях на SD** | `/ext/apps/GPIO/GPS/nearby_files.fap` |
| **Автор** | Stichoza |
| **Версія** | `1.8` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/nearby_files) |

## Як користуватися

- Відкрийте `Apps → GPIO → GPS → Nearby Files` і виберіть `UART module (NMEA)` або `Companion app (RPC)` разом із відповідною швидкістю обміну.
- Для UART GPS підключіть `3.3V` (пін 9), `GND` (пін 11), `TX 13` до GPS RX і `RX 14` до GPS TX (у разі нестабільності задайте `Listen UART` значення `None`).
- Переглядайте файли `.sub`, `.nfc`, `.rfid` і `.ibtn` із геомітками, відсортовані за відстанню, та натискайте на будь-який запис для запуску в рідному застосунку.

## Примітки пакету

З опцією додавання до файлу та налаштуваннями швидкості передачі (baudrate) GPS.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/apps/nearby-files)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Stichoza/flipper-nearby-files)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nearby_files)
- [← Усі застосунки пакетів](/ua/apps/pack/)
