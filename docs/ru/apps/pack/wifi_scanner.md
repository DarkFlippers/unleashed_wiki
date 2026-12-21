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

![Скриншот [WiFi] Scanner на Flipper Zero](/pack/screens/wifi_scanner.png)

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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите ESP8266 (например, Wemos D1 Mini — предпочтительно) или ESP32 с прошивкой WiFi Scanner по UART (`TX` контакт 13 / `RX` контакт 14) и `5V` (`pin 1`).
- Откройте `Apps → GPIO → ESP32 → [WiFi] Scanner` и пролистывайте ближайшие точки доступа кнопками `Up`/`Down`.
- Коротко нажмите `OK` для входа в режим мониторинга выбранной точки, удерживайте `OK` для повторного сканирования или нажмите `Back` для выхода.
- В режиме мониторинга удерживайте `OK` для пересканирования, коротко нажмите `Back` для возврата к списку или удерживайте `Back` для выхода.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/gpio/esp32)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Все приложения паков](/ru/apps/pack/)
