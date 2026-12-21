---
title: "Ghost ESP"
description: "Приложение-компаньон для прошивки Ghost ESP на внешней плате ESP32: сканирование Wi-Fi и BLE, атаки и пакетные инструменты."
pack: extra
category: "GPIO"
appid: "ghost_esp"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app"]
---
# Ghost ESP

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ghost_esp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Приложение-компаньон для прошивки Ghost ESP на внешней плате ESP32: сканирование Wi-Fi и BLE, атаки и пакетные инструменты.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/ghost_esp.fap` |
| **Автор** | bolknote |
| **Версия** | `1.8.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/hangman) |

## Как пользоваться

- Подключите плату ESP32 с прошивкой Ghost ESP к UART (`TX` 13 / `RX` 14) или LPUART (`C0`/`C1`), при необходимости с 5V (контакт 1).
- Откройте `Apps → GPIO → ESP32 → Ghost ESP`, чтобы использовать `Network Scan`, `Evil Portal`, `WiFi Connection`, `AirTag`, `Flipper & Skimmer` и `IoT Control`.
- HTML-файлы портала хранятся в `/ext/apps_data/ghost/html`; логи, захваты и `settings.ini` — в `/ext/apps_data/ghost_esp/`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Все приложения паков](/ru/apps/pack/)
