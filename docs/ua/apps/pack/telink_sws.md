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

![Скриншот Telink SWS на Flipper Zero](/pack/screens/telink_sws.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/ngxson/flipper-telink" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть цільовий `SWS` до Flipper `C0` (`pin 16`), `C1` (`pin 15`) або `C3` (`pin 7`), `VCC` цілі до `3V3` (`pin 9`), а `GND` до `GND`.
- Відкрийте `Apps → GPIO → Programmers → Telink SWS` і виконайте `sws help` у CLI Flipper, щоб переглянути команди та стан пінів/таймінгів.
- Ініціалізуйте чип TLSR командами `sws power on`, `sws pin c0` і `sws act`, а потім визначте його через `sws id` і `sws jedec`.
- Зробіть перевірений дамп SPI-флешу на SD-карту командами на кшталт `sws dump 0 0x80000 /ext/fw.bin`.

## Примітки пакету

Майстер SWire (SWS) для чипів Telink TLSR — опитування, читання RAM/регістрів і дамп SPI-флешу через bitbang із CLI-команди `sws`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/ngxson/flipper-telink)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Усі застосунки пакетів](/ua/apps/pack/)
