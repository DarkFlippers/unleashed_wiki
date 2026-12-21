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

![Скриншот NRF24 Scanner на Flipper Zero](/pack/screens/nrf24_scanner.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Автор** | vad7 |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/vad7/nrf24scan" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть модуль nRF24L01+ до GPIO Flipper: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ залиште непідключеним; додайте конденсатор 3.3–10 мкФ між VCC/GND у разі нестабільності).
- Відкрийте `Apps → GPIO → NRF24 → NRF24 Scanner`; він запускається в режимі `sniff`, шукаючи валідні пакети Enhanced ShockBurst або сирі пакети (макс. 23 байти RAW-даних).
- Використовуйте `Up`/`Down` для навігації меню, `Left`/`Right` для зміни параметрів (1/2-байтний CRC, ESB, мін. розмір) або перегляду списку, коротке `OK` для вибору режиму й довге `OK` для додаткових дій.
- Виявлені адреси та логи зберігаються у `.txt`-файлах в `/ext/nrf24scan` і можуть бути повторно надіслані.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/vad7/nrf24scan)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Усі застосунки пакетів](/ua/apps/pack/)
