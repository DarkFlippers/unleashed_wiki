---
title: "MFP Reader"
description: "Считыватель, дампер и эмулятор карт MIFARE Plus SL3."
pack: extra
category: "NFC"
appid: "mfp_reader"
lastUpdated: false
original: ["https://github.com/Defensor7/flipperzero-mfp-reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader"]
---
# MFP Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfp_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Считыватель, дампер и эмулятор карт MIFARE Plus SL3.

![Скриншот MFP Reader на Flipper Zero](/pack/screens/mfp_reader.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Подпапка** | `MIFARE` |
| **Путь на SD** | `/ext/apps/NFC/MIFARE/mfp_reader.fap` |
| **Автор** | Defensor7 |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/mfp_reader) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Defensor7/flipperzero-mfp-reader" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → MIFARE → MFP Reader`, выберите `Read card` и приложите карту MIFARE Plus SL3 к задней стороне Flipper для просмотра `Card Info` (UID, SAK, ATQA, ATS, BCC).
- Нажмите `Right` (`Dump`), чтобы запустить атаку по словарю со встроенными ключами и дополнительными файлами `.dic` на SD-карте; сетка в реальном времени отмечает сектора с найденными `KeyA` и `KeyB`.
- Просматривайте блоки в `View dump`, сохраняйте версионированные дампы `.mfp` в `/ext/apps_data/mfp_reader` или откройте `Saved cards` для `Emulate` или `Delete`.
- Выберите `Writable` (сохраняет записи считывателя) или `Read-only (discard)` для полноценной эмуляции SL3; дампы только для эмуляции также можно поместить в `/ext/mfp_emuonly`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Defensor7/flipperzero-mfp-reader)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mfp_reader)
- [← Все приложения паков](/ru/apps/pack/)
