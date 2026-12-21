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

![Скриншот UART Logger на Flipper Zero](/pack/screens/uart_logger.png)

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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/2p4g0/flipper-uart-logger" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите UART с логикой 3.3V: USART `TX` устройства→`pin 14` (`RX`) и `RX`→`pin 13` (`TX`), либо LPUART `TX`→`pin 16` и `RX`→`pin 15`, плюс `GND` (`pin 8` или `18`).
- Откройте `Apps → GPIO → UART → UART Logger` и настройте `Baudrate` (`9600`–`921600`, по умолчанию `115200`), `Pins`, `Mode` (`Text` или 16-байтный `Hex`) и папку `Save in`.
- Нажмите `Start` для автозаписи в `/ext/apps_data/uart_logger/log_YYYYMMDD_HHMMSS.txt` (или выбранную папку на SD).
- На экране лога `OK` ставит на паузу/возобновляет, `Up`/`Down` прокручивает историю, а `Back` останавливает запись с выбором, сохранять ли файл.

## Заметки пака

Запись данных UART (USART/LPUART) в `apps_data` в текстовом или HEX-формате.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/2p4g0/flipper-uart-logger)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← Все приложения паков](/ru/apps/pack/)
