---
title: "UART Terminal"
description: "Управление различными устройствами через интерфейс UART Flipper Zero."
pack: base
category: "GPIO"
appid: "uart_terminal"
lastUpdated: false
original: ["https://github.com/cool4uma/UART_Terminal/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal"]
---
# UART Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Управление различными устройствами через интерфейс UART Flipper Zero.

![Скриншот UART Terminal на Flipper Zero](/pack/screens/uart_terminal.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `UART` |
| **Путь на SD** | `/ext/apps/GPIO/UART/uart_terminal.fap` |
| **Автор** | @cool4uma & @rnadyrshin & (some fixes by @xMasterX) |
| **Версия** | `1.7` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/uart_terminal) |

## Как пользоваться

- Подключите последовательное устройство к UART Flipper (`TX 13` / `RX 14` или альтернативной паре контактов UART) и `GND`.
- Откройте `Apps → GPIO → UART → UART Terminal`, выберите скорость обмена и контакты UART, чтобы просматривать данные в текстовом или HEX-режиме.
- Отправляйте текстовые команды, AT-команды, быстрые команды или сырые бинарные HEX-пакеты прямо из терминала.

## Заметки пака

Новый режим и другие улучшения от @rnadyrshin.

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uart_terminal)
- [← Все приложения паков](/ru/apps/pack/)
