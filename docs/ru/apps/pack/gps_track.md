---
title: "GPS Track"
description: "GPS NMEA-трекер с отображением пройденного маршрута (breadcrumb navigation)."
pack: extra
category: "GPIO"
appid: "gps_track"
lastUpdated: false
original: ["https://github.com/xumbax/GPS-Track", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track"]
---
# GPS Track

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_track.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

GPS NMEA-трекер с отображением пройденного маршрута (breadcrumb navigation).

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `GPS` |
| **Путь на SD** | `/ext/apps/GPIO/GPS/gps_track.fap` |
| **Автор** | xumbax |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите внешний NMEA GPS-приёмник к UART Flipper (`TX` 13 / `RX` 14) и 5V (контакт 1).
- Откройте `Apps → GPIO → GPS → GPS Track` для просмотра текущих координат GPS и навигации по треку; данные сохраняются в `/ext/apps_data`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/xumbax/GPS-Track)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Все приложения паков](/ru/apps/pack/)
