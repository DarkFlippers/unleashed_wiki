---
title: "Weather Station"
description: "Прийом метеоданих із широкого спектра підтримуваних бездротових датчиків Sub-1GHz."
pack: base
category: "Sub-GHz"
appid: "weather_station"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station"]
---
# Weather Station

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/weather_station.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Прийом метеоданих із широкого спектра підтримуваних бездротових датчиків Sub-1GHz.

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Sub-GHz |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/Sub-GHz/Sensors/weather_station.fap` |
| **Версія** | `2.2` |
| **Офіційний каталог** | [Офіційний (OFW)](https://lab.flipper.net/apps/weather_station) |

## Як користуватися

- Відкрийте `Apps → Sub-GHz → Sensors → Weather Station` і виберіть `Read Weather Station`, щоб приймати сигнали найближчих Sub-GHz метеодатчиків.
- Налаштуйте `Frequency`, `Hopping` і `Modulation` (внутрішній чи зовнішній CC1101) або скористайтеся `Lock Keyboard` під час тривалого моніторингу.
- Виберіть `Read RAW File`, щоб декодувати метеопакети зі збереженого RAW-запису `.sub` у `/ext/subghz`.

## Примітки пакету

Додано підтримку зовнішнього радіомодуля та читання RAW-файлів (декодування датчиків із збереженого Sub-GHz RAW-запису) від @Lechnio.

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/weather_station)
- [← Усі застосунки пакетів](/ua/apps/pack/)
