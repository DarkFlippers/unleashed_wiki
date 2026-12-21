---
title: "[SPI] Terminal"
description: "Термінальний застосунок для інтерфейсу SPI."
pack: extra
category: "GPIO"
appid: "flipper_spi_terminal"
lastUpdated: false
original: ["https://github.com/janwiesemann/flipper-spi-terminal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal"]
---
# [SPI] Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_spi_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Термінальний застосунок для інтерфейсу SPI.

![Скриншот [SPI] Terminal на Flipper Zero](/pack/screens/flipper_spi_terminal.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/flipper_spi_terminal.fap` |
| **Автор** | Jan Wiesemann |
| **Версія** | `0.4` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/flipper_spi_terminal) |

## Як користуватися

- Підключіть SPI-пристрій до GPIO Flipper: `A7` (MOSI), `A6` (MISO), `B3` (SCK) і `A4` (CS).
- Відкрийте `Apps → GPIO → [SPI] Terminal`, щоб надсилати й переглядати SPI-трафік; натисніть `OK` для екранної довідки.
- Останні налаштування термінала автоматично зберігаються у `/ext/apps_data/flipper_spi_terminal`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/janwiesemann/flipper-spi-terminal)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_spi_terminal)
- [← Усі застосунки пакетів](/ua/apps/pack/)
