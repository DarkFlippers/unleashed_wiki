---
title: "UART Logger"
description: "Запись данных UART (USART/LPUART) на SD-карту в текстовом или HEX-формате."
pack: extra
category: "GPIO"
appid: "uart_logger"
lastUpdated: false
original: ["https://github.com/2p4g0/flipper-uart-logger", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger"]
---
# UART Logger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_logger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Запись данных UART (USART/LPUART) на SD-карту в текстовом или HEX-формате.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `UART` |
| **Путь на SD** | `/ext/apps/GPIO/UART/uart_logger.fap` |
| **Автор** | 2p4g0 |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите последовательное устройство к UART Flipper (`TX` 13 / `RX` 14) или LPUART (`C0`/`C1`).
- Откройте `Apps → GPIO → UART → UART Logger`, выберите текстовый или HEX-формат лога и нажмите `Start` для записи входящих данных в `apps_data`.

## Заметки пака

Запись данных UART (USART/LPUART) в `apps_data` в текстовом или HEX-формате.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/2p4g0/flipper-uart-logger)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Все приложения паков](/ru/apps/pack/)
