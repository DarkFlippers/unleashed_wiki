---
title: "Sub-GHz WarDriving"
description: "Сбор и автосохранение Sub-GHz-сигналов с GPS-модулем (NMEA-UART) на базе наработок из Momentum FW (от @WillyJL)."
pack: base
category: "Sub-GHz"
appid: "subghz_wardriving"
lastUpdated: false
original: ["https://github.com/Dmitry422/subghz_wardriving", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving"]
---
# Sub-GHz WarDriving

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_wardriving.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Сбор и автосохранение Sub-GHz-сигналов с GPS-модулем (NMEA-UART) на базе наработок из Momentum FW (от @WillyJL).

![Скриншот Sub-GHz WarDriving на Flipper Zero](/pack/screens/subghz_wardriving.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/subghz_wardriving.fap` |
| **Автор** | Dmitry422 |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите GPS-модуль NMEA по UART (`TX 13` / `RX 14` или LPUART `C0`/`C1`), затем откройте `Apps → Sub-GHz → Sub-GHz WarDriving`.
- Настройте `GPS source`, `GPS Baudrate`, `GPS Pins`, `Module`, `Frequency` и `Modulation` (а также `Bin RAW` или `Remove Duplicates`).
- Запустите сканирование для автоматического сохранения перехватов Sub-GHz с геотегами в `/ext/subghz/wardriving`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Dmitry422/subghz_wardriving)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving)
- [← Все приложения паков](/ru/apps/pack/)
