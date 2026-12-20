---
title: "MQ-3 Alcometer"
description: "Алкотестер на основі датчика MQ-3 із динамічним калібруванням нуля та шкалою рівня сп’яніння."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Алкотестер на основі датчика MQ-3 із динамічним калібруванням нуля та шкалою рівня сп’яніння.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Автор** | Serjantlk |
| **Версія** | `1.0.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть зовнішній модуль датчика алкоголю MQ-3 до 5V Flipper (пін 1), GND і GPIO (`A7` пін 2 / `C3` пін 7).
- Відкрийте `Apps → GPIO → Sensors → MQ-3 Alcometer`, дочекайтеся завершення динамічного калібрування нуля й перевірте показники видиху за шкалою.
- Результати вимірювань записуються в `/ext/apps_data/alcohol_sensor/measuring.log`.

## Примітки пакету

Алкотестер, працює із зовнішнім модулем датчика алкоголю MQ-3.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/serjantlk/MQ-3-Alcometer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
