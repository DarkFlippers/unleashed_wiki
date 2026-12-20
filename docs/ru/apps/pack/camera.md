---
title: "Camera"
description: "Трансляция изображения и съёмка фото с модуля ESP32-CAM."
pack: extra
category: "GPIO"
appid: "camera"
lastUpdated: false
original: ["https://github.com/Z4urce/flipper-camera", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera"]
---
# Camera

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Трансляция изображения и съёмка фото с модуля ESP32-CAM.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Автор** | Z4urce |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/bt_trigger) |

## Как пользоваться

- Подключите модуль ESP32-CAM к UART Flipper (`TX` 13 / `RX` 14).
- Откройте `Apps → GPIO → ESP32 → Camera`, чтобы просматривать изображение в реальном времени и делать снимки.
- Сделанные изображения `.bmp` сохраняются в `/ext/DCIM`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/Z4urce/flipper-camera)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/bt_trigger)
- [← Все приложения паков](/ru/apps/pack/)
