---
title: "Weather Station"
description: "Приём погодных данных с широкого спектра беспроводных Sub-1GHz датчиков."
pack: base
category: "Sub-GHz"
appid: "weather_station"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station"]
---
# Weather Station

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/weather_station.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Приём погодных данных с широкого спектра беспроводных Sub-1GHz датчиков.

![Скриншот Weather Station на Flipper Zero](/pack/screens/weather_station.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/Sub-GHz/Sensors/weather_station.fap` |
| **Версия** | `2.2` |
| **Официальный каталог** | [Официальное (OFW)](https://lab.flipper.net/apps/weather_station) |

## Как пользоваться

- Откройте `Apps → Sub-GHz → Sensors → Weather Station` и выберите `Read Weather Station` для приёма данных с ближайших Sub-GHz метеодатчиков.
- Настройте `Frequency`, `Hopping` и `Modulation` (встроенный или внешний CC1101) или включите `Lock Keyboard` для длительного автономного приёма.
- Выберите `Read RAW File`, чтобы декодировать метеопакеты из сохранённого RAW-захвата `.sub` в `/ext/subghz`.

## Заметки пака

Добавлена поддержка внешнего радиомодуля и чтение RAW-файлов (декодирование датчиков из сохранённых Sub-GHz RAW-записей) от @Lechnio.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/weather_station)
- [← Все приложения паков](/ru/apps/pack/)
