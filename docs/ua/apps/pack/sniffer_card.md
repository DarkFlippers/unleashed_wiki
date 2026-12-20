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

- Відкрийте `Apps → NFC → Sniffer Card`, виберіть `Set Sniffer UID` і запишіть цільовий 4- або 7-байтовий UID (із мітки, `.nfc`-дампу чи вручну) на сумісну карту Super Sniffer.
- Прикладіть карту-сніфер до цільового зчитувача принаймні двічі на сектор, щоб зібрати сліди автентифікації MIFARE Classic.
- Виберіть `Read Sniffer Card`, щоб записати nonces у `/ext/nfc/.mfkey32.log` для відновлення ключів у застосунку MFKey.

## Примітки пакету

Зчитує автентифікації MIFARE Classic, перехоплені картою Super Sniffer зі зчитувача, передає їх у MFKey як нонси та дає змогу задати UID карти.

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/DarkFlippers/super-sniffer-card)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Усі застосунки пакетів](/ua/apps/pack/)
