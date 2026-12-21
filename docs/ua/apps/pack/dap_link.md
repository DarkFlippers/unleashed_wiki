---
title: "DAP Link"
description: "Дає змогу використовувати Flipper як налагоджувач для ARM-пристроїв, реалізує протокол CMSIS-DAP."
pack: base
category: "GPIO"
appid: "dap_link"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link"]
---
# DAP Link

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dap_link.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Дає змогу використовувати Flipper як налагоджувач для ARM-пристроїв, реалізує протокол CMSIS-DAP.

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `Programmers` |
| **Шлях на SD** | `/ext/apps/GPIO/Programmers/dap_link.fap` |
| **Версія** | `1.4` |
| **Офіційний каталог** | [Офіційний (OFW)](https://lab.flipper.net/apps/dap_link) |

## Як користуватися

- Відкрийте `Apps → GPIO → Programmers → DAP Link` і перегляньте `Help and Pinout`, щоб підключити цільовий ARM-пристрій по SWD/JTAG та, за потреби, UART.
- Налаштуйте `SWC SWD Pins`, `UART Pins` або `Swap TX RX` відповідно до підключення вашої плати.
- Підключіть Flipper до комп'ютера через USB, щоб використовувати його як налагоджувач CMSIS-DAP v1/v2 і міст USB-UART.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dap_link)
- [← Усі застосунки пакетів](/ua/apps/pack/)
