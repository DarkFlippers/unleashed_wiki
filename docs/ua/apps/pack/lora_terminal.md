---
title: "LoRA_Terminal"
description: "Надсилання та отримання повідомлень через зовнішній UART-трансивер LoRa безпосередньо з Flipper Zero."
pack: extra
category: "GPIO"
appid: "lora_terminal"
lastUpdated: false
original: ["https://github.com/aafksab/LORA-Term", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term"]
---
# LoRA_Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lora_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Надсилання та отримання повідомлень через зовнішній UART-трансивер LoRa безпосередньо з Flipper Zero.

![Скриншот LoRA_Terminal на Flipper Zero](/pack/screens/lora_terminal.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `UART` |
| **Шлях на SD** | `/ext/apps/GPIO/UART/lora_terminal.fap` |
| **Автор** | aafksab |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/aafksab/LORA-Term" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть UART-модуль LoRa до GPIO Flipper: `TX` (пін 13) → `RX` модуля, `RX` (пін 14) → `TX` модуля і `GND` (пін 8 або 18); уникайте живлення модулів від `3.3V` (пін 9), оскільки він не підтримує гаряче підключення.
- Відкрийте `Apps → GPIO → UART → LoRA_Terminal`, щоб задати швидкість обміну, читати UART-логи/відповіді команд і надсилати текстові або швидкі команди.
- Використовуйте спеціальну консольну клавіатуру для введення команд; утримуйте клавіші для доступу до додаткових символів.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/aafksab/LORA-Term)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term)
- [← Усі застосунки пакетів](/ua/apps/pack/)
