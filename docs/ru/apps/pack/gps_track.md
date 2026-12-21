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

![Скриншот GPS Track на Flipper Zero](/pack/screens/gps_track.png)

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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/xumbax/GPS-Track" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите GPS-модуль NMEA 0183 к GPIO Flipper: `VCC` → контакт `9` (`3.3V`), `GND` → контакт `11`, GPS `TX` → контакт `14` (`RX`) и опционально GPS `RX` → контакт `13` (`TX`).
- Откройте `Apps → GPIO → GPS → GPS Track` для просмотра координат, скорости, курса, высоты, спутников и местного времени; светодиод мигает красным (нет сигнала), синим (сигнал без фиксации) или зелёным (фиксация).
- Используйте `Breadcrumbs (CRUMBS)` для автозаписи точек (через 1 мин после фиксации, затем каждые 10 мин / ≥50 м) и возврата назад по стрелке и светодиоду (зелёный <15°, жёлтый/голубой 15–45°, пурпурный/синий 45–90°, красный >90°).
- Поддерживает измерение площади (до 30 адаптивных вершин в v2.0) или дамп NMEA для диагностики (v1.0); данные сохраняются в `/ext/apps_data`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/xumbax/GPS-Track)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Все приложения паков](/ru/apps/pack/)
