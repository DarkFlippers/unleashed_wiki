---
title: "[INA2xx] INA Meter"
description: "Приложение для считывания показаний датчиков TI INAxxx."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Приложение для считывания показаний датчиков TI INAxxx.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Автор** | cepetr |
| **Версия** | `0.8` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/ina_meter) |

## Как пользоваться

- Откройте `Apps → GPIO → Sensors → [INA2xx] INA Meter` и проверьте `Wiring info`, чтобы подключить датчик TI INA2xx по I2C (`C0` SCL / `C1` SDA).
- Настройте `Sensor Type`, `I2C Address`, `Shunt Resistor`, `V Precision`, `I Precision` и `Averaging` (сохраняются в `/ext/apps_data/ina_meter/config.ini`).
- Отслеживайте напряжение, ток и мощность на экране в реальном времени.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/cepetr/flipper-tina)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Все приложения паков](/ru/apps/pack/)
