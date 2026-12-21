---
title: "[ESP32] WiFi Marauder"
description: "Требуется подключённая плата с прошивкой Marauder FW. См. инструкцию по установке от UberGuidoZ."
pack: base
category: "GPIO"
appid: "esp32_wifi_marauder"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-wifi-marauder", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion"]
---
# [ESP32] WiFi Marauder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp32_wifi_marauder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Требуется подключённая плата с прошивкой Marauder FW. См. инструкцию по установке от UberGuidoZ.

![Скриншот [ESP32] WiFi Marauder на Flipper Zero](/pack/screens/esp32_wifi_marauder.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/esp32_wifi_marauder.fap` |
| **Автор** | 0xchocolate |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/esp32_wifi_marauder) |

## Как пользоваться

- Подключите плату ESP32 с прошивкой Marauder через UART (`TX 13` / `RX 14`) и `5V` GPIO (контакт 1).
- Откройте `Apps → GPIO → ESP32 → [ESP32] WiFi Marauder`, выполните `Scan` и `Select`, затем запустите задачи `Sniff`, `Deauth`, `Probe` или `Beacon`.
- Сохраняйте логи консоли или дампы `.pcap` прямо на SD-карту при использовании сборки Marauder с флагом `WRITE_PACKETS_SERIAL`.

## Заметки пака

Сохранение .pcap на microSD Flipper от tcpassos -> только со специальной сборкой Marauder (необходимо раскомментировать "#define WRITE_PACKETS_SERIAL" в configs.h прошивки Marauder и скомпилировать её для Wi-Fi-платы) или скачать готовую сборку esp32_marauder_ver_flipper_sd_serial.bin.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/gpio/esp32)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/0xchocolate/flipperzero-wifi-marauder)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/esp32_wifi_marauder)
- [← Все приложения паков](/ru/apps/pack/)
