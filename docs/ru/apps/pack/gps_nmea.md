---
title: "[NMEA] GPS"
description: "Работа с GPS-модулями по UART с использованием протокола NMEA."
pack: base
category: "GPIO"
appid: "gps_nmea"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-gps", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart"]
---
# [NMEA] GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_nmea.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Работа с GPS-модулями по UART с использованием протокола NMEA.

![Скриншот [NMEA] GPS на Flipper Zero](/pack/screens/gps_nmea.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `GPS` |
| **Путь на SD** | `/ext/apps/GPIO/GPS/gps_nmea.fap` |
| **Автор** | @ezod & @xMasterX |
| **Версия** | `1.5` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/gps_nmea) |

## Как пользоваться

- Подключите GPS-модуль NMEA 0183 к `3.3V` (контакт 9), `GND` (контакт 11), `TX` (контакт 13) и `RX` (контакт 14), затем откройте `Apps → GPIO → GPS → [NMEA] GPS`.
- Удерживайте `Up` для переключения скорости обмена (`4800`–`115200`, по умолчанию `9600`) и удерживайте `Right` для переключения скорости между узлами и км/ч.
- Нажмите `OK`, чтобы переключить постоянную подсветку, и удерживайте `Back` для выхода.

## Заметки пака

Работает с модулем `NMEA 0183` через UART (пины 13TX, 14RX, GND на Flipper).

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/gpio/gps)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/ezod/flipperzero-gps)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gps_nmea)
- [← Все приложения паков](/ru/apps/pack/)
