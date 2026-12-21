---
title: "Flipper Share NFC"
description: "Пряма передача файлів між пристроями Flipper через NFC."
pack: base
category: "NFC"
appid: "flipper_share_nfc"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc"]
---
# Flipper Share NFC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_nfc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Пряма передача файлів між пристроями Flipper через NFC.

![Скриншот Flipper Share NFC на Flipper Zero](/pack/screens/flipper_share_nfc.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/flipper_share_nfc.fap` |
| **Автор** | @lomalkin |
| **Версія** | `1.5` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/flipper_share_nfc) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- На Flipper-приймачі відкрийте `Apps → NFC → Flipper Share NFC` і виберіть `Receive via NFC`; на відправнику виберіть `Send via NFC`, вкажіть файл і натисніть `OK`.
- Притуліть NFC-антени обох Flipper (верхній/задній край) одну до одної; передача працює на швидкості ~7 КБ/с через ISO14443-3A (найшвидший транспорт Flipper Share).
- Перервані передачі автоматично продовжуються після повторного дотику антен; перевірені за MD5 файли зберігаються в `/ext/inbox/`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_share_nfc)
- [← Усі застосунки пакетів](/ua/apps/pack/)
