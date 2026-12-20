---
title: "[J305] Geiger Counter"
description: "Працює з лічильником Гейгера J305 на зовнішній платі."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Працює з лічильником Гейгера J305 на зовнішній платі.

![Скриншот [J305] Geiger Counter на Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Автор** | @nmrr |
| **Версія** | `1.5` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/flipper_geiger) |

## Як користуватися

- Підключіть зовнішню плату лічильника Гейгера J305 до `5V` (пін 1), `GND` та імпульсного входу `A7` (пін 2).
- Відкрийте `Apps → GPIO → Sensors → [J305] Geiger Counter`, щоб переглядати поточні показники; логи з мітками часу зберігаються як `/ext/geiger-*.csv`.

## Примітки пакету

працює із зовнішнім модулем!

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/nmrr/flipperzero-geigercounter)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_geiger)
- [← Усі застосунки пакетів](/ua/apps/pack/)
