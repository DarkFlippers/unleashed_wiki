---
title: "Deauther v2"
description: "Работает с ESP8266 Deauther v2 от @SpacehuhnTech (GitHub)."
pack: extra
category: "GPIO"
appid: "esp8266_wifi_deauther_v2"
lastUpdated: false
original: ["https://github.com/Timmotools/flipperzero_esp8266_deautherv2", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther"]
---
# Deauther v2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_wifi_deauther_v2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Работает с ESP8266 Deauther v2 от @SpacehuhnTech (GitHub).

![Скриншот Deauther v2 на Flipper Zero](/pack/screens/esp8266_wifi_deauther_v2.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP8266` |
| **Путь на SD** | `/ext/apps/GPIO/ESP8266/esp8266_wifi_deauther_v2.fap` |
| **Автор** | @Timmotools & @xMasterX |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Timmotools/flipperzero_esp8266_deautherv2" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите NodeMCU/ESP8266 со стандартной прошивкой SpacehuhnTech ESP8266 Deauther v2: `G` → `GND`, `VIN` → `5V` (контакт 1), `RX` → `U_TX` (контакт 13), `TX` → `U_RX` (контакт 14).
- Откройте `Apps → GPIO → ESP8266 → Deauther v2`, чтобы сканировать Wi-Fi цели и запускать команды деаутентификатора прямо с Flipper.
- Кастомная прошивка ESP не требуется — штатные бинарники SpacehuhnTech v2 работают из коробки.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Timmotools/flipperzero_esp8266_deautherv2)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther)
- [← Все приложения паков](/ru/apps/pack/)
