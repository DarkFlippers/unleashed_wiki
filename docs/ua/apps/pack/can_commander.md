---
title: "CAN Commander"
description: "Інструмент діагностики та аналізу шини CAN для зовнішніх модулів MCP2515/CAN: перехоплення фреймів, надсилання повідомлень і перегляд трафіку шини."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Інструмент діагностики та аналізу шини CAN для зовнішніх модулів MCP2515/CAN: перехоплення фреймів, надсилання повідомлень і перегляд трафіку шини.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/can_commander.fap` |
| **Автор** | MatthewKuKanich |
| **Версія** | `2.3` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть зовнішній модуль MCP2515/CAN до UART Flipper (`TX` 13 / `RX` 14) і за потреби 5V (пін 1).
- Відкрийте `Apps → GPIO → CAN Commander`, щоб налаштувати параметри та фільтри `CAN0`/`CAN1`, відстежувати трафік або інжектувати власні байти.
- Керуйте `.cfg`-профілями, конфігами DBC і наборами слотів у `/ext/apps_data/can_commander/`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/MatthewKuKanich/CAN_Commander)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Усі застосунки пакетів](/ua/apps/pack/)
