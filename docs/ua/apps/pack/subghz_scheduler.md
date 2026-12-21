---
title: "Sub-GHz Scheduler"
description: "Надсилає одиночний або повторюваний Sub-GHz сигнал із заданим інтервалом."
pack: base
category: "Sub-GHz"
appid: "subghz_scheduler"
lastUpdated: false
original: ["https://github.com/shalebridge/flipper-subghz-scheduler", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler"]
---
# Sub-GHz Scheduler

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_scheduler.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Надсилає одиночний або повторюваний Sub-GHz сигнал із заданим інтервалом.

![Скриншот Sub-GHz Scheduler на Flipper Zero](/pack/screens/subghz_scheduler.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/subghz_scheduler.fap` |
| **Автор** | Patrick Edwards |
| **Версія** | `3.5` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/subghz_scheduler) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/shalebridge/flipper-subghz-scheduler" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Sub-GHz Scheduler` і виберіть `New Schedule` або `Load Schedule` (файли `.sch` у `/ext/subghz_scheduler`).
- Виберіть файл `.sub` або плейлист `.txt` і задайте `H:M:S` (`00:00:01`–`99:59:59`): `Left`/`Right` вибирає поле, `Up`/`Down` змінює значення, `OK` зберігає, `Back` скасовує.
- Налаштуйте відлік (`Relative` від кінця до початку або `Precise` від початку до початку), режим (`Normal`/`Immediate`/`One-Shot`), кількість передач (`x1`–`x6`), затримку (`0–1000 ms`, крок `50 ms`) і радіомодуль.
- Для плейлистів `.txt` задайте `Step` як `All` або `One` із розкладами `Uniform`, `Per Line` (`00:00:00` групує рядки) або щоденним `Time` (`HH:MM:SS`).

## Примітки пакету

Перероблено для підтримки всіх типів ключів від @xMasterX.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/subghz_scheduler)
- [← Усі застосунки пакетів](/ua/apps/pack/)
