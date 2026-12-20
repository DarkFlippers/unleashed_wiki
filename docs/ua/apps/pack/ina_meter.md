---
title: "[INA2xx] INA Meter"
description: "Застосунок для зчитування показників із датчиків TI INAxxx."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Застосунок для зчитування показників із датчиків TI INAxxx.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Автор** | cepetr |
| **Версія** | `0.8` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/ina_meter) |

## Як користуватися

- Відкрийте `Apps → GPIO → Sensors → [INA2xx] INA Meter` і перегляньте `Wiring info`, щоб підключити датчик TI INA2xx через I2C (`C0` SCL / `C1` SDA).
- Налаштуйте `Sensor Type`, `I2C Address`, `Shunt Resistor`, `V Precision`, `I Precision` і `Averaging` (зберігається в `/ext/apps_data/ina_meter/config.ini`).
- Відстежуйте поточні показники напруги, струму та потужності на екрані.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/cepetr/flipper-tina)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Усі застосунки пакетів](/ua/apps/pack/)
