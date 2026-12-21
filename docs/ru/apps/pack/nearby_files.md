---
title: "Nearby Files"
description: "Файловый браузер с поддержкой GPS, отображающий файлы с сортировкой по расстоянию от текущего местоположения."
pack: base
category: "GPIO"
appid: "nearby_files"
lastUpdated: false
original: ["https://github.com/Stichoza/flipper-nearby-files", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files"]
---
# Nearby Files

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nearby_files.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Файловый браузер с поддержкой GPS, отображающий файлы с сортировкой по расстоянию от текущего местоположения.

![Скриншот Nearby Files на Flipper Zero](/pack/screens/nearby_files.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `GPS` |
| **Путь на SD** | `/ext/apps/GPIO/GPS/nearby_files.fap` |
| **Автор** | Stichoza |
| **Версия** | `1.8` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/nearby_files) |

## Как пользоваться

- Откройте `Apps → GPIO → GPS → Nearby Files` и выберите `UART module (NMEA)` или `Companion app (RPC)` вместе с соответствующей скоростью обмена.
- Для UART GPS подключите `3.3V` (контакт 9), `GND` (контакт 11), `TX 13` к GPS RX и `RX 14` к GPS TX (при нестабильной работе выберите `Listen UART` → `None`).
- Просматривайте файлы `.sub`, `.nfc`, `.rfid` и `.ibtn` с геотегами, отсортированные по расстоянию, и открывайте любой пункт в его штатном приложении.

## Заметки пака

С функцией добавления в файл и настройкой скорости (Baudrate) GPS.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/apps/nearby-files)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Stichoza/flipper-nearby-files)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nearby_files)
- [← Все приложения паков](/ru/apps/pack/)
