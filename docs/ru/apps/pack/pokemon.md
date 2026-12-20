---
title: "Pokemon Trade Tool"
description: "Обмен покемонами между Flipper Zero и Game Boy; поддерживаются неяпонские игры 1-го и 2-го поколений."
pack: extra
category: "GPIO"
appid: "pokemon"
lastUpdated: false
original: ["https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading"]
---
# Pokemon Trade Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pokemon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Обмен покемонами между Flipper Zero и Game Boy; поддерживаются неяпонские игры 1-го и 2-го поколений.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/pokemon.fap` |
| **Автор** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Версия** | `[2, 3]` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/pokemon) |

## Как пользоваться

- Подключите кабель связи Game Boy к настраиваемым контактам GPIO Flipper и назначьте `SI`/`SO` в разделе `Select EXT Pinout`.
- Откройте `Apps → GPIO → Pokemon Trade Tool`, выберите `Gen I (R/B/Y non-JPN)` или `Gen II (G/S/C non-JPN)` и задайте `Select Types`, `Select Moves` и пол.
- Выберите `Trade PKMN` для обмена с Game Boy или `Reset Connection`, если соединение нужно перезапустить.

## Заметки пака

Обновления от R4g3D.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pokemon)
- [← Все приложения паков](/ru/apps/pack/)
