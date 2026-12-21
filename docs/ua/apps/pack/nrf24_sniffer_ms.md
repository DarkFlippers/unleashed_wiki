---
title: "Sniffer MS"
description: "Перехоплення пакетів бездротових клавіатур і мишей на 2,4 ГГц за допомогою зовнішнього радіомодуля nRF24L01+."
pack: extra
category: "GPIO"
appid: "nrf24_sniffer_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms"]
---
# Sniffer MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Перехоплення пакетів бездротових клавіатур і мишей на 2,4 ГГц за допомогою зовнішнього радіомодуля nRF24L01+.

![Скриншот Sniffer MS на Flipper Zero](/pack/screens/nrf24_sniffer_ms.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24_sniffer_ms.fap` |
| **Автор** | bolknote |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/hangman) |

## Як користуватися

- Підключіть модуль nRF24L01+ до SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) і `B2` (пін 6).
- Відкрийте `Apps → GPIO → NRF24 → Sniffer MS`, щоб перехоплювати пакети бездротових клавіатур і мишей 2.4 GHz.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Усі застосунки пакетів](/ua/apps/pack/)
