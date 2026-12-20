---
title: "[GPIO] i2c Tools"
description: "Набір інструментів I2C для Flipper Zero."
pack: base
category: "GPIO"
appid: "i2ctools"
lastUpdated: false
original: ["https://github.com/NaejEL/flipperzero-i2ctools", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools"]
---
# [GPIO] i2c Tools

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/i2ctools.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Набір інструментів I2C для Flipper Zero.

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/i2ctools.fap` |
| **Автор** | @NaejEL |
| **Версія** | `1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/i2ctools) |

## Як користуватися

- Підключіть I2C-пристрій із живленням 3.3V до пінів `C0` (`SCL`, пін 16), `C1` (`SDA`, пін 15) і `GND`; якщо рівні напруги невідомі, використайте I2C-ізолятор.
- Відкрийте `Apps → GPIO → [GPIO] i2c Tools`, щоб сканувати адреси, перехоплювати трафік шини або перевіряти підключені I2C-пристрої.

## Примітки пакету

C0 -> SCL / C1 -> SDA / GND -> GND.

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/NaejEL/flipperzero-i2ctools)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/i2ctools)
- [← Усі застосунки пакетів](/ua/apps/pack/)
