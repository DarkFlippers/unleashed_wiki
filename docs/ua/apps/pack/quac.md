---
title: "Quac!"
description: "Універсальний пульт швидких дій: організовуйте та запускайте дії Sub-GHz, інфрачервоного порту, NFC, RFID і плейлистів з одного меню."
pack: base
category: "Tools"
appid: "quac"
lastUpdated: false
original: ["https://github.com/rdefeo/quac", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac"]
---
# Quac!

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/quac.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Інструменти</span>
</div>

Універсальний пульт швидких дій: організовуйте та запускайте дії Sub-GHz, інфрачервоного порту, NFC, RFID і плейлистів з одного меню.

![Скриншот Quac! на Flipper Zero](/pack/screens/quac.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Інструменти |
| **Шлях на SD** | `/ext/apps/Tools/quac.fap` |
| **Автор** | Roberto De Feo |
| **Версія** | `0.10.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/quac) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/rdefeo/quac" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Спершу запишіть сигнали у стандартних застосунках Flipper, а потім відкрийте `Apps → Tools → Quac!`, щоб запускати `.sub`, `.ir`, `.nfc`, `.rfid`, `.ibtn`, `.picopass` і плейлисти з одного меню.
- Натискайте `OK`, щоб відкрити папку або відтворити сигнал (під час передачі блимає синій світлодіод), `Up`/`Down` для навігації та `Back` для виходу на рівень вище.
- Утримуйте `Right` на елементі, щоб відкрити `* IMPORT ALL *`, `Import Here`, `Import Link Here`, `Create Group`, `Rename` або `Delete`.
- Типова тривалість емуляції (`RFID` 2.5 с; `NFC`/`iButton`/`Picopass` 1 с) і параметри оформлення налаштовуються в `Settings`; `.sub`-файли з динамічним кодом автоматично перезберігають стан лічильника після передачі.

## Примітки пакету

Різні виправлення від @WillyJL, виправлення Last Sub-GHz і файлів посилань від @xMasterX, а також перші виправлення Sub-GHz від Dmitry.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/rdefeo/quac)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/quac)
- [← Усі застосунки пакетів](/ua/apps/pack/)
