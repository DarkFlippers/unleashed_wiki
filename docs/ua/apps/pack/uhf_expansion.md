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

![Скриншот UHF Expansion на Flipper Zero](/pack/screens/uhf_expansion.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/mtoolstec/fz-uhf-expansion" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть UHF-модуль MTools через USART (115200 бод): `pin 13` (`TX`)→`RX`, `pin 14` (`RX`)→`TX`, `pin 16` (`C0`)→активний низький `RST`, `3.3V`→`VCC`, `pin 18` (`GND`)→`GND`.
- Відкрийте `Apps → GPIO → UHF → UHF Expansion` для `Inventory Scan` (включно з мітками без EPC через TID), `TID Decoder`, `EPC Fuzzing` і `EPC ASCII` (12-символьний редактор 96-бітного EPC).
- Використовуйте `EPC Filter`, щоб подавати сигнал і показувати регістронезалежні збіги ASCII (`Back` редагує фільтр, `Right` перемикає режим лише списку) та вибірково читати/записувати банки EPC, TID або User.
- Налаштуйте регіональні пресети (`FCC`, `ETSI`, `CHN`, власний) і RF-потужність `0`–`20 dBm`; збережені бібліотеки міток містяться в `/ext/apps_data/uhf_expansion/`.

## Примітки пакету

Інвентаризація UHF RFID, читання/запис пам’яті міток, фільтрація EPC, регіональні/частотні пресети (FCC, ETSI, CHN, власні) та бібліотека збережених міток для плати розширення MTools UHF.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/mtoolstec/fz-uhf-expansion)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Усі застосунки пакетів](/ua/apps/pack/)
