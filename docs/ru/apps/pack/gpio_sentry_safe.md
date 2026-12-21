---
title: "[GPIO] Sentry Safe"
description: "Приложение, использующее уязвимость для открытия электронных сейфов Sentry Safe и Master Lock без PIN-кода через контакты UART."
pack: base
category: "GPIO"
appid: "gpio_sentry_safe"
lastUpdated: false
original: ["https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe"]
---
# [GPIO] Sentry Safe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_sentry_safe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Приложение, использующее уязвимость для открытия электронных сейфов Sentry Safe и Master Lock без PIN-кода через контакты UART.

![Скриншот [GPIO] Sentry Safe на Flipper Zero](/pack/screens/gpio_sentry_safe.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/gpio_sentry_safe.fap` |
| **Автор** | @H4ckd4ddy & @xMasterX (ported to latest firmware) |
| **Версия** | `2.0` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/gpio_sentry_safe) |

## Как пользоваться

- Откройте `Apps → GPIO → [GPIO] Sentry Safe` и удерживайте `OK`, чтобы открыть схему подключения (прокрутка кнопками `Up`/`Down`).
- Подключите линии UART сейфа к GPIO Flipper согласно встроенной справке приложения.
- Выберите 5-значный код (или `00000` для сброса), укажите `P` (основной) или `S` (дополнительный) и нажмите `OK` для отправки команды открытия.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/apps/sentry-safe)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gpio_sentry_safe)
- [← Все приложения паков](/ru/apps/pack/)
