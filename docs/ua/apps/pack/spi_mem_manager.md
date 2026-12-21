---
title: "SPI Mem Manager"
description: "Застосунок для читання та запису мікросхем SPI-пам’яті 25-ї серії."
pack: base
category: "GPIO"
appid: "spi_mem_manager"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager"]
---
# SPI Mem Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spi_mem_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Застосунок для читання та запису мікросхем SPI-пам’яті 25-ї серії.

![Скриншот SPI Mem Manager на Flipper Zero](/pack/screens/spi_mem_manager.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `Programmers` |
| **Шлях на SD** | `/ext/apps/GPIO/Programmers/spi_mem_manager.fap` |
| **Версія** | `1.5` |
| **Офіційний каталог** | [Офіційний (OFW)](https://lab.flipper.net/apps/spi_mem_manager) |

## Як користуватися

- Відкрийте `Apps → GPIO → Programmers → SPI Mem Manager` і перевірте `Wiring`, щоб підключити флеш-пам'ять 25-ї серії через SPI (`A7`/`A6`/`B3`/`A4`).
- Запустіть `Read`, щоб зберегти `.bin`-дампи у `/ext/spimem`, або виберіть `Erase` для очищення чипа.
- Відкрийте `Saved`, щоб виконати `Write`, `Compare`, переглянути `Info` або `Delete` збережені `.bin`-файли.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/spi_mem_manager)
- [← Усі застосунки пакетів](/ua/apps/pack/)
