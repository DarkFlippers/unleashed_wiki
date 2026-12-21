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

![Скриншот SD SPI на Flipper Zero](/pack/screens/sd_spi_app.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Автор** | Gl1tchub |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Gl1tchub/Flipperzero-SD-SPI" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите внешний слот SD к SPI Flipper: `9/3.3V`→`+3.3V`, `8/GND`→`GND`, `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CS, `5/B3`→SCK.
- Откройте `Apps → GPIO → SD SPI` и запускайте `SD Init` при каждом подключении карты; убедитесь, что `R1` показывает `NO ERROR` в `SD Status` перед выполнением команд CMD42.
- Задайте `Password` и выполните `SD Lock` или `SD Unlock`; `SD Force Erase` снимает неизвестный пароль, но безвозвратно стирает все данные на карте.
- После первого сохранения пароль хранится в `/ext/apps_data/sdspi/pwd.txt`, который можно отредактировать на ПК, чтобы использовать символы, недоступные на клавиатуре Flipper.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Все приложения паков](/ru/apps/pack/)
