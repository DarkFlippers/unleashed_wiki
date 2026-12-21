---
title: "NRF24 Batch"
description: "Пакетное выполнение команд сканирования, сниффинга и инъекции nRF24L01+ из скриптов на SD-карте."
pack: extra
category: "GPIO"
appid: "nrf24_batch"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch"]
---
# NRF24 Batch

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_batch.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Пакетное выполнение команд сканирования, сниффинга и инъекции nRF24L01+ из скриптов на SD-карте.

![Скриншот NRF24 Batch на Flipper Zero](/pack/screens/nrf24_batch.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24_batch.fap` |
| **Автор** | bolknote |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/hangman) |

## Как пользоваться

- Подключите модуль nRF24L01+ к SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (контакт 6) и 5V (контакт 1), если требуется.
- Поместите пакетные `.txt`-скрипты команд в каталог `/ext/nrf24batch`.
- Откройте `Apps → GPIO → NRF24 → NRF24 Batch` и выберите скрипт для автоматического сканирования, перехвата или инъекции.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Все приложения паков](/ru/apps/pack/)
