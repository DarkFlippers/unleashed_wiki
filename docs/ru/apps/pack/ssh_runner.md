---
title: "SSH Runner"
description: "Выполнение SSH-команд и скриптов с SD-карты через модуль расширения ESP32-S3 + W5500 (LAN/Wi-Fi)."
pack: extra
category: "GPIO"
appid: "ssh_runner"
lastUpdated: false
original: ["https://scx.tw/links", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner"]
---
# SSH Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssh_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Выполнение SSH-команд и скриптов с SD-карты через модуль расширения ESP32-S3 + W5500 (LAN/Wi-Fi).

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/ssh_runner.fap` |
| **Автор** | SeanChangX |
| **Версия** | `0.3` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/SeanChangX/flipper-ssh-runner" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите модуль ESP32-S3 + W5500 (или Waveshare ESP32-S3-ETH) с прошивкой SSH Runner по UART (`TX` контакт 13 / `RX` контакт 14).
- Откройте `Apps → GPIO → ESP32 → SSH Runner` и настройте Ethernet или Wi-Fi 2.4 ГГц (`Transport`, DHCP/статика), `Auth` и проверку ключей хоста `Host Key` (`prompt`/`strict`/`off`).
- Авторизуйтесь по паролю или ключам Ed25519/ECDSA/RSA (сгенерированным на устройстве или с SD) и запускайте однострочники, сохранённые команды или скрипты с SD.
- Храните профили хостов `.conf` и скрипты в `/ext/apps_data/ssh_runner` (или редактируйте через USB-утилиту `sshrunner`); проверяйте пропускную способность через `Link Test 1 MiB`.

## Заметки пака

SSH-клиент по LAN или Wi-Fi 2,4 ГГц через модуль ESP32-S3 + W5500 — сохранённые хосты, аутентификация по ключу/паролю, закрепление ключа хоста и скрипты с SD-карты.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://scx.tw/links)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Все приложения паков](/ru/apps/pack/)
