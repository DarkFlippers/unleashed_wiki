---
title: "[PMSx003] Airmon"
description: "Зчитувач датчиків якості повітря Plantower PMSx003."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Зчитувач датчиків якості повітря Plantower PMSx003.

![Скриншот [PMSx003] Airmon на Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Автор** | 3cky |
| **Версія** | `1.4` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/airmon) |

## Як користуватися

- Підключіть датчик Plantower PMS5003/PMS7003/PMS9003: пін 1 (5V) Flipper → 5V, пін 11 → GND, пін 13 (TX) → RX датчика, пін 14 (RX) → TX датчика.
- Відкрийте `Apps → GPIO → Sensors → [PMSx003] Airmon`, щоб подати живлення 5V на GPIO і переглядати показники якості повітря через UART.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/3cky/flipperzero-airmon)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/airmon)
- [← Усі застосунки пакетів](/ua/apps/pack/)
