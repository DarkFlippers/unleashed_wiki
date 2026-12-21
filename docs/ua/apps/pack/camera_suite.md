---
title: "[ESP32] Camera Suite"
description: "Застосунок для роботи з камерою модуля ESP32-CAM на Flipper Zero."
pack: base
category: "GPIO"
appid: "camera_suite"
lastUpdated: false
original: ["https://github.com/CodyTolene/Flipper-Zero-Cam", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite"]
---
# [ESP32] Camera Suite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera_suite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Застосунок для роботи з камерою модуля ESP32-CAM на Flipper Zero.

![Скриншот [ESP32] Camera Suite на Flipper Zero](/pack/screens/camera_suite.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/camera_suite.fap` |
| **Автор** | @CodyTolene @Z4urce @leedave @rnadyrshin |
| **Версія** | `1.9` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/camera_suite) |

## Як користуватися

- Підключіть модуль ESP32-CAM через UART (`TX 13` / `RX 14`), а потім відкрийте `Apps → GPIO → ESP32 → [ESP32] Camera Suite`.
- Виберіть `Stream Camera to Screen` для перегляду наживо або відкрийте `Camera Settings`, щоб налаштувати `Orientation`, `Dithering Type` і `Flash`.
- Налаштуйте відгук в `Application Settings` або перегляньте `Camera Suite Guide`; зняті фото у форматі `.bmp` зберігаються в `/ext/DCIM`.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/gpio/esp32)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/CodyTolene/Flipper-Zero-Cam)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/camera_suite)
- [← Усі застосунки пакетів](/ua/apps/pack/)
