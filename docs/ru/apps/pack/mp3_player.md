---
title: "MP3 Player"
description: "Воспроизведение любых MP3-файлов через встроенный динамик, I2S-усилитель MAX98357A или фильтрованный PAM8403."
pack: extra
category: "Media"
appid: "mp3_player"
lastUpdated: false
original: ["https://github.com/coolshrimp/flipperzero-mp3-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player"]
---
# MP3 Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mp3_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Медиа / Players</span>
</div>

Воспроизведение любых MP3-файлов через встроенный динамик, I2S-усилитель MAX98357A или фильтрованный PAM8403.

![Скриншот MP3 Player на Flipper Zero](/pack/screens/mp3_player.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Медиа |
| **Подпапка** | `Players` |
| **Путь на SD** | `/ext/apps/Media/Players/mp3_player.fap` |
| **Автор** | Coolshrimp |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/mp3_player) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/coolshrimp/flipperzero-mp3-player" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Поместите MP3-файлы в `/ext/music` (или выберите другую папку через встроенный проводник) и откройте `Apps → Media → Players → MP3 Player`.
- Выберите один выход за раз (`Internal`, `MAX98357A` или `PAM8403`) с настройкой громкости, повтора и схемой подключения в приложении; настройки сохраняются в `/ext/apps_data/mp3_player`.
- Подключите внешнее аудио к GPIO `A4`/`A6`/`A7`/`B3` и `5V` (контакт 1); `PAM8403` выводит PDM-поток 500 кГц на `pin 3`/`PA6` и требует внешнего RC ФНЧ.
- Воспроизведение через встроенный пьезодинамик очень тихое и низкого качества из-за ограничений железа; для громкого чистого звука рекомендуется внешний I2S-усилитель `MAX98357A`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/coolshrimp/flipperzero-mp3-player)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mp3_player)
- [← Все приложения паков](/ru/apps/pack/)
