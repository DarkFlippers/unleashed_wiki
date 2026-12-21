---
title: "[SPI] Terminal"
description: "Терминальное приложение для интерфейса SPI."
pack: extra
category: "GPIO"
appid: "flipper_spi_terminal"
lastUpdated: false
original: ["https://github.com/janwiesemann/flipper-spi-terminal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal"]
---
# [SPI] Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_spi_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Терминальное приложение для интерфейса SPI.

![Скриншот [SPI] Terminal на Flipper Zero](/pack/screens/flipper_spi_terminal.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/flipper_spi_terminal.fap` |
| **Автор** | Jan Wiesemann |
| **Версия** | `0.4` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flipper_spi_terminal) |

## Как пользоваться

- Подключите целевое SPI-устройство к GPIO Flipper: `A7` (MOSI), `A6` (MISO), `B3` (SCK) и `A4` (CS).
- Откройте `Apps → GPIO → [SPI] Terminal` для отправки и анализа трафика SPI; нажмите `OK` для показа встроенной справки.
- Последние настройки терминала сохраняются автоматически в `/ext/apps_data/flipper_spi_terminal`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/janwiesemann/flipper-spi-terminal)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_spi_terminal)
- [← Все приложения паков](/ru/apps/pack/)
