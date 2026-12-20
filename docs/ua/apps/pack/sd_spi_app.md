---
title: "SD SPI"
description: "Керування блокуванням SD-карт через SPI."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Керування блокуванням SD-карт через SPI.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Автор** | Gl1tchub |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть зовнішній адаптер SD-карти до SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS).
- Відкрийте `Apps → GPIO → SD SPI` і виконайте `SD Init` або `SD Status`, щоб перевірити підключену карту.
- Задайте `Password` і запустіть `SD Lock`, `SD Unlock` або `SD Force Erase`; дані застосунку зберігаються у `/ext/apps_data/sdspi`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Усі застосунки пакетів](/ua/apps/pack/)
