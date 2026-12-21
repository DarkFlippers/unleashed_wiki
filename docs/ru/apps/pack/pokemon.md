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

![Скриншот Pokemon Trade Tool на Flipper Zero](/pack/screens/pokemon.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/pokemon.fap` |
| **Автор** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Версия** | `[2, 3]` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/pokemon) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите кабель Game Boy Color Link (или модуль GB Link) к GPIO Flipper и назначьте `SI`/`SO` в `Select EXT Pinout`.
- Откройте `Apps → GPIO → Pokemon Trade Tool` и выберите `Gen I (R/B/Y non-JPN)` или `Gen II (G/S/C non-JPN)` — НЕ обменивайтесь с японскими картриджами, это может повредить или стереть сохранения.
- Настройте покемона, кличку, уровень, атаки, EV/IV, имя/ID тренера, типы Gen I или предмет, шайни, пол, покерус и форму Аноуна для Gen II.
- Запустите `Trade PKMN` (переданные покемоны остаются в памяти Flipper, их можно отредактировать и отправить обратно) или используйте `Reset Connection` для сброса соединения.

## Заметки пака

Обновления от R4g3D.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pokemon)
- [← Все приложения паков](/ru/apps/pack/)
