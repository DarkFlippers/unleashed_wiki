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

![Скриншот u-blox GPS на Flipper Zero](/pack/screens/ublox.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `GPS` |
| **Путь на SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Автор** | liamur |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/ublox) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/liamhays/ublox" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите GPS-модуль u-blox UBX v15+ (например, SAM-M8Q, NEO-M9N, MAX-M10S) по I2C: `3V3` (красный), `GND` (чёрный), `C1` `SDA` (синий) и `C0` `SCL` (жёлтый).
- Откройте `Apps → GPIO → GPS → u-blox GPS` и выберите `Data Display` для телеметрии в реальном времени (подробный вид `Handheld` или крупный шрифт `Car` в системных единицах Flipper).
- Нажмите `Right` на экране данных для переключения записи трека `.kml` или выберите `Sync Time to GPS` в меню для синхронизации часов Flipper.
- Настраивайте `Refresh Rate`, `Display Mode`, `Platform Model` и `Odo Mode` в приложении (распиновка всегда доступна в `Wiring`).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/liamhays/ublox)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Все приложения паков](/ru/apps/pack/)
