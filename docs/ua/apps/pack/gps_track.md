---
title: "GPS Track"
description: "GPS NMEA-трекер із навігацією за пройденим маршрутом."
pack: extra
category: "GPIO"
appid: "gps_track"
lastUpdated: false
original: ["https://github.com/xumbax/GPS-Track", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track"]
---
# GPS Track

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_track.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

GPS NMEA-трекер із навігацією за пройденим маршрутом.

![Скриншот GPS Track на Flipper Zero](/pack/screens/gps_track.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `GPS` |
| **Шлях на SD** | `/ext/apps/GPIO/GPS/gps_track.fap` |
| **Автор** | xumbax |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/xumbax/GPS-Track" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть GPS-модуль NMEA 0183 до GPIO Flipper: `VCC` → пін `9` (`3.3V`), `GND` → пін `11`, GPS `TX` → пін `14` (`RX`) та опціонально GPS `RX` → пін `13` (`TX`).
- Відкрийте `Apps → GPIO → GPS → GPS Track`, щоб переглядати координати, швидкість, курс, висоту, супутники й місцевий час; світлодіод блимає червоним (немає сигналу), синім (сигнал без фіксу) або зеленим (фікс).
- Використовуйте `Breadcrumbs (CRUMBS)` для автозапису точок (через 1 хв після фіксу, далі кожні 10 хв / ≥50 м) і повернення за стрілкою та світлодіодом (зелений <15°, жовтий/бірюзовий 15–45°, пурпуровий/синій 45–90°, червоний >90°).
- Підтримує вимірювання площі (до 30 адаптивних вершин у v2.0) або діагностику дампу NMEA (v1.0); дані зберігаються в `/ext/apps_data`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/xumbax/GPS-Track)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Усі застосунки пакетів](/ua/apps/pack/)
