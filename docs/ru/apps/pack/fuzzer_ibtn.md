---
title: "iButton Fuzzer"
description: "Фаззер для считывателей iButton."
pack: base
category: "iButton"
appid: "fuzzer_ibtn"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# iButton Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_ibtn.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Фаззер для считывателей iButton.

![Скриншот iButton Fuzzer на Flipper Zero](/pack/screens/fuzzer_ibtn.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | iButton |
| **Путь на SD** | `/ext/apps/iButton/fuzzer_ibtn.fap` |
| **Автор** | gid9798 xMasterX |
| **Версия** | `1.8` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/fuzzer_ibtn) |

## Как пользоваться

- Откройте `Apps → iButton → iButton Fuzzer` и выберите протокол (`DS1990` Dallas, `Metakom` или `Cyfral`), а также встроенный список или словарь `.txt` в `/ext/ibtnfuzzer`.
- Приложите контакты iButton Flipper к считывателю, чтобы проверить стандартные/частые UID и оценить реакцию считывателя.

## Заметки пака

Оригинал: xMasterX.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/ibutton/fuzzer)

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← Все приложения паков](/ru/apps/pack/)
