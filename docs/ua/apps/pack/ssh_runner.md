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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/SeanChangX/flipper-ssh-runner" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть модуль ESP32-S3 + W5500 (або Waveshare ESP32-S3-ETH) із прошивкою SSH Runner через UART (`TX` пін 13 / `RX` пін 14).
- Відкрийте `Apps → GPIO → ESP32 → SSH Runner` і налаштуйте Ethernet або 2.4 ГГц Wi-Fi (`Transport`, DHCP/статика), `Auth` та закріплення ключів хоста `Host Key` (`prompt`/`strict`/`off`).
- Автентифікуйтеся паролем або ключами Ed25519/ECDSA/RSA (згенерованими на пристрої чи з SD-карти) і виконуйте однорядкові команди, збережені команди або скрипти з SD.
- Зберігайте профілі хостів `.conf` і скрипти в `/ext/apps_data/ssh_runner` (або редагуйте через USB-компаньйон `sshrunner`); запускайте `Link Test 1 MiB` для перевірки пропускної здатності.

## Примітки пакету

SSH-клієнт через LAN або Wi-Fi 2,4 ГГц за допомогою плати ESP32-S3 + W5500 — збережені хости, авторизація ключем/паролем, закріплення ключів хоста та скрипти на SD-карті.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://scx.tw/links)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Усі застосунки пакетів](/ua/apps/pack/)
