---
title: "SPI Mem Manager"
description: "Приложение для чтения и записи микросхем SPI-памяти 25-й серии."
pack: base
category: "GPIO"
appid: "spi_mem_manager"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager"]
---
# SPI Mem Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spi_mem_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Приложение для чтения и записи микросхем SPI-памяти 25-й серии.

![Скриншот SPI Mem Manager на Flipper Zero](/pack/screens/spi_mem_manager.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/spi_mem_manager.fap` |
| **Версия** | `1.5` |
| **Официальный каталог** | [Официальное (OFW)](https://lab.flipper.net/apps/spi_mem_manager) |

## Как пользоваться

- Откройте `Apps → GPIO → Programmers → SPI Mem Manager` и проверьте `Wiring` для подключения флеш-памяти 25-й серии по SPI (`A7`/`A6`/`B3`/`A4`).
- Запустите `Read`, чтобы сохранить `.bin`-дамп в `/ext/spimem`, или выберите `Erase` для очистки микросхемы.
- Откройте `Saved`, чтобы выполнить `Write`, `Compare`, просмотреть `Info` или `Delete` сохранённые `.bin`-файлы.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/spi_mem_manager)
- [← Все приложения паков](/ru/apps/pack/)
