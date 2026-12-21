---
title: "NFC Magic"
description: "Застосунок для запису на NFC-мітки зі змінюваним сектором 0."
pack: base
category: "NFC"
appid: "nfc_magic"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic"]
---
# NFC Magic

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_magic.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Застосунок для запису на NFC-мітки зі змінюваним сектором 0.

![Скриншот NFC Magic на Flipper Zero](/pack/screens/nfc_magic.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | NFC |
| **Підтека** | `MIFARE` |
| **Шлях на SD** | `/ext/apps/NFC/MIFARE/nfc_magic.fap` |
| **Версія** | `2.4` |
| **Офіційний каталог** | [Офіційний (OFW)](https://lab.flipper.net/apps/nfc_magic) |

## Як користуватися

- Відкрийте `Apps → NFC → MIFARE → NFC Magic` і прикладіть magic-мітку (із перезаписуваним 0-м сектором) до Flipper для її визначення.
- Використовуйте `Write` (із `.nfc`-файлом), `Write UID`, `Dump` або `Wipe` для запису чи очищення мітки.
- За потреби застосовуйте специфічні для чипа функції, як-от `Auth With Password`, `Change password`, `Set Shadow Mode` і перемикачі режиму прямого запису.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nfc_magic)
- [← Усі застосунки пакетів](/ua/apps/pack/)
