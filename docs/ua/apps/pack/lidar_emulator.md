---
title: "LIDAR Emulator"
description: "Випромінювання інфрачервоних імпульсних послідовностей, що емулюють сигнали LIDAR / лазерних радарів швидкості через ІЧ-передавач."
pack: extra
category: "Infrared"
appid: "lidar_emulator"
lastUpdated: false
original: ["https://github.com/regaly/flipperzero-lidar_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator"]
---
# LIDAR Emulator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lidar_emulator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Випромінювання інфрачервоних імпульсних послідовностей, що емулюють сигнали LIDAR / лазерних радарів швидкості через ІЧ-передавач.

![Скриншот LIDAR Emulator на Flipper Zero](/pack/screens/lidar_emulator.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Автор** | regaly |
| **Версія** | `0.3` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/lidar_emulator) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/regaly/flipperzero-lidar_emulator" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → LIDAR Emulator`, виберіть шаблон у `Predefined GUNs` або зайдіть у `Settings`, щоб задати `IR Output` (внутрішній ІЧ-світлодіод чи зовнішній GPIO `A7`, пін 2) і `5V on GPIO`.
- Спрямуйте на тестову ціль і утримуйте `OK` для безперервної передачі (під час роботи світиться синій світлодіод); натисніть `Back` для виходу.
- Призначений для перевірки реакції джамерів LIDAR (не може глушити поліцейські LIDAR; мінімальний імпульс внутрішнього ІЧ становить ~`2 µs` проти `10–30 ns` у справжніх радарів LIDAR).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/regaly/flipperzero-lidar_emulator)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/lidar_emulator)
- [← Усі застосунки пакетів](/ua/apps/pack/)
