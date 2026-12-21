---
title: "NFC Maker"
description: "Створення NFC-файлів для Bluetooth MAC-адрес, контактів, посилань, e-mail, телефонів, тексту та Wi-Fi."
pack: base
category: "NFC"
appid: "nfc_maker"
lastUpdated: false
original: ["https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker"]
---
# NFC Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Створення NFC-файлів для Bluetooth MAC-адрес, контактів, посилань, e-mail, телефонів, тексту та Wi-Fi.

![Скриншот NFC Maker на Flipper Zero](/pack/screens/nfc_maker.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/nfc_maker.fap` |
| **Автор** | @WillyJL |
| **Версія** | `2.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → NFC Maker` і виберіть шаблон NDEF (`HTTPS Link`, `Plain URL`, `WiFi Login`, `Contact Vcard`, `Bluetooth MAC`, `Mail Address`, `Text Note` або `Empty`).
- Виберіть цільовий тип мітки: `NTAG 203/213/215/216`, `NTAG I2C 1K/2K`, `MIFARE Classic 0.3K/1K/4K` або `SLIX`/`SLIX-S`/`SLIX-L`/`SLIX2`.
- Заповніть поля (`Open`, `WPA 2 Personal` або `WPA 2 Enterprise` для Wi-Fi) і збережіть згенерований файл `.nfc` у `/ext/nfc`.
- Емулюйте або записуйте збережений файл із `NFC → Saved`; зверніть увагу, що iOS/iPhone не підтримують деякі типи NDEF, як-от `Contact Vcard` і `WiFi Login`.

## Примітки пакету

створення міток із URL, Wi-Fi та іншими даними.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker)
- [← Усі застосунки пакетів](/ua/apps/pack/)
