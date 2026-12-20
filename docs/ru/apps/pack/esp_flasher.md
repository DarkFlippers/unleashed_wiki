---
title: "ESP Flasher"
description: "Прошивальщик плат ESP с режимом QuickFlash и другими доработками от @WillyJL, поддержкой исходников Marauder и BlackMagic."
pack: extra
category: "GPIO"
appid: "esp_flasher"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-esp-flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher"]
---
# ESP Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Прошивальщик плат ESP с режимом QuickFlash и другими доработками от @WillyJL, поддержкой исходников Marauder и BlackMagic.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Автор** | 0xchocolate |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/esp_flasher) |

## Как пользоваться

- Подключите плату ESP к UART Flipper (`TX` 13 / `RX` 14), 5V (контакт 1) и при необходимости контактам GPIO boot/reset.
- Откройте `Apps → GPIO → ESP32 → ESP Flasher`, чтобы прошить ПО (например, Marauder или BlackMagic) в стандартном режиме или QuickFlash.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/esp_flasher)
- [← Все приложения паков](/ru/apps/pack/)
