---
title: "MIFARE Classic Editor"
description: "Застосунок для перегляду та редагування файлів .nfc формату MIFARE Classic."
pack: base
category: "NFC"
appid: "mfc_editor"
lastUpdated: false
original: ["https://github.com/TollyH/flipper-apps/tree/main/mfc-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor"]
---
# MIFARE Classic Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfc_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Застосунок для перегляду та редагування файлів .nfc формату MIFARE Classic.

![Скриншот MIFARE Classic Editor на Flipper Zero](/pack/screens/mfc_editor.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | NFC |
| **Підтека** | `MIFARE` |
| **Шлях на SD** | `/ext/apps/NFC/MIFARE/mfc_editor.fap` |
| **Автор** | TollyH |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/mfc_editor) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/TollyH/flipper-apps/tree/main/mfc-editor" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → MIFARE → MIFARE Classic Editor` і завантажте збережений `.nfc`-дамп MIFARE Classic Mini (0.3K), 1K або 4K (4- чи 7-байтний UID).
- Переглядайте дані за секторами й блоками, щоб редагувати сирі блоки або окремі поля (`UID`, `BCC`, `Manufacturer Bytes`, `Key A`, `Key B`, `Access Bits`, `User Byte`).
- На картах із 4-байтним UID використовуйте вбудовану перевірку `BCC` для виявлення й виправлення невалідних байтів BCC; якщо існує тіньовий файл емуляції `.shd`, виберіть, чи редагувати `.nfc`, чи `.shd`.
- Значення бітів доступу в дужках показують очікувані контрольні біти й автоматично виправляються при редагуванні; невалідні контрольні біти назавжди блокують сектор на реальних картах, а доступний для читання `Key B` не може автентифікуватися.

## Примітки пакету

редагування дампів безпосередньо на Flipper.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/TollyH/flipper-apps/tree/main/mfc-editor)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mfc_editor)
- [← Усі застосунки пакетів](/ua/apps/pack/)
