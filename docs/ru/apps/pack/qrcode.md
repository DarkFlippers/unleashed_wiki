---
title: "QR Code"
description: "Генерация и отображение QR-кодов на экране Flipper Zero из текстовых файлов на SD-карте."
pack: extra
category: "Tools"
appid: "qrcode"
lastUpdated: false
original: ["https://github.com/bmatcuk/flipperzero-qrcode", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode"]
---
# QR Code

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/qrcode.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты</span>
</div>

Генерация и отображение QR-кодов на экране Flipper Zero из текстовых файлов на SD-карте.

![Скриншот QR Code на Flipper Zero](/pack/screens/qrcode.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Путь на SD** | `/ext/apps/Tools/qrcode.fap` |
| **Автор** | Bob Matcuk |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/qrcode) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/bmatcuk/flipperzero-qrcode" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Создайте текстовые файлы `.qrcode` в `/ext/qrcodes` с полями `Filetype: QRCode`, `Version: 0` (быстрее) и `Message: <text>`.
- Для многострочного текста или ручной кодировки используйте `Version: 1` с несколькими строками `Message:` и опциональными `QRMode` (`N` цифровой и т.д.), `QRVersion` и `QRECC` в указанном порядке (подбираются автоматически, если опущены).
- Откройте `Apps → Tools → QR Code` и выберите файл `.qrcode` для отображения на экране.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/bmatcuk/flipperzero-qrcode)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/qrcode)
- [← Все приложения паков](/ru/apps/pack/)
