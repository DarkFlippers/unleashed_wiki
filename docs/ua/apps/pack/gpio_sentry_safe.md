---
title: "[GPIO] Sentry Safe"
description: "Застосунок, що використовує вразливість для відкриття електронних сейфів Sentry Safe та Master Lock без PIN-коду через піни UART."
pack: base
category: "GPIO"
appid: "gpio_sentry_safe"
lastUpdated: false
original: ["https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe"]
---
# [GPIO] Sentry Safe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_sentry_safe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Застосунок, що використовує вразливість для відкриття електронних сейфів Sentry Safe та Master Lock без PIN-коду через піни UART.

![Скриншот [GPIO] Sentry Safe на Flipper Zero](/pack/screens/gpio_sentry_safe.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/gpio_sentry_safe.fap` |
| **Автор** | @H4ckd4ddy & @xMasterX (ported to latest firmware) |
| **Версія** | `2.0` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/gpio_sentry_safe) |

## Як користуватися

- Відкрийте `Apps → GPIO → [GPIO] Sentry Safe` та утримуйте `OK`, щоб відкрити схему підключення (прокрутка — `Up`/`Down`).
- Підключіть лінії UART сейфа до GPIO Flipper відповідно до вбудованої довідки.
- Задайте 5-значний код (або `00000` для скидання), виберіть `P` (Primary) або `S` (Secondary) і натисніть `OK`, щоб надіслати пакет розблокування.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/apps/sentry-safe)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gpio_sentry_safe)
- [← Усі застосунки пакетів](/ua/apps/pack/)
