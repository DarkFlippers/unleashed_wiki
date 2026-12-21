---
title: "T5577 Raw Writer"
description: "Прямая запись сырых блоков конфигурации и данных на 125 кГц RFID-метки T5577."
pack: extra
category: "RFID"
appid: "t5577_writer"
lastUpdated: false
original: ["https://github.com/zinongli/T5577_Raw_Writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer"]
---
# T5577 Raw Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Прямая запись сырых блоков конфигурации и данных на 125 кГц RFID-метки T5577.

![Скриншот T5577 Raw Writer на Flipper Zero](/pack/screens/t5577_writer.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | RFID |
| **Путь на SD** | `/ext/apps/RFID/t5577_writer.fap` |
| **Автор** | Torron |
| **Версия** | `1.2` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/t5577_writer) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/zinongli/T5577_Raw_Writer" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → RFID → T5577 Raw Writer` и выберите `Config` для настройки модуляции, тактовой частоты RF, числа блоков и данных, либо `Load` для загрузки файла `.t5577`.
- Приложите метку T5577 125 кГц к задней стороне Flipper и нажмите `Write`, либо выберите `Save` для сохранения конфигурации.
- Примечание: конфигурация `.t5577` читается исключительно из данных блока 0 — правка текстовых полей (`Modulation`, `RF Clock`, `Number of User Blocks`) в файле ни на что не влияет.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/zinongli/T5577_Raw_Writer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/t5577_writer)
- [← Все приложения паков](/ru/apps/pack/)
