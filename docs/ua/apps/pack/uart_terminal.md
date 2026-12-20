---
title: "UART Terminal"
description: "Керування різними пристроями через інтерфейс UART на Flipper Zero."
pack: base
category: "GPIO"
appid: "uart_terminal"
lastUpdated: false
original: ["https://github.com/cool4uma/UART_Terminal/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal"]
---
# UART Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Керування різними пристроями через інтерфейс UART на Flipper Zero.

![Скриншот UART Terminal на Flipper Zero](/pack/screens/uart_terminal.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `UART` |
| **Шлях на SD** | `/ext/apps/GPIO/UART/uart_terminal.fap` |
| **Автор** | @cool4uma & @rnadyrshin & (some fixes by @xMasterX) |
| **Версія** | `1.7` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/uart_terminal) |

## Як користуватися

- Підключіть послідовний пристрій до UART Flipper (`TX 13` / `RX 14` або альтернативної пари пінів UART) і `GND`.
- Відкрийте `Apps → GPIO → UART → UART Terminal`, виберіть швидкість і піни UART та переглядайте дані наживо в текстовому або hex-режимі.
- Надсилайте текстові команди, AT-команди, швидкі команди або сирі двійкові hex-пакети прямо з термінала.

## Примітки пакету

Новий режим та інші покращення від @rnadyrshin.

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uart_terminal)
- [← Усі застосунки пакетів](/ua/apps/pack/)
