---
title: "NRF24 Scanner"
description: "Сканирование каналов nRF24L01+ в диапазоне 2,4 ГГц для обнаружения активных беспроводных устройств и записи их адресов."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Сканирование каналов nRF24L01+ в диапазоне 2,4 ГГц для обнаружения активных беспроводных устройств и записи их адресов.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Автор** | vad7 |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите радиомодуль nRF24L01+ к SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (контакт 6) и 5V (контакт 1) при необходимости.
- Откройте `Apps → GPIO → NRF24 → NRF24 Scanner` для сканирования каналов 2.4 ГГц в поисках активных передатчиков nRF24.
- Обнаруженные адреса сохраняются в виде `.txt`-файлов в `/ext/nrf24scan`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/vad7/nrf24scan)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Все приложения паков](/ru/apps/pack/)
