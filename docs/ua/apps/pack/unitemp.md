---
title: "Temp sensors reader"
description: "Універсальний зчитувач датчиків температури."
pack: base
category: "GPIO"
appid: "unitemp"
lastUpdated: false
original: ["https://github.com/quen0n/unitemp-flipperzero", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp"]
---
# Temp sensors reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/unitemp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Універсальний зчитувач датчиків температури.

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/unitemp.fap` |
| **Автор** | Quenon |
| **Версія** | `2.2` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/unitemp) |

## Як користуватися

- Підключіть підтримуваний цифровий датчик (DHT11/22, DS18B20, BMP280, HTU21x тощо) через I2C, SPI, 1-Wire або налаштовуваний пін GPIO.
- Відкрийте `Apps → GPIO → Sensors → Temp sensors reader`, виберіть `Add a new sensor`, задайте `Model`, `Name` і пін або `I2C address`, а потім натисніть `Save`.
- Змінюйте одиниці температури й тиску в `Settings`; конфігурація датчиків зберігається у `/ext/unitemp/sensors.cfg`.

## Примітки пакету

DHT11/22, DS18B20, BMP280, HTU21x та інші.

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/quen0n/unitemp-flipperzero)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Усі застосунки пакетів](/ua/apps/pack/)
