---
title: "Quac!"
description: "Универсальный пульт быстрого действия: группируйте и запускайте Sub-GHz, ИК, NFC, RFID и плейлисты из одного меню."
pack: base
category: "Tools"
appid: "quac"
lastUpdated: false
original: ["https://github.com/rdefeo/quac", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac"]
---
# Quac!

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/quac.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Инструменты</span>
</div>

Универсальный пульт быстрого действия: группируйте и запускайте Sub-GHz, ИК, NFC, RFID и плейлисты из одного меню.

![Скриншот Quac! на Flipper Zero](/pack/screens/quac.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Инструменты |
| **Путь на SD** | `/ext/apps/Tools/quac.fap` |
| **Автор** | Roberto De Feo |
| **Версия** | `0.10.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/quac) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/rdefeo/quac" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Сначала запишите сигналы в штатных приложениях Flipper, затем откройте `Apps → Tools → Quac!`, чтобы запускать `.sub`, `.ir`, `.nfc`, `.rfid`, `.ibtn`, `.picopass` и плейлисты из одного меню.
- Нажмите `OK`, чтобы открыть папку или отправить сигнал (синий светодиод мигает при передаче), `Up`/`Down` для навигации и `Back` для возврата на уровень выше.
- Удерживайте `Right` на пункте для `* IMPORT ALL *`, `Import Here`, `Import Link Here`, `Create Group`, `Rename` или `Delete`.
- Длительность эмуляции по умолчанию (`RFID` 2.5 с; `NFC`/`iButton`/`Picopass` 1 с) и отображение настраиваются в `Settings`; файлы `.sub` с динамическим кодом автоматически сохраняют счётчик после отправки.

## Заметки пака

Различные исправления от @WillyJL, правки Last SubGHz и Link-файлов от @xMasterX, а также первые правки Sub-GHz от Dmitry.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/rdefeo/quac)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/quac)
- [← Все приложения паков](/ru/apps/pack/)
