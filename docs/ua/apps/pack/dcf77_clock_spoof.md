---
title: "DCF77 Clock Spoof"
description: "Підміна сигналу точного часу DCF77 із вибором часу через антену RFID та пін GPIO A4."
pack: extra
category: "Tools"
appid: "dcf77_clock_spoof"
lastUpdated: false
original: ["https://github.com/molodos/dcf77-clock-spoof", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof"]
---
# DCF77 Clock Spoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77_clock_spoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти / Clocks</span>
</div>

Підміна сигналу точного часу DCF77 із вибором часу через антену RFID та пін GPIO A4.

![Скриншот DCF77 Clock Spoof на Flipper Zero](/pack/screens/dcf77_clock_spoof.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Підтека** | `Clocks` |
| **Шлях на SD** | `/ext/apps/Tools/Clocks/dcf77_clock_spoof.fap` |
| **Автор** | mdaskalov & Molodos |
| **Версія** | `1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/dcf77_clock_spoof) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/molodos/dcf77-clock-spoof" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Clocks → DCF77 Clock Spoof`; розмістіть годинник DCF77 у межах `50 cm` від антени RFID (синхронізація за 2–5 хв) або використайте ШІМ `77.5 kHz` на GPIO `A4` (пін 4).
- Типове керування: `OK` перемикає блимання світлодіода, `Up`/`Down` перемикає між `CEST` (літній час) і `CET`, а `Left`/`Right` відкриває режим редагування.
- У режимі редагування: `Left`/`Right` вибирає години/хвилини/секунди, `Up`/`Down` змінює значення (переводить дату при переповненні), `OK` зберігає, а `Back` скасовує.
- Для виходу GPIO `A4` підключіть феритову антену через резистор `330 Ω` і конденсатор до `GND` (або маленький зумер/навушник); обмежуйте дальність для локального тестування.

## Примітки пакету

форк dcf77-clock-sync.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/molodos/dcf77-clock-spoof)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dcf77_clock_spoof)
- [← Усі застосунки пакетів](/ua/apps/pack/)
