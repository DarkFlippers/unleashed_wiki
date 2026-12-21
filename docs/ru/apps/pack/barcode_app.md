---
title: "Barcode App"
description: "Отображение различных штрихкодов на экране Flipper Zero."
pack: base
category: "Tools"
appid: "barcode_app"
lastUpdated: false
original: ["https://github.com/Kingal1337/flipper-barcode-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen"]
---
# Barcode App

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/barcode_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Инструменты</span>
</div>

Отображение различных штрихкодов на экране Flipper Zero.

![Скриншот Barcode App на Flipper Zero](/pack/screens/barcode_app.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Инструменты |
| **Путь на SD** | `/ext/apps/Tools/barcode_app.fap` |
| **Автор** | @Kingal1337, AzureSky |
| **Версия** | `2.1` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/barcode_app) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Kingal1337/flipper-barcode-generator" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Barcode App` и выберите `Create Barcode` (`Left`/`Right` выбирает формат), `Load Barcode` или `Edit Barcode` (прокрутите форму редактирования вниз для удаления).
- Поддерживает `UPC-A` (11/12 цифр), `EAN-8` (7/8), `EAN-13` (12/13), `Code 39`, `Codabar`, `Code 128` (Set B), `Code 128C` и `QR Code` версии 1 (до 41 цифры, 25 буквенно-цифровых или 17 ASCII-символов).
- Клавиатура ввода ограничивает символы допустимыми для формата; UPC/EAN автоматически вычисляют контрольную цифру при вводе короткой длины, Code 128C дополняет нечётное количество, пробелы и дефисы игнорируются.
- Сохранённые записи `.txt` хранятся в `/ext/apps_data/barcodes`; при ошибке валидации сверьтесь с `Error Codes Info`.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/apps/barcode)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Kingal1337/flipper-barcode-generator)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/barcode_app)
- [← Все приложения паков](/ru/apps/pack/)
