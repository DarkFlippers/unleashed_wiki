---
title: "[GPIO] Timelapse"
description: "Інтервалометр і контролер спуску затвора для камер, підключених до GPIO Flipper Zero."
pack: extra
category: "GPIO"
appid: "gpio_timelapse"
lastUpdated: false
original: ["https://github.com/theageoflove/flipperzero-zeitraffer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse"]
---
# [GPIO] Timelapse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_timelapse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Інтервалометр і контролер спуску затвора для камер, підключених до GPIO Flipper Zero.

![Скриншот [GPIO] Timelapse на Flipper Zero](/pack/screens/gpio_timelapse.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/gpio_timelapse.fap` |
| **Автор** | Aurelius Rosenbaum |
| **Версія** | `1.2` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/gpio_timelapse) |

## Як користуватися

- Підключіть 3-піновий спуск затвора камери (через оптопари, наприклад EL817C) до GPIO Flipper, а потім відкрийте `Apps → GPIO → [GPIO] Timelapse`.
- Задайте інтервал кнопками `Up`/`Down` і кількість кадрів кнопками `Left`/`Right` (`0` — нескінченно, `-1` — `BULB`; утримання стрілок змінює на ±10).
- Натисніть `OK` для запуску/паузи (затримка 3 секунди), утримуйте `OK` для підсвічування, натисніть `Back` для скидання або утримуйте `Back` для виходу.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/theageoflove/flipperzero-zeitraffer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gpio_timelapse)
- [← Усі застосунки пакетів](/ua/apps/pack/)
