---
title: "[ESP32] WiFi Marauder"
description: "Потребує підключеної плати розробки з прошивкою Marauder FW. Див. інструкцію зі встановлення від UberGuidoZ."
pack: base
category: "GPIO"
appid: "esp32_wifi_marauder"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-wifi-marauder", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion"]
---
# [ESP32] WiFi Marauder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp32_wifi_marauder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Потребує підключеної плати розробки з прошивкою Marauder FW. Див. інструкцію зі встановлення від UberGuidoZ.

![Скриншот [ESP32] WiFi Marauder на Flipper Zero](/pack/screens/esp32_wifi_marauder.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/esp32_wifi_marauder.fap` |
| **Автор** | 0xchocolate |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/esp32_wifi_marauder) |

## Як користуватися

- Підключіть плату ESP32 із прошивкою Marauder через UART (`TX 13` / `RX 14`) і `5V` GPIO (пін 1).
- Відкрийте `Apps → GPIO → ESP32 → [ESP32] WiFi Marauder`, виконайте `Scan` і `Select`, а потім запустіть завдання `Sniff`, `Deauth`, `Probe` або `Beacon`.
- Зберігайте консольні логи або дампи `.pcap` безпосередньо на SD-карту, якщо прошивка Marauder зібрана з `WRITE_PACKETS_SERIAL`.

## Примітки пакету

Збереження .pcap на microSD Flipper від tcpassos -> Лише з кастомною збіркою Marauder (потрібно розкоментувати "#define WRITE_PACKETS_SERIAL" у configs.h у прошивці Marauder та скомпілювати прошивку для Wi-Fi плати) або завантажити готову збірку esp32_marauder_ver_flipper_sd_serial.bin.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/gpio/esp32)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/0xchocolate/flipperzero-wifi-marauder)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/esp32_wifi_marauder)
- [← Усі застосунки пакетів](/ua/apps/pack/)
