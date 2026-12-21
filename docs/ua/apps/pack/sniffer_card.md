---
title: "Sniffer Card"
description: "Зчитує траси автентифікації MIFARE Classic, зібрані картою Super Sniffer зі зчитувача, і зберігає їх як нонси MFKey32 для відновлення ключів у застосунку MFKey."
pack: base
category: "NFC"
appid: "sniffer_card"
lastUpdated: false
original: ["https://github.com/DarkFlippers/super-sniffer-card", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card"]
---
# Sniffer Card

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sniffer_card.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Зчитує траси автентифікації MIFARE Classic, зібрані картою Super Sniffer зі зчитувача, і зберігає їх як нонси MFKey32 для відновлення ключів у застосунку MFKey.

![Скриншот Sniffer Card на Flipper Zero](/pack/screens/sniffer_card.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/sniffer_card.fap` |
| **Автор** | mishamyte |
| **Версія** | `0.2` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/DarkFlippers/super-sniffer-card" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → Sniffer Card` і виберіть `Set Sniffer UID`, щоб завантажити цільовий UID із мітки, збереженого `.nfc`-дампу або ввести вручну.
- Прикладіть відповідну 4-байтну або 7-байтну карту Super Sniffer до Flipper, щоб записати й перевірити UID (кожна карта приймає лише свою фізичну довжину UID).
- Прикладіть карту-сніфер до цільового зчитувача MIFARE Classic щонайменше двічі на сектор, щоб перехопити нонси автентифікації.
- Запустіть `Read Sniffer Card`, щоб переглянути захоплені сектори, типи ключів і нонси та зберегти їх у `/ext/nfc/.mfkey32.log` для MFKey.

## Примітки пакету

Зчитує автентифікації MIFARE Classic, перехоплені картою Super Sniffer зі зчитувача, передає їх у MFKey як нонси та дає змогу задати UID карти.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/DarkFlippers/super-sniffer-card)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Усі застосунки пакетів](/ua/apps/pack/)
