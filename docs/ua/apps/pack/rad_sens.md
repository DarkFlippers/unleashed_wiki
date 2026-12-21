---
title: "Radiation Sensor"
description: "Працює із зовнішнім модулем дозиметра RadSens."
pack: extra
category: "GPIO"
appid: "rad_sens"
lastUpdated: false
original: ["https://github.com/sionyx/flipper_radsens", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens"]
---
# Radiation Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rad_sens.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Працює із зовнішнім модулем дозиметра RadSens.

![Скриншот Radiation Sensor на Flipper Zero](/pack/screens/rad_sens.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/rad_sens.fap` |
| **Автор** | @sionyx |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/radsens) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/sionyx/flipper_radsens" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть модуль дозиметра RadSens із трубкою Гейгера до I2C-пінів Flipper (`C0` SCL / `C1` SDA) і відкрийте `Apps → GPIO → Sensors → Radiation Sensor`.
- Натисніть `Up`, щоб увімкнути або вимкнути віброімпульс на кожну зафіксовану частинку, `Right` для переходу в режим графіка (Plot Mode) і `Left` для повернення в режим вимірювань.
- RadSens продовжує рахувати частинки, поки подано живлення, а застосунок зберігає накопичені показники між запусками.

## Примітки пакету

працює з модулем RadSens.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/sionyx/flipper_radsens)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/radsens)
- [← Усі застосунки пакетів](/ua/apps/pack/)
