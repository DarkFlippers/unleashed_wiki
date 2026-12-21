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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → iButton → iButton Fuzzer` и выберите протокол (`DS1990` Dallas, `Metakom` или `Cyfral`).
- Выберите режим атаки: `Default Values` (встроенный список), `Load UIDs from file` (свой `.txt` в `/ext/ibtnfuzzer`), `Load file` (перебор байтов ключа FlipperFormat) или `BFCustomer ID` (перебор одного байта).
- Настройте задержку (`TD`) и время эмуляции (`EmT`) от `0.00` до `8.00s` (короткое нажатие `±0.01s`, длинное `±0.10s`; `0.00` задаёт минимальную ненулевую задержку), прижимая контакты к считывателю.

## Заметки пака

Оригинал: xMasterX.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/ibutton/fuzzer)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← Все приложения паков](/ru/apps/pack/)
