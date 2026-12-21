---
title: "CCID Emu"
description: "Эмулирует USB-считыватель смарт-карт (CCID) с картой ISO7816 T=0."
pack: extra
category: "USB"
appid: "ccid_test"
lastUpdated: false
original: ["https://github.com/kidbomb/flipper-ccid-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app"]
---
# CCID Emu

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ccid_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Эмулирует USB-считыватель смарт-карт (CCID) с картой ISO7816 T=0.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | USB |
| **Путь на SD** | `/ext/apps/USB/ccid_test.fap` |
| **Автор** | Filipe Rodrigues |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/ccid_test) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/kidbomb/flipper-ccid-app" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите Flipper по USB-C и откройте `Apps → USB → CCID Emu`; устройство определится как USB CCID-ридер смарт-карт (`VID 0x076B`, `PID 0x3A21`) с автоматически вставленной виртуальной картой ISO7816 `T=0` (`ATR 3B 00`).
- Взаимодействуйте с ним через PC/SC-клиент на хосте, например `pcsc_scan` или `opensc-tool` (в Linux требуется запущенный `pcscd`; поддерживаются короткие APDU до 255 байт).
- Выбирайте `Insert smartcard` или `Remove smartcard` для имитации событий карты и нажмите `Back` для выхода и возврата обычного режима USB Flipper.
- Эмулятор предназначен только для разработки и тестирования: он отвечает на тестовые APDU, не умеет читать или клонировать физические карты, а USB-консоль недоступна во время работы.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/kidbomb/flipper-ccid-app)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ccid_test)
- [← Все приложения паков](/ru/apps/pack/)
