---
title: "Telink SWS"
description: "Майстер Telink SWire (SWS): опитування, читання RAM/регістрів, дамп SPI-флешпам’яті."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Майстер Telink SWire (SWS): опитування, читання RAM/регістрів, дамп SPI-флешпам’яті.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Programmers` |
| **Шлях на SD** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Автор** | ngxson |
| **Версія** | `0.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/telink_sws) |

## Як користуватися

- Підключіть лінії Telink TLSR SWS до GPIO Flipper `C0` (пін 16), `C1` (пін 15), `C3` (пін 7) і GND.
- Відкрийте `Apps → GPIO → Programmers → Telink SWS` і використовуйте CLI-команду `sws` для опитування чипів, читання RAM/регістрів і дампу SPI-флеш.

## Примітки пакету

Майстер SWire (SWS) для чипів Telink TLSR — опитування, читання RAM/регістрів і дамп SPI-флешу через bitbang із CLI-команди `sws`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/ngxson/flipper-telink)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Усі застосунки пакетів](/ua/apps/pack/)
