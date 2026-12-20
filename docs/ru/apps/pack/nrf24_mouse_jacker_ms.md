---
title: "Mouse Jacker MS"
description: "Приложение Mouse Jacker MS для Flipper Zero (GPIO)."
pack: extra
category: "GPIO"
appid: "nrf24_mouse_jacker_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms"]
---
# Mouse Jacker MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Приложение Mouse Jacker MS для Flipper Zero (GPIO).

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker_ms.fap` |
| **Автор** | bolknote |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/hangman) |

## Как пользоваться

- Подключите модуль nRF24L01+ к SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) и `B2` (контакт 6).
- Поместите `.txt`-скрипты или файлы целей в `/ext/mousejacker` (либо логи перехвата в `/ext/apps_data/nrf24_sniffer_ms`).
- Откройте `Apps → GPIO → NRF24 → Mouse Jacker MS`, чтобы выбрать цель и запустить полезную нагрузку.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Все приложения паков](/ru/apps/pack/)
