---
title: "Ghost ESP"
description: "Застосунок-компаньйон для прошивки Ghost ESP на зовнішній платі ESP32: сканування Wi-Fi і BLE, атаки та пакетні інструменти."
pack: extra
category: "GPIO"
appid: "ghost_esp"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app"]
---
# Ghost ESP

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ghost_esp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Застосунок-компаньйон для прошивки Ghost ESP на зовнішній платі ESP32: сканування Wi-Fi і BLE, атаки та пакетні інструменти.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/ghost_esp.fap` |
| **Автор** | bolknote |
| **Версія** | `1.8.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/hangman) |

## Як користуватися

- Підключіть плату ESP32 із прошивкою Ghost ESP до UART (`TX` 13 / `RX` 14) або LPUART (`C0`/`C1`), а за потреби — 5V (пін 1).
- Відкрийте `Apps → GPIO → ESP32 → Ghost ESP`, щоб користуватися `Network Scan`, `Evil Portal`, `WiFi Connection`, `AirTag`, `Flipper & Skimmer` та `IoT Control`.
- Зберігайте HTML порталів у `/ext/apps_data/ghost/html`; логи, захоплення та `settings.ini` містяться в `/ext/apps_data/ghost_esp/`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Усі застосунки пакетів](/ua/apps/pack/)
