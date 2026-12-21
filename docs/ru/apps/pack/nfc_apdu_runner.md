---
title: "NFC APDU Runner"
description: "Выполнение APDU-команд из файлов скриптов."
pack: extra
category: "NFC"
appid: "nfc_apdu_runner"
lastUpdated: false
original: ["https://github.com/SpenserCai/nfc_apdu_runner", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner"]
---
# NFC APDU Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Выполнение APDU-команд из файлов скриптов.

![Скриншот NFC APDU Runner на Flipper Zero](/pack/screens/nfc_apdu_runner.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_apdu_runner.fap` |
| **Автор** | SpenserCai |
| **Версия** | `0.3` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/nfc_apdu_runner) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/SpenserCai/nfc_apdu_runner" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Сохраните скрипты `.apduscr` в `/ext/apps_data/nfc_apdu_runner` с заголовками `Filetype: APDU Script`, `Version: 1`, `CardType: iso14443_4a` (или `iso14443_4b`) и `Data: ["<HEX>", ...]`.
- Откройте `Apps → NFC → NFC APDU Runner`, выберите `Load Script` и приложите целевую карту ISO14443-4A/4B к задней стороне Flipper для выполнения команд.
- Просматривайте ответы APDU на экране и сохраняйте результаты в файлы `.apdures` для декодирования шаблонов/TLV на веб-платформе NARD.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/SpenserCai/nfc_apdu_runner)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nfc_apdu_runner)
- [← Все приложения паков](/ru/apps/pack/)
