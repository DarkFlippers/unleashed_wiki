---
title: "NRF24 Tool"
description: "Утилита для работы с модулем nRF24L01."
pack: extra
category: "GPIO"
appid: "nrf24tool"
lastUpdated: false
original: ["https://github.com/OuinOuin74/nrf24tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool"]
---
# NRF24 Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Утилита для работы с модулем nRF24L01.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24tool.fap` |
| **Автор** | S. Terrier |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите модуль nRF24L01+ к SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) и `B2` (контакт 6).
- Откройте `Apps → GPIO → NRF24 → NRF24 Tool` и выберите `Reception`, `Emission`, `Sniffer` или `Bad Mouse`.
- Списки адресов, настройки и логи RX/TX хранятся в `/ext/apps_data/nrf24tool/`; `Bad Mouse` использует `.txt`-скрипты и раскладки `.kl` из `/ext/badusb`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/OuinOuin74/nrf24tool)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Все приложения паков](/ru/apps/pack/)
