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

![Скриншот UART Logger на Flipper Zero](/pack/screens/uart_logger.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/2p4g0/flipper-uart-logger" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть 3.3V UART: USART `TX` пристрою→`pin 14` (`RX`) і `RX`→`pin 13` (`TX`), або LPUART `TX`→`pin 16` і `RX`→`pin 15`, плюс `GND` (`pin 8` або `18`).
- Відкрийте `Apps → GPIO → UART → UART Logger` і задайте `Baudrate` (`9600`–`921600`, типово `115200`), `Pins`, `Mode` (`Text` або 16-байтний `Hex`) і папку `Save in`.
- Виберіть `Start` для початку автозапису в `/ext/apps_data/uart_logger/log_YYYYMMDD_HHMMSS.txt` (або вашу вибрану папку на SD).
- На екрані логу натисніть `OK` для паузи/продовження, `Up`/`Down` для прокрутки історії та `Back` для зупинки й вибору, чи зберігати файл.

## Примітки пакету

Записує дані UART (USART/LPUART) в `apps_data` у текстовому або HEX-форматі.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/2p4g0/flipper-uart-logger)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Усі застосунки пакетів](/ua/apps/pack/)
