---
title: "Channel Scanner"
description: "Сканує діапазон 2,4 ГГц для аналізу завантаженості каналів."
pack: extra
category: "GPIO"
appid: "nrf24channelscanner"
lastUpdated: false
original: ["https://github.com/htotoo/NRF24ChannelScanner", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner"]
---
# Channel Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24channelscanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Сканує діапазон 2,4 ГГц для аналізу завантаженості каналів.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Автор** | htotoo |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/nrf24channelscanner) |

## Як користуватися

- Підключіть модуль nRF24L01+ до SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (пін 6) і за потреби 5V (пін 1).
- Відкрийте `Apps → GPIO → NRF24 → Channel Scanner`, щоб бачити поточну завантаженість каналів у спектрі 2.4 GHz.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/htotoo/NRF24ChannelScanner)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Усі застосунки пакетів](/ua/apps/pack/)
