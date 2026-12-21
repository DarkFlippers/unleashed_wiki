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

![Скриншот [GPIO] i2c Tools на Flipper Zero](/pack/screens/i2ctools.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/i2ctools.fap` |
| **Автор** | @NaejEL |
| **Версія** | `1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/i2ctools) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/NaejEL/flipperzero-i2ctools" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть I2C-пристрій із живленням `3.3V` до `C0` (`SCL`, пін 16), `C1` (`SDA`, пін 15) і `GND`; якщо рівень логіки пристрою невідомий, використайте I2C-ізолятор на кшталт `ISO1541`.
- Відкрийте `Apps → GPIO → [GPIO] i2c Tools`, щоб запускати `Scanner` (пошук адрес периферії), `Sender` (надсилання команд і читання відповідей) або перехоплення трафіку шини.

## Примітки пакету

C0 -> SCL / C1 -> SDA / GND -> GND.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/NaejEL/flipperzero-i2ctools)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/i2ctools)
- [← Усі застосунки пакетів](/ua/apps/pack/)
