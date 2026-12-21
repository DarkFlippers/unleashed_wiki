---
title: "Sub-GHz WarDriving"
description: "Збір та автозбереження Sub-GHz сигналів із GPS-модулем (NMEA-UART), на базі функцій Momentum FW (від @WillyJL)."
pack: base
category: "Sub-GHz"
appid: "subghz_wardriving"
lastUpdated: false
original: ["https://github.com/Dmitry422/subghz_wardriving", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving"]
---
# Sub-GHz WarDriving

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_wardriving.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Збір та автозбереження Sub-GHz сигналів із GPS-модулем (NMEA-UART), на базі функцій Momentum FW (від @WillyJL).

![Скриншот Sub-GHz WarDriving на Flipper Zero](/pack/screens/subghz_wardriving.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/subghz_wardriving.fap` |
| **Автор** | Dmitry422 |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть NMEA GPS-модуль через UART (`TX 13` / `RX 14` або LPUART `C0`/`C1`), а потім відкрийте `Apps → Sub-GHz → Sub-GHz WarDriving`.
- Налаштуйте `GPS source`, `GPS Baudrate`, `GPS Pins`, `Module`, `Frequency` і `Modulation` (а також `Bin RAW` або `Remove Duplicates`).
- Запустіть сканування для автоматичного збереження Sub-GHz захоплень із геомітками у `/ext/subghz/wardriving`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Dmitry422/subghz_wardriving)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving)
- [← Усі застосунки пакетів](/ua/apps/pack/)
