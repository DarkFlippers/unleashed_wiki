---
title: "[ESP32] Camera Suite"
description: "Приложение для работы с камерой на базе модуля ESP32-CAM для Flipper Zero."
pack: base
category: "GPIO"
appid: "camera_suite"
lastUpdated: false
original: ["https://github.com/CodyTolene/Flipper-Zero-Cam", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite"]
---
# [ESP32] Camera Suite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera_suite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Приложение для работы с камерой на базе модуля ESP32-CAM для Flipper Zero.

![Скриншот [ESP32] Camera Suite на Flipper Zero](/pack/screens/camera_suite.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/camera_suite.fap` |
| **Автор** | @CodyTolene @Z4urce @leedave @rnadyrshin |
| **Версия** | `1.9` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/camera_suite) |

## Как пользоваться

- Подключите модуль ESP32-CAM по UART (`TX 13` / `RX 14`), затем откройте `Apps → GPIO → ESP32 → [ESP32] Camera Suite`.
- Выберите `Stream Camera to Screen` для просмотра изображения в реальном времени или откройте `Camera Settings`, чтобы настроить `Orientation`, `Dithering Type` и `Flash`.
- Настройте отклик в `Application Settings` или откройте `Camera Suite Guide`; сделанные снимки `.bmp` сохраняются в `/ext/DCIM`.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/gpio/esp32)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/CodyTolene/Flipper-Zero-Cam)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/camera_suite)
- [← Все приложения паков](/ru/apps/pack/)
