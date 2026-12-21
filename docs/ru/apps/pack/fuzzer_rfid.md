---
title: "RFID Fuzzer"
description: "Фаззер для считывателей LF RFID."
pack: base
category: "RFID"
appid: "fuzzer_rfid"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# RFID Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Фаззер для считывателей LF RFID.

![Скриншот RFID Fuzzer на Flipper Zero](/pack/screens/fuzzer_rfid.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | RFID |
| **Путь на SD** | `/ext/apps/RFID/fuzzer_rfid.fap` |
| **Автор** | gid9798 xMasterX |
| **Версия** | `1.8` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/fuzzer_rfid) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → RFID → RFID Fuzzer` и выберите протокол `125 kHz` (EM4100, HIDProx, PAC/Stanley, H10301, IoProxXSF, Paradox, Indala26, Viking, Pyramid, Keri, Jablotron, Electra, Idteck, Gallagher, Nexwatch).
- Выберите `Default Values`, `Load UIDs from file` (`.txt` в `/ext/rfidfuzzer`), `Load file` (перебор байтов ключа FlipperFormat) или `BFCustomer ID` (перебор одного байта).
- Настройте задержку (`TD`) и время эмуляции (`EmT`) в диапазоне `0.00`–`8.00s` (короткое `±0.01s`, длинное `±0.10s`); приложение управляет RFID-трактом напрямую, поэтому слишком короткие тайминги могут не распознаваться считывателем.

## Заметки пака

Оригинал: Ganapati & xMasterX.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/rfid/fuzzer)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fuzzer_rfid)
- [← Все приложения паков](/ru/apps/pack/)
