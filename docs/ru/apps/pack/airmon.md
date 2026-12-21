---
title: "[PMSx003] Airmon"
description: "Чтение показаний датчиков качества воздуха Plantower PMSx003."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Чтение показаний датчиков качества воздуха Plantower PMSx003.

![Скриншот [PMSx003] Airmon на Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Автор** | 3cky |
| **Версия** | `1.4` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/airmon) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/3cky/flipperzero-airmon" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите датчик Plantower `PMS5003`/`PMS7003`/`PMS9003`: контакт 1 Flipper (`5V`) → контакт 1 датчика (`5V`), контакт 11 (`GND`) → контакт 2 (`GND`), контакт 13 (`TX`) → контакт 4 (`RX`), контакт 14 (`RX`) → контакт 5 (`TX`).
- Откройте `Apps → GPIO → Sensors → [PMSx003] Airmon`, чтобы подать 5V на GPIO и отслеживать концентрации PM1.0/PM2.5/PM10 и расчётный индекс AQI в реальном времени.
- Нажимайте `Left`/`Right` для переключения между режимами PM и AQI; светодиод Flipper мигает при каждом замере цветом, соответствующим текущему AQI.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/3cky/flipperzero-airmon)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/airmon)
- [← Все приложения паков](/ru/apps/pack/)
