---
title: "POCSAG Pager"
description: "Приём и передача сообщений POCSAG 512/1200/2400 на частотах, поддерживаемых CC1101."
pack: base
category: "Sub-GHz"
appid: "pocsag_pager"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager"]
---
# POCSAG Pager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pocsag_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Приём и передача сообщений POCSAG 512/1200/2400 на частотах, поддерживаемых CC1101.

![Скриншот POCSAG Pager на Flipper Zero](/pack/screens/pocsag_pager.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/pocsag_pager.fap` |
| **Автор** | @xMasterX & @Shmuma |
| **Версия** | `2.0` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/pocsag_pager) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/xMasterX/flipper-pager" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → POCSAG Pager` для декодирования POCSAG `512`/`1200`/`2400` бод (2FSK, девиация 9.5 кГц; по умолчанию DAPNET `439.9875 MHz`) или настройте `Frequency` и `Hopping` (встроенный или внешний CC1101).
- Для передачи задайте `Freq (OK:edit)`, `RIC`, `Speed (baud)`, `Type`, `Polarity` и `Text`, затем выберите `>> Send Message <<`.
- Сохраняйте и загружайте пресеты `.txt` в `/ext/apps_data/pocsag_pager/presets` через `Presets (SD)` и `[+] Save Current`.
- Добавляйте свои частоты приёма в `/ext/pocsag/settings.txt` раскомментированными 9-значными строками вида `Frequency: 433000000` (добавляются в конец списка частот).

## Заметки пака

Улучшенный декодер от htotoo.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/xMasterX/flipper-pager)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pocsag_pager)
- [← Все приложения паков](/ru/apps/pack/)
