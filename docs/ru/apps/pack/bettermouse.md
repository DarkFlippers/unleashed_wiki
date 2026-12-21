---
title: "Better Mouse"
description: "USB-мышь с настоящим движком движения: плавное ускорение, точные диагонали, режим прокрутки и опциональная инерция."
pack: extra
category: "USB"
appid: "bettermouse"
lastUpdated: false
original: ["https://github.com/Timon-sys/Bettermouse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bettermouse"]
---
# Better Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bettermouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

USB-мышь с настоящим движком движения: плавное ускорение, точные диагонали, режим прокрутки и опциональная инерция.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | USB |
| **Путь на SD** | `/ext/apps/USB/bettermouse.fap` |
| **Автор** | timon |
| **Версия** | `1.2` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/bettermouse) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Timon-sys/Bettermouse" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите Flipper по USB и откройте `Apps → USB → Better Mouse`; приложение сразу запускается в режим плавной мыши с фиксированной частотой опроса.
- Управление: крестовина перемещает курсор (диагонали нормализованы), `OK` — левый клик, удержание `OK` включает фиксацию перетаскивания (повторное `OK` отпускает), короткое `Back` — правый клик, удержание `Back` + `OK` переключает режим прокрутки, удержание `Back` `0.8s` открывает меню.
- Настройте скорости, ускорение, скорость прокрутки, частоту отчётов (по умолчанию `50 Hz`; повысьте для снятия int8 HID-ограничения ~`6350 px/s`), режим скольжения, инверсию Y/прокрутки и виброотклик кликов в `Settings`.
- Настройки сохраняются в `/ext/apps_data/bettermouse/bettermouse.settings`; нажмите `Back` в меню для выхода.

## Заметки пака

Пульт USB-мыши с ускорением, диагоналями, прокруткой и инерцией.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Timon-sys/Bettermouse)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bettermouse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/bettermouse)
- [← Все приложения паков](/ru/apps/pack/)
