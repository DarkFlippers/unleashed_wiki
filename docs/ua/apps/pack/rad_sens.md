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

- Підключіть зовнішній модуль датчика радіації RadSens до I2C-пінів Flipper (`C0` SCL / `C1` SDA).
- Відкрийте `Apps → GPIO → Sensors → Radiation Sensor`, щоб відстежувати рівень радіації в реальному часі.

## Примітки пакету

працює з модулем RadSens.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/sionyx/flipper_radsens)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/radsens)
- [← Усі застосунки пакетів](/ua/apps/pack/)
