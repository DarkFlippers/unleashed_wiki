---
title: "SD SPI"
description: "Управление блокировкой SD-карт по протоколу SPI."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Управление блокировкой SD-карт по протоколу SPI.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Автор** | Gl1tchub |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите внешний переходник SD-карты к SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS).
- Откройте `Apps → GPIO → SD SPI` и выполните `SD Init` или `SD Status` для проверки подключённой карты.
- Задайте `Password` и используйте `SD Lock`, `SD Unlock` или `SD Force Erase`; данные приложения сохраняются в `/ext/apps_data/sdspi`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Все приложения паков](/ru/apps/pack/)
