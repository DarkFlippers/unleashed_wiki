---
title: "u-blox GPS"
description: "Застосунок для відображення та логування даних із GPS-модулів u-blox через I2C."
pack: extra
category: "GPIO"
appid: "ublox"
lastUpdated: false
original: ["https://github.com/liamhays/ublox", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox"]
---
# u-blox GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ublox.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Застосунок для відображення та логування даних із GPS-модулів u-blox через I2C.

![Скриншот u-blox GPS на Flipper Zero](/pack/screens/ublox.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `GPS` |
| **Шлях на SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Автор** | liamur |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/ublox) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/liamhays/ublox" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть u-blox GPS із підтримкою UBX v15+ (наприклад, SAM-M8Q, NEO-M9N, MAX-M10S) через I2C: `3V3` (червоний), `GND` (чорний), `C1` `SDA` (синій) і `C0` `SCL` (жовтий).
- Відкрийте `Apps → GPIO → GPS → u-blox GPS` і виберіть `Data Display` для живої телеметрії (повний екран `Handheld` або великий шрифт `Car` із метричними/імперськими одиницями Flipper).
- Натисніть `Right` на екрані даних, щоб перемкнути запис треку `.kml`, або скористайтеся `Sync Time to GPS` у меню для синхронізації годинника Flipper.
- Налаштуйте `Refresh Rate`, `Display Mode`, `Platform Model` і `Odo Mode` у застосунку (перевіряйте розпіновку в `Wiring` у будь-який момент).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/liamhays/ublox)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Усі застосунки пакетів](/ua/apps/pack/)
