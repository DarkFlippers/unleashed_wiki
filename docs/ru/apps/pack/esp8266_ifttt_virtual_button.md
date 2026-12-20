---
title: "IFTTT Btn"
description: "Отправка вебхуков IFTTT по Wi-Fi через внешнюю плату ESP8266, подключённую к GPIO."
pack: extra
category: "GPIO"
appid: "esp8266_ifttt_virtual_button"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt"]
---
# IFTTT Btn

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_ifttt_virtual_button.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Отправка вебхуков IFTTT по Wi-Fi через внешнюю плату ESP8266, подключённую к GPIO.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP8266` |
| **Путь на SD** | `/ext/apps/GPIO/ESP8266/esp8266_ifttt_virtual_button.fap` |
| **Автор** | bolknote |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/hangman) |

## Как пользоваться

- Подключите плату ESP8266 к UART Flipper (`TX` 13 / `RX` 14) и задайте учётные данные в `/ext/apps_data/ifttt/config/config.settings`.
- Откройте `Apps → GPIO → ESP8266 → IFTTT Btn` и выберите `Send IFTTT command` для вызова вашего вебхука.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Все приложения паков](/ru/apps/pack/)
