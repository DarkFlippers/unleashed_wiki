---
title: "Radiation Sensor"
description: "Работает с внешним модулем дозиметра RadSens."
pack: extra
category: "GPIO"
appid: "rad_sens"
lastUpdated: false
original: ["https://github.com/sionyx/flipper_radsens", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens"]
---
# Radiation Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rad_sens.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Работает с внешним модулем дозиметра RadSens.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/rad_sens.fap` |
| **Автор** | @sionyx |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/radsens) |

## Как пользоваться

- Подключите внешний модуль датчика радиации RadSens к контактам I2C Flipper (`C0` SCL / `C1` SDA).
- Откройте `Apps → GPIO → Sensors → Radiation Sensor`, чтобы отслеживать уровень радиации в реальном времени.

## Заметки пака

Работает с модулем RadSens.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/sionyx/flipper_radsens)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/radsens)
- [← Все приложения паков](/ru/apps/pack/)
