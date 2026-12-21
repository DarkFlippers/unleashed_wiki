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

![Скриншот Temp sensors reader на Flipper Zero](/pack/screens/unitemp.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/quen0n/unitemp-flipperzero" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть датчики до `3V3` (`pin 9`) і `GND` (`8`/`11`/`18`): Single/1-Wire `Data` до GPIO (бажано `pin 17` `1W`); SPI `MOSI` `A7`/`2`, `MISO` `A6`/`3`, `SCK` `B3`/`5`, `CS` на GPIO; або I2C.
- Відкрийте `Apps → GPIO → Sensors → Temp sensors reader`, виберіть `Add a new sensor`, задайте `Model`, `Name` і пін або `I2C address`, а потім `Save`.
- Переглядайте наживо температуру, вологість, тиск, CO2, індекс спеки, точку роси та індикатори якості середовища.
- Перемикайте одиниці вимірювання (`°C`/`°F`, `mmHg`/`inHg`/`kPa`/`hPa`) у `Settings`; збережені датчики містяться в `/ext/unitemp/sensors.cfg`.

## Примітки пакету

DHT11/22, DS18B20, BMP280, HTU21x та інші.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/quen0n/unitemp-flipperzero)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Усі застосунки пакетів](/ua/apps/pack/)
