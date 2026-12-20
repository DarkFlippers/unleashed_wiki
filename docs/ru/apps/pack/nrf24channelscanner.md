---
title: "Channel Scanner"
description: "Сканирует диапазон 2,4 ГГц для анализа занятости каналов."
pack: extra
category: "GPIO"
appid: "nrf24channelscanner"
lastUpdated: false
original: ["https://github.com/htotoo/NRF24ChannelScanner", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner"]
---
# Channel Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24channelscanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Сканирует диапазон 2,4 ГГц для анализа занятости каналов.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Автор** | htotoo |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/nrf24channelscanner) |

## Как пользоваться

- Подключите модуль nRF24L01+ к SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (контакт 6) и 5V (контакт 1), если требуется.
- Откройте `Apps → GPIO → NRF24 → Channel Scanner`, чтобы видеть занятость каналов диапазона 2.4 ГГц в реальном времени.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/htotoo/NRF24ChannelScanner)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Все приложения паков](/ru/apps/pack/)
