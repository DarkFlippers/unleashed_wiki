---
title: "Pinball0"
description: "Настольный пинбол с флипперами, бамперами и таблицей рекордов."
pack: extra
category: "Games"
appid: "pinball0"
lastUpdated: false
original: ["https://github.com/rdefeo/pinball0", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0"]
---
# Pinball0

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pinball0.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Игры / Arcade</span>
</div>

Настольный пинбол с флипперами, бамперами и таблицей рекордов.

![Скриншот Pinball0 на Flipper Zero](/pack/screens/pinball0.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Игры |
| **Подпапка** | `Arcade` |
| **Путь на SD** | `/ext/apps/Games/Arcade/pinball0.fap` |
| **Автор** | Roberto De Feo |
| **Версия** | `0.5.2` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/pinball0) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/rdefeo/pinball0" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Games → Arcade → Pinball0` и выберите стол (стандартные и пользовательские JSON-столы хранятся в `/apps_assets/pinball0/tables`).
- Управление: `OK` запускает шарик, `Left`/`Right` управляют флипперами, `Back` возвращает в меню или выходит, `Up` встряхивает стол (макс. 1 раз/с; 3-й толчок вызывает тильт и потерю шара при включённом `tilt_detect`).
- Выберите `SETTINGS` (последний пункт в списке столов) для настройки звука, светодиода, вибрации и отладки (`Up`/`Down` навигация, `OK` переключение; сохраняется в `/data/.pinball0.conf`).
- Меню автоматически закрывается через ~2 минуты бездействия для экономии заряда.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/rdefeo/pinball0)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pinball0)
- [← Все приложения паков](/ru/apps/pack/)
