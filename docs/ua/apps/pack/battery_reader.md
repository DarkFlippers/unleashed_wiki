---
title: "I2C BMS Reader"
description: "Зчитувач і сервісний інструмент SBS-акумуляторів із контролерами TI BQ30/BQ40."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Зчитувач і сервісний інструмент SBS-акумуляторів із контролерами TI BQ30/BQ40.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Автор** | gazirov |
| **Версія** | `0.4.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть інтерфейс SMBus/I2C розумної батареї TI BQ30/BQ40 до пінів Flipper `C0` (пін 16, SCL), `C1` (пін 15, SDA) і GND.
- Відкрийте `Apps → GPIO → I2C BMS Reader`, щоб зчитувати параметри батареї SBS і виконувати сервісні операції.

## Примітки пакету

Зчитувач/сервісний інструмент SBS-акумуляторів для контролерів TI BQ30/BQ40 (через I2C).

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/gazirov/battery_reader)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Усі застосунки пакетів](/ua/apps/pack/)
