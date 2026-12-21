---
title: "[NMEA] GPS"
description: "Працює з GPS-модулями через UART за протоколом NMEA."
pack: base
category: "GPIO"
appid: "gps_nmea"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-gps", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart"]
---
# [NMEA] GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_nmea.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Працює з GPS-модулями через UART за протоколом NMEA.

![Скриншот [NMEA] GPS на Flipper Zero](/pack/screens/gps_nmea.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `GPS` |
| **Шлях на SD** | `/ext/apps/GPIO/GPS/gps_nmea.fap` |
| **Автор** | @ezod & @xMasterX |
| **Версія** | `1.5` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/gps_nmea) |

## Як користуватися

- Підключіть GPS-модуль NMEA 0183 до `3.3V` (пін 9), `GND` (пін 11), `TX` (пін 13) і `RX` (пін 14), а потім відкрийте `Apps → GPIO → GPS → [NMEA] GPS`.
- Утримуйте `Up` для перемикання швидкості UART (`4800`–`115200`, типово `9600`), а `Right` — для перемикання швидкості між вузлами та км/год.
- Натисніть `OK`, щоб увімкнути або вимкнути постійне підсвічування, та утримуйте `Back` для виходу.

## Примітки пакету

Працює з модулем `NMEA 0183` через UART (піни 13TX, 14RX, GND на Flipper).

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/gpio/gps)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/ezod/flipperzero-gps)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gps_nmea)
- [← Усі застосунки пакетів](/ua/apps/pack/)
