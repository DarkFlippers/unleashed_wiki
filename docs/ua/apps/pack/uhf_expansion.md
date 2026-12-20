---
title: "UHF Expansion"
description: "Зчитувач інвентаризації UHF RFID через GPIO UART."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Зчитувач інвентаризації UHF RFID через GPIO UART.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `UHF` |
| **Шлях на SD** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Автор** | MTools Tec |
| **Версія** | `1.9` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/uhf_expansion) |

## Як користуватися

- Підключіть плату розширення MTools UHF до UART Flipper (`TX` 13 / `RX` 14) та пінів керування `A7` (пін 2) і `C0` (пін 16).
- Відкрийте `Apps → GPIO → UHF → UHF Expansion`, щоб виконувати сканування інвентарю, фільтрувати EPC, читати/записувати пам'ять міток і задавати регіональні пресети (FCC, ETSI, CHN, власні).
- Збережені бібліотеки міток зберігаються у `/ext/apps_data/uhf_expansion/`.

## Примітки пакету

Інвентаризація UHF RFID, читання/запис пам’яті міток, фільтрація EPC, регіональні/частотні пресети (FCC, ETSI, CHN, власні) та бібліотека збережених міток для плати розширення MTools UHF.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/mtoolstec/fz-uhf-expansion)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Усі застосунки пакетів](/ua/apps/pack/)
