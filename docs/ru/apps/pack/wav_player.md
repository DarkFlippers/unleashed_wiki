---
title: "WAV Player"
description: "Аудиоплеер для файлов WAV. Рекомендуется конвертировать в unsigned 8-bit PCM stereo, но могут воспроизводиться и другие форматы."
pack: base
category: "Media"
appid: "wav_player"
lastUpdated: false
original: ["https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player"]
---
# WAV Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wav_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Медиа / Players</span>
</div>

Аудиоплеер для файлов WAV. Рекомендуется конвертировать в unsigned 8-bit PCM stereo, но могут воспроизводиться и другие форматы.

![Скриншот WAV Player на Flipper Zero](/pack/screens/wav_player.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Медиа |
| **Подпапка** | `Players` |
| **Путь на SD** | `/ext/apps/Media/Players/wav_player.fap` |
| **Автор** | @DrZlo13 & (ported, fixed by @xMasterX), (improved by @LTVA1) |
| **Версия** | `1.4` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/wav_player) |

## Как пользоваться

- Поместите 8-битные или 16-битные моно/стерео файлы `.wav` в папку `/ext/wav_player` на microSD-карте.
- Откройте `Apps → Media → Players → WAV Player` и выберите `.wav`-файл для воспроизведения через встроенный динамик.
- При желании можно снимать внешний аудиовыход напрямую с контакта GPIO `A6` (контакт 3).

## Заметки пака

Исправлено и улучшено от LTVA1 -> также выводит звук на пин `PA6` `3(A6)`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/wav_player)
- [← Все приложения паков](/ru/apps/pack/)
