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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/cool4uma/UART_Terminal/tree/main" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите UART крест-накрест: `pin 13` (`TX`) Flipper → `RX` устройства, `pin 14` (`RX`) → `TX` устройства и `pin 8`/`18` (`GND`) → `GND` (избегайте горячего подключения питания к `3V3` `pin 9`).
- Откройте `Apps → GPIO → UART → UART Terminal`, задайте скорость обмена и контакты UART и просматривайте входящие логи в текстовом или hex-режиме.
- Отправляйте текстовые, AT-, быстрые или сырые hex-команды через встроенную консольную клавиатуру (удерживайте клавиши для ввода доп. символов).

## Заметки пака

Новый режим и другие улучшения от @rnadyrshin.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uart_terminal)
- [← Все приложения паков](/ru/apps/pack/)
