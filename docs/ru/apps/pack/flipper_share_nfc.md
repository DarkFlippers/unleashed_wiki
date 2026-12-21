---
title: "Flipper Share NFC"
description: "Прямая передача файлов между Flipper Zero через NFC."
pack: base
category: "NFC"
appid: "flipper_share_nfc"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc"]
---
# Flipper Share NFC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_nfc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Прямая передача файлов между Flipper Zero через NFC.

![Скриншот Flipper Share NFC на Flipper Zero](/pack/screens/flipper_share_nfc.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/flipper_share_nfc.fap` |
| **Автор** | @lomalkin |
| **Версия** | `1.5` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flipper_share_nfc) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- На принимающем Flipper откройте `Apps → NFC → Flipper Share NFC` и выберите `Receive via NFC`; на отправляющем выберите `Send via NFC`, укажите файл и нажмите `OK`.
- Приложите NFC-антенны (верхнюю/заднюю грань) обоих Flipper вплотную; передача идёт на скорости ~7 КБ/с по ISO14443-3A (самый быстрый транспорт Flipper Share).
- Прерванная передача автоматически возобновляется при повторном контакте антенн; проверенные по MD5 файлы сохраняются в `/ext/inbox/`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_share_nfc)
- [← Все приложения паков](/ru/apps/pack/)
