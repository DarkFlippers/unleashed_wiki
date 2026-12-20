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

- Підключіть сумісний Wi-Fi сканер ESP8266 через UART (`TX 13` / `RX 14`) і `5V` GPIO (пін 1).
- Відкрийте `Apps → GPIO → ESP32 → [WiFi] Scanner`, щоб сканувати та переглядати найближчі бездротові мережі.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/gpio/esp32)

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Усі застосунки пакетів](/ua/apps/pack/)
