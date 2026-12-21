---
title: "DAP Link"
description: "Позволяет использовать Flipper как отладочный программатор для устройств ARM с реализацией протокола CMSIS-DAP."
pack: base
category: "GPIO"
appid: "dap_link"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link"]
---
# DAP Link

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dap_link.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Позволяет использовать Flipper как отладочный программатор для устройств ARM с реализацией протокола CMSIS-DAP.

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/dap_link.fap` |
| **Версия** | `1.4` |
| **Официальный каталог** | [Официальное (OFW)](https://lab.flipper.net/apps/dap_link) |

## Как пользоваться

- Откройте `Apps → GPIO → Programmers → DAP Link` и посмотрите `Help and Pinout` для подключения целевого ARM-устройства по SWD/JTAG и опциональному UART.
- Настройте `SWC SWD Pins`, `UART Pins` или `Swap TX RX` под разводку вашей платы.
- Подключите Flipper к компьютеру по USB, чтобы использовать его как отладчик CMSIS-DAP v1/v2 и мост USB-UART.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dap_link)
- [← Все приложения паков](/ru/apps/pack/)
