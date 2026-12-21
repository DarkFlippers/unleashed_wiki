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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/DarkFlippers/super-sniffer-card" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → Sniffer Card` и выберите `Set Sniffer UID`, чтобы загрузить целевой UID с метки, из сохранённого дампа `.nfc` или ввести вручную.
- Приложите совместимую 4- или 7-байтную карту Super Sniffer к Flipper для записи и проверки UID (каждая карта принимает только свою физическую длину UID).
- Приложите карту-сниффер к целевому считывателю MIFARE Classic не менее двух раз на сектор для захвата nonce аутентификации.
- Запустите `Read Sniffer Card` для просмотра захваченных секторов, типов ключей и nonce, и сохраните их в `/ext/nfc/.mfkey32.log` для MFKey.

## Заметки пака

Чтение перехваченных картой Super Sniffer аутентификаций MIFARE Classic, передача их в MFKey в виде нонсов и задание UID карты.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/super-sniffer-card)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Все приложения паков](/ru/apps/pack/)
