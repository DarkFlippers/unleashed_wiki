---
title: "MFP Reader"
description: "Зчитувач, дампер та емулятор MIFARE Plus SL3."
pack: extra
category: "NFC"
appid: "mfp_reader"
lastUpdated: false
original: ["https://github.com/Defensor7/flipperzero-mfp-reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader"]
---
# MFP Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfp_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Зчитувач, дампер та емулятор MIFARE Plus SL3.

![Скриншот MFP Reader на Flipper Zero](/pack/screens/mfp_reader.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Підтека** | `MIFARE` |
| **Шлях на SD** | `/ext/apps/NFC/MIFARE/mfp_reader.fap` |
| **Автор** | Defensor7 |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/mfp_reader) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Defensor7/flipperzero-mfp-reader" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → MIFARE → MFP Reader`, виберіть `Read card` і прикладіть карту MIFARE Plus SL3 до задньої панелі Flipper, щоб переглянути `Card Info` (UID, SAK, ATQA, ATS, BCC).
- Натисніть `Right` (`Dump`), щоб запустити словникову атаку з вбудованими ключами й додатковими `.dic`-файлами на SD-карті; жива сітка позначає сектори, для яких знайдено обидва ключі `KeyA` і `KeyB`.
- Переглядайте блоки у `View dump`, зберігайте версіоновані дампи `.mfp` у `/ext/apps_data/mfp_reader` або відкрийте `Saved cards` для `Emulate` чи `Delete`.
- Вибирайте `Writable` (зберігає записи зчитувача) або `Read-only (discard)` для повної емуляції SL3; дампи лише для емуляції також можна класти в `/ext/mfp_emuonly`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Defensor7/flipperzero-mfp-reader)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mfp_reader)
- [← Усі застосунки пакетів](/ua/apps/pack/)
