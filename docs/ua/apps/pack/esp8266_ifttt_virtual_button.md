---
title: "IFTTT Btn"
description: "Запуск вебхуків IFTTT через Wi-Fi за допомогою зовнішньої плати ESP8266, підключеної до GPIO."
pack: extra
category: "GPIO"
appid: "esp8266_ifttt_virtual_button"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt"]
---
# IFTTT Btn

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_ifttt_virtual_button.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Запуск вебхуків IFTTT через Wi-Fi за допомогою зовнішньої плати ESP8266, підключеної до GPIO.

![Скриншот IFTTT Btn на Flipper Zero](/pack/screens/esp8266_ifttt_virtual_button.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP8266` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP8266/esp8266_ifttt_virtual_button.fap` |
| **Автор** | bolknote |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/hangman) |

## Як користуватися

- Підключіть плату ESP8266 до UART Flipper (`TX` 13 / `RX` 14) і налаштуйте облікові дані в `/ext/apps_data/ifttt/config/config.settings`.
- Відкрийте `Apps → GPIO → ESP8266 → IFTTT Btn` і виберіть `Send IFTTT command`, щоб викликати ваш вебхук.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Усі застосунки пакетів](/ua/apps/pack/)
