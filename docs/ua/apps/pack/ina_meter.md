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

![Скриншот [INA2xx] INA Meter на Flipper Zero](/pack/screens/ina_meter.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/cepetr/flipper-tina" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть I2C-датчик TI `INA219`, `INA226` або `INA228` до `C0` (`SCL`, пін 16) і `C1` (`SDA`, пін 15) (перевірте `Wiring info` у застосунку).
- Відкрийте `Apps → GPIO → Sensors → [INA2xx] INA Meter`; натисніть `Left` для налаштувань (`Sensor Type`, `I2C Address`, `Shunt`, `V/I Precision`, `Averaging` у `/ext/apps_data/ina_meter/config.ini`) і `Back` для шкали вимірювань.
- Утримуйте `Down` на екрані вимірювань для швидкого перемикання між двома номіналами шунтового резистора без повторного входу в налаштування.
- Вибирайте пресети точності `Low`/`Medium`/`High`/`Max` (`Averaging` `256`/`1024` на INA226/INA228) і записуйте CSV-логи з часовими мітками в `/ext/apps_data/ina_meter/logs/`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/cepetr/flipper-tina)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Усі застосунки пакетів](/ua/apps/pack/)
