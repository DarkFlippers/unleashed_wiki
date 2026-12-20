---
title: "NRF24 Scanner"
description: "Сканування каналів nRF24L01+ на частоті 2,4 ГГц для виявлення активних бездротових пристроїв і логування їхніх адрес."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Сканування каналів nRF24L01+ на частоті 2,4 ГГц для виявлення активних бездротових пристроїв і логування їхніх адрес.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Автор** | vad7 |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть радіомодуль nRF24L01+ до SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (пін 6) і за потреби 5V (пін 1).
- Відкрийте `Apps → GPIO → NRF24 → NRF24 Scanner`, щоб сканувати канали 2.4 GHz у пошуках активних передавачів nRF24.
- Виявлені адреси зберігаються як `.txt`-файли в `/ext/nrf24scan`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/vad7/nrf24scan)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Усі застосунки пакетів](/ua/apps/pack/)
