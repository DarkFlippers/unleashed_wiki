---
title: "[WiFi] Scanner"
description: "Интерфейс для модуля сканера Wi-Fi на базе ESP8266."
pack: base
category: "GPIO"
appid: "wifi_scanner"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner"]
---
# [WiFi] Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wifi_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Интерфейс для модуля сканера Wi-Fi на базе ESP8266.

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/wifi_scanner.fap` |
| **Автор** | @SequoiaSan & @xMasterX |
| **Версия** | `1.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите совместимый WiFi-сканер на базе ESP8266 через UART (`TX 13` / `RX 14`) и `5V` GPIO (контакт 1).
- Откройте `Apps → GPIO → ESP32 → [WiFi] Scanner`, чтобы сканировать и отображать ближайшие беспроводные сети.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/gpio/esp32)

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Все приложения паков](/ru/apps/pack/)
