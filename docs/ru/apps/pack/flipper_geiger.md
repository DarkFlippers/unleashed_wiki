---
title: "[J305] Geiger Counter"
description: "Работает со счётчиком Гейгера J305 на внешней плате."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Работает со счётчиком Гейгера J305 на внешней плате.

![Скриншот [J305] Geiger Counter на Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Автор** | @nmrr |
| **Версия** | `1.5` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/flipper_geiger) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/nmrr/flipperzero-geigercounter" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите внешнюю плату счётчика Гейгера J305 к `5V` (контакт 1), `GND` и входу импульсов `A7` (контакт 2); поставьте перемычку между `A4` и `A7` для теста без платы.
- Откройте `Apps → GPIO → Sensors → [J305] Geiger Counter`, чтобы смотреть текущий счёт, автомасштабируемые графики и несколько уровней зума; логи с метками времени сохраняются в `/ext/geiger-*.csv`.
- Трубка J305 регистрирует только бета- и гамма-излучение (без альфа-лучей); значения `Sv`/`Rad` используют коэффициент пересчёта `0.0081` для гамма-фона и являются ориентировочными.

## Заметки пака

Работает с внешним модулем!

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/nmrr/flipperzero-geigercounter)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_geiger)
- [← Все приложения паков](/ru/apps/pack/)
