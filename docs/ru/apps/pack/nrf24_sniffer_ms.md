---
title: "Sniffer MS"
description: "Перехват пакетов беспроводных клавиатур и мышей в диапазоне 2,4 ГГц с помощью внешнего радиомодуля nRF24L01+."
pack: extra
category: "GPIO"
appid: "nrf24_sniffer_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms"]
---
# Sniffer MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Перехват пакетов беспроводных клавиатур и мышей в диапазоне 2,4 ГГц с помощью внешнего радиомодуля nRF24L01+.

![Скриншот Sniffer MS на Flipper Zero](/pack/screens/nrf24_sniffer_ms.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24_sniffer_ms.fap` |
| **Автор** | bolknote |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/hangman) |

## Как пользоваться

- Подключите модуль nRF24L01+ к SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) и `B2` (контакт 6).
- Откройте `Apps → GPIO → NRF24 → Sniffer MS` для перехвата пакетов беспроводных клавиатур и мышей на 2.4 ГГц.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Все приложения паков](/ru/apps/pack/)
