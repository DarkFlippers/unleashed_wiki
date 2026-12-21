---
title: "BarCode ScannerE"
description: "Емулює сканер штрихкодів для тестування касових апаратів. Навіщо купувати сканер, якщо у вас є Flipper?"
pack: extra
category: "USB"
appid: "bc_scanner"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_bc_scanner_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator"]
---
# BarCode ScannerE

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bc_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Емулює сканер штрихкодів для тестування касових апаратів. Навіщо купувати сканер, якщо у вас є Flipper?

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | USB |
| **Шлях на SD** | `/ext/apps/USB/bc_scanner.fap` |
| **Автор** | Igor Danilov |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/bc_scanner) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/polarikus/flipper-zero_bc_scanner_emulator" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть Flipper через USB (емулює COM-порт на швидкості `19200` бод) або `UART (TX 13 / RX 14)`, а потім відкрийте `Apps → USB → BarCode ScannerE`.
- Для файлового режиму збережіть текстові штрих-коди (включно з керівними символами GS1/GS) із розширенням `.bc` у `/ext/bcscanner`.
- Виберіть файл `.bc` і натисніть `Run` для передачі, доки індикатор не досягне `100%`; натисніть `Run` ще раз для повторної відправки або `Back` для виходу.
- Також підтримується Android-компаньйон (`flipper-zero_bc_scanner_emulator-Android-app`), який сканує штрих-коди та QR камерою телефону й передає їх через BLE RPC без файлів `.bc`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/polarikus/flipper-zero_bc_scanner_emulator)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/bc_scanner)
- [← Усі застосунки пакетів](/ua/apps/pack/)
