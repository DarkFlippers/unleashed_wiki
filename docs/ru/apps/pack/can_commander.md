---
title: "CAN Commander"
description: "Инструмент диагностики и анализа CAN-шины для внешних модулей MCP2515/CAN: перехват кадров, отправка сообщений и просмотр трафика шины."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Инструмент диагностики и анализа CAN-шины для внешних модулей MCP2515/CAN: перехват кадров, отправка сообщений и просмотр трафика шины.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/can_commander.fap` |
| **Автор** | MatthewKuKanich |
| **Версия** | `2.3` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите внешний модуль MCP2515/CAN к UART Flipper (`TX` 13 / `RX` 14) и 5V (контакт 1) при необходимости.
- Откройте `Apps → GPIO → CAN Commander`, чтобы настроить параметры и фильтры `CAN0`/`CAN1`, отслеживать трафик или отправлять произвольные байты.
- Управляйте профилями `.cfg`, конфигурациями DBC и наборами слотов в `/ext/apps_data/can_commander/`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/MatthewKuKanich/CAN_Commander)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Все приложения паков](/ru/apps/pack/)
