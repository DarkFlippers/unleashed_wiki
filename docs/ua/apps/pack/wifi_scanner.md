---
title: "[WiFi] Scanner"
description: "Інтерфейс для модуля Wi-Fi сканера на базі ESP8266."
pack: base
category: "GPIO"
appid: "wifi_scanner"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner"]
---
# [WiFi] Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wifi_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Інтерфейс для модуля Wi-Fi сканера на базі ESP8266.

![Скриншот [WiFi] Scanner на Flipper Zero](/pack/screens/wifi_scanner.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/wifi_scanner.fap` |
| **Автор** | @SequoiaSan & @xMasterX |
| **Версія** | `1.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть ESP8266 (бажано Wemos D1 Mini) або ESP32 із прошивкою WiFi Scanner через UART (`TX` пін 13 / `RX` пін 14) і `5V` (`pin 1`).
- Відкрийте `Apps → GPIO → ESP32 → [WiFi] Scanner` і кнопками `Up`/`Down` у списку сканування переглядайте найближчі точки доступу.
- Коротко натисніть `OK`, щоб перейти в режим моніторингу для пошуку конкретної точки доступу, утримуйте `OK` для повторного сканування або натисніть `Back` для виходу.
- У режимі моніторингу утримуйте `OK` для повторного сканування, коротко натисніть `Back` для повернення до списку або утримуйте `Back` для виходу.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/gpio/esp32)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Усі застосунки пакетів](/ua/apps/pack/)
