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

![Скриншот [INA2xx] INA Meter на Flipper Zero](/pack/screens/ina_meter.png)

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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/cepetr/flipper-tina" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите I2C-датчик TI `INA219`, `INA226` или `INA228` к `C0` (`SCL`, контакт 16) и `C1` (`SDA`, контакт 15) (см. `Wiring info` в приложении).
- Откройте `Apps → GPIO → Sensors → [INA2xx] INA Meter`; нажмите `Left` для настройки (`Sensor Type`, `I2C Address`, `Shunt`, `V/I Precision`, `Averaging` в `/ext/apps_data/ina_meter/config.ini`) и `Back` для возврата к шкале.
- Удерживайте `Down` на экране измерений, чтобы быстро переключаться между двумя значениями шунта без входа в настройки.
- Выбирайте пресеты точности `Low`/`Medium`/`High`/`Max` (`Averaging` `256`/`1024` на INA226/INA228) и записывайте CSV-логи с метками времени в `/ext/apps_data/ina_meter/logs/`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/cepetr/flipper-tina)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Все приложения паков](/ru/apps/pack/)
