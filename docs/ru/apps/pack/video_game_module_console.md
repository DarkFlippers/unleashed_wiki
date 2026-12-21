---
title: "Video Game Module Console"
description: "Консоль Flipper Zero для рендеринга игрового изображения и перенаправления ввода через Video Game Module."
pack: extra
category: "GPIO"
appid: "video_game_module_console"
lastUpdated: false
original: ["https://github.com/jblanked", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vgm_console"]
---
# Video Game Module Console

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/video_game_module_console.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Консоль Flipper Zero для рендеринга игрового изображения и перенаправления ввода через Video Game Module.

![Скриншот Video Game Module Console на Flipper Zero](/pack/screens/video_game_module_console.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `VGM` |
| **Путь на SD** | `/ext/apps/GPIO/VGM/video_game_module_console.fap` |
| **Автор** | JBlanked |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/video_game_module_console) |

## Как пользоваться

- Прошейте Video Game Module вспомогательной прошивкой и подключите его к Flipper по GPIO UART (`TX` 13 / `RX` 14).
- Откройте `Apps → GPIO → VGM → Video Game Module Console` и выберите `Run` для вывода изображения с VGM и передачи нажатий кнопок Flipper.

## Заметки пака

Прошейте VGM специальной прошивкой (см. ссылку).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/jblanked)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vgm_console)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/video_game_module_console)
- [← Все приложения паков](/ru/apps/pack/)
