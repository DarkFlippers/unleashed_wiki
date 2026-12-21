---
title: "[PMSx003] Airmon"
description: "Зчитувач датчиків якості повітря Plantower PMSx003."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Зчитувач датчиків якості повітря Plantower PMSx003.

![Скриншот [PMSx003] Airmon на Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Автор** | 3cky |
| **Версія** | `1.4` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/airmon) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/3cky/flipperzero-airmon" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть датчик Plantower `PMS5003`/`PMS7003`/`PMS9003`: пін 1 Flipper (`5V`) → пін 1 датчика (`5V`), пін 11 (`GND`) → пін 2 (`GND`), пін 13 (`TX`) → пін 4 (`RX`), пін 14 (`RX`) → пін 5 (`TX`).
- Відкрийте `Apps → GPIO → Sensors → [PMSx003] Airmon`, щоб увімкнути живлення 5V GPIO й відстежувати концентрації PM1.0/PM2.5/PM10 та розрахований AQI наживо.
- Натискайте `Left`/`Right` для перемикання між режимами відображення PM і AQI; світлодіод Flipper блимає під час кожного зчитування кольором, що відповідає поточному AQI.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/3cky/flipperzero-airmon)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/airmon)
- [← Усі застосунки пакетів](/ua/apps/pack/)
