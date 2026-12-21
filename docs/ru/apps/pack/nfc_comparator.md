---
title: "NFC Comparator"
description: "Инструмент для проверки совпадения физической NFC-карты с сохранённым цифровым дампом."
pack: extra
category: "NFC"
appid: "nfc_comparator"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Comparator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator"]
---
# NFC Comparator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_comparator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Инструмент для проверки совпадения физической NFC-карты с сохранённым цифровым дампом.

![Скриншот NFC Comparator на Flipper Zero](/pack/screens/nfc_comparator.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_comparator.fap` |
| **Автор** | acegoal07 |
| **Версия** | `2.3` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/acegoal07/FlipperZero_NFC_Comparator" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → NFC Comparator` и выберите `Compare Tools` или `Finder Tools`.
- Через `Select NFC Card` укажите файл `.nfc` из `/ext/nfc`, затем запустите `Start Physical` (сверяет UID, длину UID и протокол) или `Start Digital` (также сравнивает содержимое NFC).
- В `Finder Tools` можно найти подходящие сохранённые файлы `.nfc` для приложенной физической карты или цифровые дубликаты (включая частичные совпадения по UID и >80% данных).
- В `Settings` можно переключить `Recursive Search` (включён по умолчанию) для поиска в подпапках `/ext/nfc`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/acegoal07/FlipperZero_NFC_Comparator)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator)
- [← Все приложения паков](/ru/apps/pack/)
