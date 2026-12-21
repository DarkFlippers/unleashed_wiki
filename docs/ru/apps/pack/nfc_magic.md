---
title: "NFC Magic"
description: "Приложение для записи на NFC-метки с перезаписываемым нулевым сектором."
pack: base
category: "NFC"
appid: "nfc_magic"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic"]
---
# NFC Magic

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_magic.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Приложение для записи на NFC-метки с перезаписываемым нулевым сектором.

![Скриншот NFC Magic на Flipper Zero](/pack/screens/nfc_magic.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | NFC |
| **Подпапка** | `MIFARE` |
| **Путь на SD** | `/ext/apps/NFC/MIFARE/nfc_magic.fap` |
| **Версия** | `2.4` |
| **Официальный каталог** | [Официальное (OFW)](https://lab.flipper.net/apps/nfc_magic) |

## Как пользоваться

- Откройте `Apps → NFC → MIFARE → NFC Magic` и приложите magic-метку (с перезаписываемым сектором 0) к Flipper для её определения.
- Используйте `Write` (с файлом `.nfc`), `Write UID`, `Dump` или `Wipe` для записи или очистки метки.
- При необходимости запускайте специфичные для чипа опции: `Auth With Password`, `Change password`, `Set Shadow Mode` и переключатели Direct Write Mode.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nfc_magic)
- [← Все приложения паков](/ru/apps/pack/)
