---
title: "[TEA5767] FM Radio"
description: "Настройка и управление внешним FM-радиоприёмником TEA5767 по I2C с Flipper Zero."
pack: extra
category: "GPIO"
appid: "fmradio_controller"
lastUpdated: false
original: ["https://coolshrimp/flipperzero-firmware-wPlugins/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller"]
---
# [TEA5767] FM Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmradio_controller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Настройка и управление внешним FM-радиоприёмником TEA5767 по I2C с Flipper Zero.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/fmradio_controller.fap` |
| **Автор** | coolshrimp |
| **Версия** | `0.8` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/hangman) |

## Как пользоваться

- Подключите внешний FM-радиомодуль TEA5767 к контактам I2C Flipper (`C0` SCL / `C1` SDA).
- Откройте `Apps → GPIO → [TEA5767] FM Radio`, задайте `Freq (MHz)` и `Volume` в `Config`, затем выберите `Listen Now`.
- Используйте `Left`/`Right` для поиска станций вниз/вверх, `Up`/`Down` для переключения пресетов и `OK` для отключения звука.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://coolshrimp/flipperzero-firmware-wPlugins/)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Все приложения паков](/ru/apps/pack/)
