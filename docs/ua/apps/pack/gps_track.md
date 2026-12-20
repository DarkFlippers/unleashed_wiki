---
title: "GPS Track"
description: "GPS NMEA-трекер із навігацією за пройденим маршрутом."
pack: extra
category: "GPIO"
appid: "gps_track"
lastUpdated: false
original: ["https://github.com/xumbax/GPS-Track", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track"]
---
# GPS Track

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_track.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

GPS NMEA-трекер із навігацією за пройденим маршрутом.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `GPS` |
| **Шлях на SD** | `/ext/apps/GPIO/GPS/gps_track.fap` |
| **Автор** | xumbax |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть зовнішній NMEA GPS-приймач до UART Flipper (`TX` 13 / `RX` 14) і 5V (пін 1).
- Відкрийте `Apps → GPIO → GPS → GPS Track`, щоб переглядати поточні GPS-координати й орієнтуватися за треком; дані зберігаються в `/ext/apps_data`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/xumbax/GPS-Track)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Усі застосунки пакетів](/ua/apps/pack/)
