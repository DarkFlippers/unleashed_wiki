---
title: "NRF24 Tool"
description: "Утиліта для роботи з nRF24L01."
pack: extra
category: "GPIO"
appid: "nrf24tool"
lastUpdated: false
original: ["https://github.com/OuinOuin74/nrf24tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool"]
---
# NRF24 Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Утиліта для роботи з nRF24L01.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24tool.fap` |
| **Автор** | S. Terrier |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть модуль nRF24L01+ до SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) і `B2` (пін 6).
- Відкрийте `Apps → GPIO → NRF24 → NRF24 Tool` і виберіть `Reception`, `Emission`, `Sniffer` або `Bad Mouse`.
- Списки адрес, налаштування та логи RX/TX зберігаються в `/ext/apps_data/nrf24tool/`; `Bad Mouse` використовує `.txt`-скрипти й `.kl`-розкладки з `/ext/badusb`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/OuinOuin74/nrf24tool)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Усі застосунки пакетів](/ua/apps/pack/)
