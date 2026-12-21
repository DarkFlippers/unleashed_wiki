---
title: "NRF24 Batch"
description: "Пакетне виконання команд сканування, сніфінгу та ін’єкції nRF24L01+ зі скриптів на SD-карті."
pack: extra
category: "GPIO"
appid: "nrf24_batch"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch"]
---
# NRF24 Batch

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_batch.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Пакетне виконання команд сканування, сніфінгу та ін’єкції nRF24L01+ зі скриптів на SD-карті.

![Скриншот NRF24 Batch на Flipper Zero](/pack/screens/nrf24_batch.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24_batch.fap` |
| **Автор** | bolknote |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/hangman) |

## Як користуватися

- Підключіть модуль nRF24L01+ до SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (пін 6) і за потреби 5V (пін 1).
- Помістіть пакетні `.txt`-скрипти команд у `/ext/nrf24batch`.
- Відкрийте `Apps → GPIO → NRF24 → NRF24 Batch` і виберіть скрипт для автоматизованого сканування, сніфінгу або ін'єкції.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Усі застосунки пакетів](/ua/apps/pack/)
