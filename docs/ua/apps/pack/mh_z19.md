---
title: "[MH-Z19] CO2 sensor"
description: "Зчитування концентрації CO2 у реальному часі (ppm) з інфрачервоного газового датчика MH-Z19 / MH-Z19B через UART."
pack: extra
category: "GPIO"
appid: "mh_z19"
lastUpdated: false
original: ["https://github.com/meshchaninov/flipper-zero-mh-z19", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19"]
---
# [MH-Z19] CO2 sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mh_z19.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Зчитування концентрації CO2 у реальному часі (ppm) з інфрачервоного газового датчика MH-Z19 / MH-Z19B через UART.

![Скриншот [MH-Z19] CO2 sensor на Flipper Zero](/pack/screens/mh_z19.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/mh_z19.fap` |
| **Автор** | meshchaninov |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/mh_z19) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/meshchaninov/flipper-zero-mh-z19" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть датчик CO2 MH-Z19 або MH-Z19B до GPIO Flipper: `5V` (пін 1) → `5V`, `GND` (пін 8) → `GND` і `A6` (пін 3) → `PWM`.
- Відкрийте `Apps → GPIO → Sensors → [MH-Z19] CO2 sensor`, щоб зчитувати концентрацію CO2 у ppm на екрані в реальному часі.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/meshchaninov/flipper-zero-mh-z19)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mh_z19)
- [← Усі застосунки пакетів](/ua/apps/pack/)
