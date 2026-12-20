---
title: "SSH Runner"
description: "Запуск SSH-команд і скриптів із SD-карти через модуль розширення ESP32-S3 + W5500 (LAN/Wi-Fi)."
pack: extra
category: "GPIO"
appid: "ssh_runner"
lastUpdated: false
original: ["https://scx.tw/links", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner"]
---
# SSH Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssh_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Запуск SSH-команд і скриптів із SD-карти через модуль розширення ESP32-S3 + W5500 (LAN/Wi-Fi).

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/ssh_runner.fap` |
| **Автор** | SeanChangX |
| **Версія** | `0.3` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть плату розширення ESP32-S3 + W5500 (LAN/Wi-Fi) через UART (`TX` 13 / `RX` 14).
- Відкрийте `Apps → GPIO → ESP32 → SSH Runner`, налаштуйте `Transport`, `Protocol`, `Auth` і `Host Key` / `Trusted Keys`, а потім виберіть `Connect`.
- Зберігайте `.conf`-профілі хостів і скрипти з SD-карти у `/ext/apps_data/ssh_runner` або запустіть `Link Test 1 MiB` для перевірки пропускної здатності.

## Примітки пакету

SSH-клієнт через LAN або Wi-Fi 2,4 ГГц за допомогою плати ESP32-S3 + W5500 — збережені хости, авторизація ключем/паролем, закріплення ключів хоста та скрипти на SD-карті.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://scx.tw/links)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Усі застосунки пакетів](/ua/apps/pack/)
