---
title: "IconEdit"
description: "Рисование и редактирование 1-битных пиксельных иконок прямо на Flipper Zero с сохранением на SD-карту."
pack: extra
category: "Tools"
appid: "iconedit"
lastUpdated: false
original: ["https://github.com/rdefeo/iconedit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit"]
---
# IconEdit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iconedit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты / Editors</span>
</div>

Рисование и редактирование 1-битных пиксельных иконок прямо на Flipper Zero с сохранением на SD-карту.

![Скриншот IconEdit на Flipper Zero](/pack/screens/iconedit.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Подпапка** | `Editors` |
| **Путь на SD** | `/ext/apps/Tools/Editors/iconedit.fap` |
| **Автор** | Roberto De Feo |
| **Версия** | `0.7.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/iconedit) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/rdefeo/iconedit" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Editors → IconEdit`, чтобы создавать и редактировать статические и анимированные 1-битные иконки до `128×64` (прокручиваемый холст при >32 пикс.) с помощью пикселей, линий, кругов и прямоугольников.
- Управляйте кадрами анимации (вставка, дублирование, удаление, частота кадров) и просматривайте предпросмотр с паузой, масштабированием и покадровым шагом.
- Открывайте файлы `.png` или `.bmx` и сохраняйте как `.png`, многокадровый `.c`, `.bmx` или `.xbm` в `/ext/apps_data/iconedit/` (анимации экспортируются пронумерованными файлами `.png`/`.xbm` в подпапку).
- Передавайте `.c`-иконки прямо на ПК по USB (или принимайте бинарные `.png`/`.bmx` через Python-скрипт из репозитория), не вынимая SD-карту.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/rdefeo/iconedit)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/iconedit)
- [← Все приложения паков](/ru/apps/pack/)
