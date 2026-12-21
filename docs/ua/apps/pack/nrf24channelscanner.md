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

![Скриншот Channel Scanner на Flipper Zero](/pack/screens/nrf24channelscanner.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Автор** | htotoo |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/nrf24channelscanner) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/htotoo/NRF24ChannelScanner" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть модуль nRF24L01+: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ не підключається; додайте конденсатор 3.3–10 мкФ між VCC/GND при збоях).
- Відкрийте `Apps → GPIO → NRF24 → Channel Scanner`, коротко натисніть `OK` для запуску/зупинки проходу або утримуйте `OK` для безперервного сканування до зупинки.
- Після зупинки натискайте `Left`/`Right` для перегляду частот каналів (коротке натискання — крок 1, довге — крок 10); кнопками `Up`/`Down` змінюйте час перебування на каналі (рекомендовано `150 us`).
- Утримуйте `Back` для виходу.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/htotoo/NRF24ChannelScanner)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Усі застосунки пакетів](/ua/apps/pack/)
