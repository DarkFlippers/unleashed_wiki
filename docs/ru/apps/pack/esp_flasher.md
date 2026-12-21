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

![Скриншот ESP Flasher на Flipper Zero](/pack/screens/esp_flasher.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Автор** | 0xchocolate |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/esp_flasher) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/0xchocolate/flipperzero-esp-flasher" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите целевую плату ESP (`ESP32`, `ESP8266`, `ESP32-S2`/`S3`, `ESP32-C2`/`C3`, `ESP32-H2` или Wi-Fi Devboard) к UART Flipper (`TX` 13 / `RX` 14), `5V` (контакт 1) и при необходимости контактам boot/reset.
- Откройте `Apps → GPIO → ESP32 → ESP Flasher`, чтобы прошивать ESP напрямую с SD-карты без ПК в обычном режиме или `QuickFlash`.
- Для Marauder на Wi-Fi Devboard скопируйте 3 файла (`0x1000` bootloader, `0x8000` partitions, `0x10000` firmware; `Boot App` не нужен, тогда как другие платы ESP обычно требуют все 4 файла).
- Используйте осторожно: смещения флеш-памяти жёстко заданы для каждого семейства чипов ESP.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/esp_flasher)
- [← Все приложения паков](/ru/apps/pack/)
