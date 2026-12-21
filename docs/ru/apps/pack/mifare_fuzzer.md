---
title: "Mifare Fuzzer"
description: "Эмулирует карты MIFARE Classic с различными UID для проверки реакции считывателя."
pack: extra
category: "NFC"
appid: "mifare_fuzzer"
lastUpdated: false
original: ["https://github.com/spheeere98/mifare_fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer"]
---
# Mifare Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mifare_fuzzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Эмулирует карты MIFARE Classic с различными UID для проверки реакции считывателя.

![Скриншот Mifare Fuzzer на Flipper Zero](/pack/screens/mifare_fuzzer.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Подпапка** | `MIFARE` |
| **Путь на SD** | `/ext/apps/NFC/MIFARE/mifare_fuzzer.fap` |
| **Автор** | @spheeere98 @Sil333033 |
| **Версия** | `1.5` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/mifare_fuzzer) |

## Как пользоваться

- Откройте `Apps → NFC → MIFARE → Mifare Fuzzer` и выберите `Classic 1k`, `Classic 4k`, `Ultralight` или `From file` (`.nfc` в `/ext/nfc`).
- Выберите `Test Values`, `Random Values` или `Load UIDs from file` (списки `.txt` в `/ext/mifare_fuzzer`).
- Поднесите Flipper к считывателю, чтобы перебирать эмулируемые UID и проверять реакцию считывателя.

## Заметки пака

Исправлен сбой при выходе. Обновление: портировано на новый NFC API от @Sil333033.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/spheeere98/mifare_fuzzer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mifare_fuzzer)
- [← Все приложения паков](/ru/apps/pack/)
