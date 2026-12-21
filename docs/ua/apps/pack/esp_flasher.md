---
title: "ESP Flasher"
description: "Програматор ESP із режимом QuickFlash та іншими змінами від @WillyJL, підтримкою прошивок Marauder і BlackMagic."
pack: extra
category: "GPIO"
appid: "esp_flasher"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-esp-flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher"]
---
# ESP Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Програматор ESP із режимом QuickFlash та іншими змінами від @WillyJL, підтримкою прошивок Marauder і BlackMagic.

![Скриншот ESP Flasher на Flipper Zero](/pack/screens/esp_flasher.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Автор** | 0xchocolate |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/esp_flasher) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/0xchocolate/flipperzero-esp-flasher" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть цільову плату ESP (`ESP32`, `ESP8266`, `ESP32-S2`/`S3`, `ESP32-C2`/`C3`, `ESP32-H2` або Wi-Fi Devboard) до UART Flipper (`TX` 13 / `RX` 14), `5V` (пін 1) та за потреби пінів boot/reset.
- Відкрийте `Apps → GPIO → ESP32 → ESP Flasher`, щоб прошивати мікроконтролер напряму з SD-карти без ПК у звичайному режимі або `QuickFlash`.
- Для Marauder на Wi-Fi Devboard скопіюйте 3 бінарні файли (`0x1000` bootloader, `0x8000` partitions, `0x10000` firmware; `Boot App` не потрібен, тоді як інші плати ESP зазвичай потребують усі 4 файли).
- Користуйтеся обережно: зміщення флеш-пам'яті жорстко задані для кожного сімейства чипів ESP.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/esp_flasher)
- [← Усі застосунки пакетів](/ua/apps/pack/)
