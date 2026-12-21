---
title: "Mine Sweeper"
description: "Реализация игры «Сапёр» для Flipper Zero."
pack: base
category: "Games"
appid: "minesweeper_redux"
lastUpdated: false
original: ["https://github.com/squee72564/F0_Minesweeper_Fap", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper"]
---
# Mine Sweeper

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/minesweeper_redux.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Игры / Puzzle</span>
</div>

Реализация игры «Сапёр» для Flipper Zero.

![Скриншот Mine Sweeper на Flipper Zero](/pack/screens/minesweeper_redux.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Игры |
| **Подпапка** | `Puzzle` |
| **Путь на SD** | `/ext/apps/Games/Puzzle/minesweeper_redux.fap` |
| **Автор** | Alexander Rodriguez |
| **Версия** | `1.6` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/minesweeper) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/squee72564/F0_Minesweeper_Fap" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Games → Puzzle → Mine Sweeper` для игры; углы безопасны на старте, а при включённой опции `Ensure Solvable` клетка `(0,0)` гарантированно решается без угадывания.
- Перемещайтесь крестовиной (удерживайте для быстрого движения), нажимайте `OK` для открытия клетки и удерживайте `OK` на открытой цифре с расставленными флажками, чтобы открыть соседние клетки.
- Удерживайте `Back` на закрытой клетке для установки/снятия флажка или удерживайте `Back` на открытой клетке для перехода к ближайшим закрытым клеткам.
- Нажмите `Back` для открытия настроек и выберите `Difficulty`, `Board Width`, `Board Height`, `Ensure Solvable`, `Wrap`, `Feedback` и `Right For Info`.

## Заметки пака

В официальном каталоге опубликована старая версия от @panki27, будет заменена версией redux от @squee72564.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/squee72564/F0_Minesweeper_Fap)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/minesweeper)
- [← Все приложения паков](/ru/apps/pack/)
