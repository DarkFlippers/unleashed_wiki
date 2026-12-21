---
title: "[MH-Z19] CO2 sensor"
description: "Измерение концентрации CO2 в реальном времени (в ppm) с инфракрасного газового датчика MH-Z19 / MH-Z19B по UART."
pack: extra
category: "GPIO"
appid: "mh_z19"
lastUpdated: false
original: ["https://github.com/meshchaninov/flipper-zero-mh-z19", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19"]
---
# [MH-Z19] CO2 sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mh_z19.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Измерение концентрации CO2 в реальном времени (в ppm) с инфракрасного газового датчика MH-Z19 / MH-Z19B по UART.

![Скриншот [MH-Z19] CO2 sensor на Flipper Zero](/pack/screens/mh_z19.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/mh_z19.fap` |
| **Автор** | meshchaninov |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/mh_z19) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/meshchaninov/flipper-zero-mh-z19" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите датчик CO2 MH-Z19 или MH-Z19B к GPIO Flipper: `5V` (контакт 1) → `5V`, `GND` (контакт 8) → `GND` и `A6` (контакт 3) → `PWM`.
- Откройте `Apps → GPIO → Sensors → [MH-Z19] CO2 sensor`, чтобы считывать концентрацию CO2 в ppm в реальном времени.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/meshchaninov/flipper-zero-mh-z19)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mh_z19)
- [← Все приложения паков](/ru/apps/pack/)
