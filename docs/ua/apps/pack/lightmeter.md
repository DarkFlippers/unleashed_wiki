---
title: "Lightmeter"
description: "Експонометр для фотографії."
pack: base
category: "GPIO"
appid: "lightmeter"
lastUpdated: false
original: ["https://github.com/oleksiikutuzov/flipperzero-lightmeter", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter"]
---
# Lightmeter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lightmeter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Експонометр для фотографії.

![Скриншот Lightmeter на Flipper Zero](/pack/screens/lightmeter.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/lightmeter.fap` |
| **Автор** | Oleksii Kutuzov |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/lightmeter) |

## Як користуватися

- Підключіть I2C-датчик освітленості BH1750 або MAX44009 до `3.3V`, `GND`, `C0` (`SCL`) і `C1` (`SDA`) (звіртеся з `Help and Pinout`).
- Відкрийте `Apps → GPIO → Sensors → Lightmeter` і виберіть свій `Sensor`, `I2C address` та `Resolution`.
- Налаштуйте `ISO`, `ND factor` і `Diffusion dome` для розрахунку експозиції або ввімкніть `Lux meter only` для вимірювання в люксах.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/oleksiikutuzov/flipperzero-lightmeter)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/lightmeter)
- [← Усі застосунки пакетів](/ua/apps/pack/)
