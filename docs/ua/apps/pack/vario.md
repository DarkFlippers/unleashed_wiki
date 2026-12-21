---
title: "[BME280] Vario"
description: "Варіометр для парапланеризму та походів на основі датчика тиску BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Варіометр для парапланеризму та походів на основі датчика тиску BME280.

![Скриншот [BME280] Vario на Flipper Zero](/pack/screens/vario.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Автор** | xumbax |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/xumbax/flipper-vario" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть BME280 або BMP280 через I2C (автовизначення `0x76`/`0x77`): `pin 9` (`3.3V`)→`VCC`, `pin 11`→`GND`, `pin 16` (`C0`)→`SCL`, `pin 15` (`C1`)→`SDA`.
- Відкрийте `Apps → GPIO → Sensors → [BME280] Vario`, щоб бачити висоту, відфільтровану фільтром Калмана вертикальну швидкість (шкала `±5 m/s` і графік ~228 с), температуру та тиск.
- На головному екрані натисніть `Up`, щоб перемкнути звук (`M` = без звуку), `Down` для постійного підсвічування, `OK` для меню та `Back` для виходу.
- Використовуйте `Correct Alt.` у меню (`Up`/`Down` ±10 м, `OK` для застосування); `/ext/VarioLog.csv` веде запис кожні 30 с і скидається під час кожного запуску.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/xumbax/flipper-vario)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Усі застосунки пакетів](/ua/apps/pack/)
