---
title: "[ESP8266] Deauther"
description: "Интерфейс для модуля DSTIKE Deauther на базе ESP8266."
pack: base
category: "GPIO"
appid: "esp8266_deauther"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth"]
---
# [ESP8266] Deauther

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_deauther.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Интерфейс для модуля DSTIKE Deauther на базе ESP8266.

![Скриншот [ESP8266] Deauther на Flipper Zero](/pack/screens/esp8266_deauther.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP8266` |
| **Путь на SD** | `/ext/apps/GPIO/ESP8266/esp8266_deauther.fap` |
| **Автор** | @SequoiaSan & @xMasterX |
| **Версия** | `1.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите плату DSTIKE Deauther или Wemos D1 Mini (с прошивкой-компаньоном ESP8266 `.bin`) к UART Flipper (`TX` 13 / `RX` 14) и `5V` (контакт 1).
- Откройте `Apps → GPIO → ESP8266 → [ESP8266] Deauther`, чтобы сканировать Wi-Fi сети и запускать атаки деаутентификации.
- Управление: `Up`/`Down` для навигации по спискам (удерживайте для быстрой прокрутки), `OK` для выбора, `Back` на уровень выше и удержание `Back` для выхода.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/gpio/esp32)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth)
- [← Все приложения паков](/ru/apps/pack/)
