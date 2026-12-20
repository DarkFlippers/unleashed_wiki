---
title: "MQ-3 Alcometer"
description: "Алкотестер на базе датчика MQ-3 с динамической калибровкой нуля и шкалой степени опьянения."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Алкотестер на базе датчика MQ-3 с динамической калибровкой нуля и шкалой степени опьянения.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Автор** | Serjantlk |
| **Версия** | `1.0.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите внешний датчик алкоголя MQ-3 к 5V Flipper (контакт 1), GND и GPIO (`A7` контакт 2 / `C3` контакт 7).
- Откройте `Apps → GPIO → Sensors → MQ-3 Alcometer`, дождитесь завершения динамической калибровки нуля и проверьте показания выдоха по шкале.
- Результаты измерений записываются в `/ext/apps_data/alcohol_sensor/measuring.log`.

## Заметки пака

Алкотестер, работает с внешним модулем датчика алкоголя MQ-3.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/serjantlk/MQ-3-Alcometer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Все приложения паков](/ru/apps/pack/)
