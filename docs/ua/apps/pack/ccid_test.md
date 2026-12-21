---
title: "CCID Emu"
description: "Емулює USB-зчитувач смарткарток (CCID) із карткою ISO7816 T=0."
pack: extra
category: "USB"
appid: "ccid_test"
lastUpdated: false
original: ["https://github.com/kidbomb/flipper-ccid-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app"]
---
# CCID Emu

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ccid_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Емулює USB-зчитувач смарткарток (CCID) із карткою ISO7816 T=0.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | USB |
| **Шлях на SD** | `/ext/apps/USB/ccid_test.fap` |
| **Автор** | Filipe Rodrigues |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/ccid_test) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/kidbomb/flipper-ccid-app" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть Flipper через USB-C і відкрийте `Apps → USB → CCID Emu`; він визначається як USB CCID-зчитувач смарт-карт (`VID 0x076B`, `PID 0x3A21`) із віртуальною картою ISO7816 `T=0` (`ATR 3B 00`), вставленою автоматично.
- Взаємодійте з ним через PC/SC-клієнт на хості, як-от `pcsc_scan` або `opensc-tool` (у Linux має працювати `pcscd`; короткі APDU до 255 байт).
- Вибирайте `Insert smartcard` або `Remove smartcard` для імітації подій карти та натисніть `Back` для виходу й відновлення звичайного USB-режиму Flipper.
- Це лише емулятор для розробки й тестування: він відповідає на тестові APDU, не може зчитувати чи клонувати фізичні смарт-карти, а USB-послідовна консоль під час роботи недоступна.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/kidbomb/flipper-ccid-app)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ccid_test)
- [← Усі застосунки пакетів](/ua/apps/pack/)
