---
title: "LoRA_Terminal"
description: "Отправка и приём сообщений через внешний UART-трансивер LoRa прямо с Flipper Zero."
pack: extra
category: "GPIO"
appid: "lora_terminal"
lastUpdated: false
original: ["https://github.com/aafksab/LORA-Term", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term"]
---
# LoRA_Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lora_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Отправка и приём сообщений через внешний UART-трансивер LoRa прямо с Flipper Zero.

![Скриншот LoRA_Terminal на Flipper Zero](/pack/screens/lora_terminal.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `UART` |
| **Путь на SD** | `/ext/apps/GPIO/UART/lora_terminal.fap` |
| **Автор** | aafksab |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/aafksab/LORA-Term" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите UART-модуль LoRa к GPIO Flipper: `TX` (контакт 13) → `RX` модуля, `RX` (контакт 14) → `TX` модуля и `GND` (контакт 8 или 18); не питайте модули от `3.3V` (контакт 9), так как линия не поддерживает горячее подключение.
- Откройте `Apps → GPIO → UART → LoRA_Terminal`, чтобы выбрать скорость обмена, читать логи/ответы UART и отправлять текстовые или быстрые команды.
- Вводите команды с помощью встроенной консольной клавиатуры; удерживайте клавиши для доступа к дополнительным символам.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/aafksab/LORA-Term)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term)
- [← Все приложения паков](/ru/apps/pack/)
