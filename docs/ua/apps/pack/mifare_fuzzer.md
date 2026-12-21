---
title: "Mifare Fuzzer"
description: "Емулює картки MIFARE Classic із різними UID для перевірки реакції зчитувача."
pack: extra
category: "NFC"
appid: "mifare_fuzzer"
lastUpdated: false
original: ["https://github.com/spheeere98/mifare_fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer"]
---
# Mifare Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mifare_fuzzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Емулює картки MIFARE Classic із різними UID для перевірки реакції зчитувача.

![Скриншот Mifare Fuzzer на Flipper Zero](/pack/screens/mifare_fuzzer.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Підтека** | `MIFARE` |
| **Шлях на SD** | `/ext/apps/NFC/MIFARE/mifare_fuzzer.fap` |
| **Автор** | @spheeere98 @Sil333033 |
| **Версія** | `1.5` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/mifare_fuzzer) |

## Як користуватися

- Відкрийте `Apps → NFC → MIFARE → Mifare Fuzzer` і виберіть `Classic 1k`, `Classic 4k`, `Ultralight` або `From file` (`.nfc` у `/ext/nfc`).
- Виберіть `Test Values`, `Random Values` або `Load UIDs from file` (списки `.txt` у `/ext/mifare_fuzzer`).
- Прикладіть Flipper до зчитувача, щоб перебирати емульовані UID і перевірити реакцію зчитувача.

## Примітки пакету

Виправлено збій під час виходу. / Оновлення: портовано на новий NFC API від @Sil333033.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/spheeere98/mifare_fuzzer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mifare_fuzzer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
