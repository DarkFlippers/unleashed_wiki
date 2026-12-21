---
title: "QR Code"
description: "Генерація та відображення QR-кодів на екрані Flipper Zero зі збережених текстових файлів на SD-карті."
pack: extra
category: "Tools"
appid: "qrcode"
lastUpdated: false
original: ["https://github.com/bmatcuk/flipperzero-qrcode", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode"]
---
# QR Code

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/qrcode.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти</span>
</div>

Генерація та відображення QR-кодів на екрані Flipper Zero зі збережених текстових файлів на SD-карті.

![Скриншот QR Code на Flipper Zero](/pack/screens/qrcode.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Шлях на SD** | `/ext/apps/Tools/qrcode.fap` |
| **Автор** | Bob Matcuk |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/qrcode) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/bmatcuk/flipperzero-qrcode" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Створіть текстові файли `.qrcode` у `/ext/qrcodes` із полями `Filetype: QRCode`, `Version: 0` (швидший) і `Message: <text>`.
- Для багаторядкового тексту або ручного кодування використовуйте `Version: 1` із кількома рядками `Message:` та опціональними `QRMode` (`N` числовий тощо), `QRVersion` і `QRECC` саме в такому порядку (автовибір, якщо пропущено).
- Відкрийте `Apps → Tools → QR Code` і виберіть файл `.qrcode` для відображення на екрані.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/bmatcuk/flipperzero-qrcode)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/qrcode)
- [← Усі застосунки пакетів](/ua/apps/pack/)
