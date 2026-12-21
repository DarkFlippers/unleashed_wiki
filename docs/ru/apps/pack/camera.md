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

![Скриншот Camera на Flipper Zero](/pack/screens/camera.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Автор** | Z4urce |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/bt_trigger) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Z4urce/flipper-camera" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите модуль `ESP32-CAM` к UART Flipper (`TX` 13 / `RX` 14) и откройте `Apps → GPIO → ESP32 → Camera` для предпросмотра в реальном времени.
- Управление: `Up`/`Down` регулируют контраст, `Left` инвертирует цвета, `Right` переключает дизеринг, `OK` делает снимок, `Back` закрывает приложение.
- Снятые фотографии в формате `.bmp` сохраняются в `/ext/DCIM`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Z4urce/flipper-camera)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/bt_trigger)
- [← Все приложения паков](/ru/apps/pack/)
