---
title: "AVR Flasher"
description: "Приложение для прошивки микроконтроллеров AVR."
pack: base
category: "GPIO"
appid: "avr_isp"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/avr_isp_programmer"]
---
# AVR Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/avr_isp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Приложение для прошивки микроконтроллеров AVR.

![Скриншот AVR Flasher на Flipper Zero](/pack/screens/avr_isp.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/avr_isp.fap` |
| **Версия** | `1.5` |
| **Официальный каталог** | [Официальное (OFW)](https://lab.flipper.net/apps/avr_isp) |

## Как пользоваться

- Откройте `Apps → GPIO → Programmers → AVR Flasher` и проверьте `Wiring`, чтобы узнать точную распиновку ISP перед подключением микроконтроллера AVR.
- Используйте `Dump AVR` для создания резервной копии памяти чипа, `Flash AVR` для записи прошивки с SD-карты или `ISP Programmer` для прошивки с ПК.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/avr_isp_programmer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/avr_isp)
- [← Все приложения паков](/ru/apps/pack/)
