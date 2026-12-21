---
title: "BarCode ScannerE"
description: "Эмулирует сканер штрихкодов для тестирования касс. Зачем покупать сканер, если есть Flipper?"
pack: extra
category: "USB"
appid: "bc_scanner"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_bc_scanner_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator"]
---
# BarCode ScannerE

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bc_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Эмулирует сканер штрихкодов для тестирования касс. Зачем покупать сканер, если есть Flipper?

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | USB |
| **Путь на SD** | `/ext/apps/USB/bc_scanner.fap` |
| **Автор** | Igor Danilov |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/bc_scanner) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/polarikus/flipper-zero_bc_scanner_emulator" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите Flipper по USB (эмулирует COM-порт на `19200` бод) или через `UART (TX 13 / RX 14)`, затем откройте `Apps → USB → BarCode ScannerE`.
- Для файлового режима сохраните текстовые штрихкоды (включая управляющие символы GS1/GS) с расширением `.bc` в `/ext/bcscanner`.
- Выберите файл `.bc` и нажмите `Run`, чтобы передавать данные до достижения `100%` на экране; нажмите `Run` снова для повторной отправки или `Back` для выхода.
- Также поддерживается Android-приложение (`flipper-zero_bc_scanner_emulator-Android-app`), сканирующее штрихкоды и QR камерой телефона и пересылающее их по BLE RPC без файлов `.bc`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/polarikus/flipper-zero_bc_scanner_emulator)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/bc_scanner)
- [← Все приложения паков](/ru/apps/pack/)
