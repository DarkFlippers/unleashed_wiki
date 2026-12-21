---
title: "Passport Reader"
description: "Чтение электронных паспортов и проездных документов eMRTD по NFC с использованием BAC-аутентификации."
pack: extra
category: "NFC"
appid: "passy"
lastUpdated: false
original: ["https://github.com/bettse/passy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy"]
---
# Passport Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/passy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Чтение электронных паспортов и проездных документов eMRTD по NFC с использованием BAC-аутентификации.

![Скриншот Passport Reader на Flipper Zero](/pack/screens/passy.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/passy.fap` |
| **Автор** | bettse |
| **Версия** | `1.6` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/passy) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/bettse/passy" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → Passport Reader` и введите данные MRZ BAC паспорта: номер паспорта, дату рождения и дату окончания действия.
- Приложите заднюю сторону Flipper Zero плашмя к NFC-чипу биометрического паспорта (ePassport / eMRTD) для аутентификации и чтения данных.
- Включите режим `Debug` на Flipper, чтобы открыть скрытое меню `Advanced` для просмотра дополнительных групп данных (DG).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/bettse/passy)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/passy)
- [← Все приложения паков](/ru/apps/pack/)
