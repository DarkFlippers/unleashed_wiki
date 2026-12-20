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

- Подключите плату расширения ESP32-S3 + W5500 (LAN/Wi-Fi) по UART (`TX` 13 / `RX` 14).
- Откройте `Apps → GPIO → ESP32 → SSH Runner`, настройте `Transport`, `Protocol`, `Auth` и `Host Key` / `Trusted Keys`, затем выберите `Connect`.
- Храните `.conf`-профили хостов и скрипты в `/ext/apps_data/ssh_runner` или запустите `Link Test 1 MiB` для проверки пропускной способности.

## Заметки пака

SSH-клиент по LAN или Wi-Fi 2,4 ГГц через модуль ESP32-S3 + W5500 — сохранённые хосты, аутентификация по ключу/паролю, закрепление ключа хоста и скрипты с SD-карты.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://scx.tw/links)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Все приложения паков](/ru/apps/pack/)
