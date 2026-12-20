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

- Відкрийте `Apps → Sub-GHz → Sub-GHz Scheduler` і виберіть `New Schedule` (або `Load Schedule` для `.sch`-файлів у `/ext/subghz_scheduler`).
- Виберіть `.sub`-файл або `.txt`-плейлист і задайте інтервал `H:M:S` (`Left`/`Right` — поле, `Up`/`Down` — значення, `OK` — зберегти).
- Налаштуйте відлік (`Relative`/`Precise`), режим (`Normal`/`Immediate`/`One-Shot`), кількість передач (`x1`–`x6`) і затримку перед запуском.

## Примітки пакету

Перероблено для підтримки всіх типів ключів від @xMasterX.

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/subghz_scheduler)
- [← Усі застосунки пакетів](/ua/apps/pack/)
