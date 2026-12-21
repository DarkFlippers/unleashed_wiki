---
title: "NFC Maker"
description: "Создание NFC-файлов для Bluetooth MAC-адресов, контактов, ссылок, email, телефонов, текста и Wi-Fi."
pack: base
category: "NFC"
appid: "nfc_maker"
lastUpdated: false
original: ["https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker"]
---
# NFC Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Создание NFC-файлов для Bluetooth MAC-адресов, контактов, ссылок, email, телефонов, текста и Wi-Fi.

![Скриншот NFC Maker на Flipper Zero](/pack/screens/nfc_maker.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_maker.fap` |
| **Автор** | @WillyJL |
| **Версия** | `2.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → NFC Maker` и выберите шаблон NDEF (`HTTPS Link`, `Plain URL`, `WiFi Login`, `Contact Vcard`, `Bluetooth MAC`, `Mail Address`, `Text Note` или `Empty`).
- Выберите тип целевой метки: `NTAG 203/213/215/216`, `NTAG I2C 1K/2K`, `MIFARE Classic 0.3K/1K/4K` или `SLIX`/`SLIX-S`/`SLIX-L`/`SLIX2`.
- Заполните поля (`Open`, `WPA 2 Personal` или `WPA 2 Enterprise` для Wi-Fi) и сохраните созданный файл `.nfc` в `/ext/nfc`.
- Эмулируйте или записывайте файл через `NFC → Saved`; учтите, что iOS/iPhone не поддерживают некоторые типы NDEF, например `Contact Vcard` и `WiFi Login`.

## Заметки пака

Создание меток со ссылками, Wi-Fi и другими данными.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker)
- [← Все приложения паков](/ru/apps/pack/)
