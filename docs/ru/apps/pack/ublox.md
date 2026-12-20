---
title: "u-blox GPS"
description: "Отображение и журналирование данных с GPS-модулей u-blox через I2C."
pack: extra
category: "GPIO"
appid: "ublox"
lastUpdated: false
original: ["https://github.com/liamhays/ublox", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox"]
---
# u-blox GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ublox.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Отображение и журналирование данных с GPS-модулей u-blox через I2C.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `GPS` |
| **Путь на SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Автор** | liamur |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/ublox) |

## Как пользоваться

- Откройте `Apps → GPIO → GPS → u-blox GPS` и проверьте `Wiring` для подключения GPS-модуля u-blox по I2C (`C0` SCL / `C1` SDA).
- Выберите `Data Display` для живой телеметрии, `Sync Time to GPS` для синхронизации часов Flipper или настройте `Refresh Rate`, `Display Mode`, `Platform Model` и `Odo Mode`.
- Записанные GPS-треки сохраняются в формате `.kml`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/liamhays/ublox)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Все приложения паков](/ru/apps/pack/)
