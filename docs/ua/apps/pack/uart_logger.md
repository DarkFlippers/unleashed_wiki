---
title: "UART Logger"
description: "Логування даних UART (USART/LPUART) на SD-карту у текстовому або HEX-форматі."
pack: extra
category: "GPIO"
appid: "uart_logger"
lastUpdated: false
original: ["https://github.com/2p4g0/flipper-uart-logger", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger"]
---
# UART Logger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_logger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Логування даних UART (USART/LPUART) на SD-карту у текстовому або HEX-форматі.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `UART` |
| **Шлях на SD** | `/ext/apps/GPIO/UART/uart_logger.fap` |
| **Автор** | 2p4g0 |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть послідовний пристрій до UART Flipper (`TX` 13 / `RX` 14) або LPUART (`C0`/`C1`).
- Відкрийте `Apps → GPIO → UART → UART Logger`, виберіть параметри текстового або hex-логування і натисніть `Start` для запису вхідних даних в `apps_data`.

## Примітки пакету

Записує дані UART (USART/LPUART) в `apps_data` у текстовому або HEX-форматі.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/2p4g0/flipper-uart-logger)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Усі застосунки пакетів](/ua/apps/pack/)
