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

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Автор** | Z4urce |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/bt_trigger) |

## Як користуватися

- Підключіть модуль ESP32-CAM до UART Flipper (`TX` 13 / `RX` 14).
- Відкрийте `Apps → GPIO → ESP32 → Camera`, щоб переглядати відеопотік наживо й робити знімки.
- Зняті зображення у форматі `.bmp` зберігаються у `/ext/DCIM`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/Z4urce/flipper-camera)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/bt_trigger)
- [← Усі застосунки пакетів](/ua/apps/pack/)
