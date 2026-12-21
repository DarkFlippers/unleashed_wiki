---
title: "ATM player"
description: "Музыкальный плеер ATM из игры Arduventure."
pack: extra
category: "Media"
appid: "atm"
lastUpdated: false
original: ["https://github.com/apfxtech/FlipperATM", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM"]
---
# ATM player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/atm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Медиа / Players</span>
</div>

Музыкальный плеер ATM из игры Arduventure.

![Скриншот ATM player на Flipper Zero](/pack/screens/atm.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Медиа |
| **Подпапка** | `Players` |
| **Путь на SD** | `/ext/apps/Media/Players/atm.fap` |
| **Автор** | @apfxtech |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/apfxtech/FlipperATM" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Media → Players → ATM player`, чтобы воспроизводить 4-канальные чиптюн-треки ATMsynth.
- Поместите текстовые DSL-файлы треков `.atm` в `/ext/apps_assets/ATM/`; плеер компилирует их в байткод ATM при загрузке.
- Синтаксис трека использует `ATM1`, опциональный `NAME`, `ENTRY a b c d`, `TRACK ... ENDTRACK` и `END` (поддерживаются комментарии `#`, `NOTE 0..63`, `DELAY`, циклы, темп/громкость/вибрато и сырые байты `DB`).
- Управляйте воспроизведением крестовиной и `OK`, нажмите `Back` для выхода.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/apfxtech/FlipperATM)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipperATM)
- [← Все приложения паков](/ru/apps/pack/)
