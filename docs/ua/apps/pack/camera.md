---
title: "Camera"
description: "Пряма трансляція та фотозйомка з модуля ESP32-CAM."
pack: extra
category: "GPIO"
appid: "camera"
lastUpdated: false
original: ["https://github.com/Z4urce/flipper-camera", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera"]
---
# Camera

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Пряма трансляція та фотозйомка з модуля ESP32-CAM.

![Скриншот Camera на Flipper Zero](/pack/screens/camera.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Автор** | Z4urce |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/bt_trigger) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Z4urce/flipper-camera" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть модуль `ESP32-CAM` до UART Flipper (`TX` 13 / `RX` 14) і відкрийте `Apps → GPIO → ESP32 → Camera` для перегляду зображення наживо.
- Керування: `Up`/`Down` регулює контраст, `Left` інвертує кольори, `Right` перемикає дизеринг, `OK` робить знімок, а `Back` закриває застосунок.
- Зняті фото у форматі `.bmp` зберігаються в `/ext/DCIM`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Z4urce/flipper-camera)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/bt_trigger)
- [← Усі застосунки пакетів](/ua/apps/pack/)
