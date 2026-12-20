---
title: "Sniffer Card"
description: "Считывает трассировки аутентификации MIFARE Classic, собранные картой Super Sniffer со считывателя, и сохраняет их как нонсы MFKey32 для подбора ключей в приложении MFKey."
pack: base
category: "NFC"
appid: "sniffer_card"
lastUpdated: false
original: ["https://github.com/DarkFlippers/super-sniffer-card", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card"]
---
# Sniffer Card

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sniffer_card.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Считывает трассировки аутентификации MIFARE Classic, собранные картой Super Sniffer со считывателя, и сохраняет их как нонсы MFKey32 для подбора ключей в приложении MFKey.

![Скриншот Sniffer Card на Flipper Zero](/pack/screens/sniffer_card.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/sniffer_card.fap` |
| **Автор** | mishamyte |
| **Версия** | `0.2` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Откройте `Apps → NFC → Sniffer Card`, выберите `Set Sniffer UID` и скопируйте целевой 4- или 7-байтовый UID (с метки, дампа `.nfc` или вручную) на совместимую карту Super Sniffer.
- Приложите карту-сниффер к целевому считывателю минимум дважды для каждого сектора, чтобы перехватить трассировки аутентификации MIFARE Classic.
- Выберите `Read Sniffer Card`, чтобы записать нонсы в `/ext/nfc/.mfkey32.log` для последующего подбора ключей в приложении MFKey.

## Заметки пака

Чтение перехваченных картой Super Sniffer аутентификаций MIFARE Classic, передача их в MFKey в виде нонсов и задание UID карты.

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/super-sniffer-card)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Все приложения паков](/ru/apps/pack/)
