---
title: "Timed Remote"
description: "Отправка ИК-команд по таймеру."
pack: extra
category: "Infrared"
appid: "timed_remote"
lastUpdated: false
original: ["https://github.com/anders-dc/timed-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/timed-remote"]
---
# Timed Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/timed_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Отправка ИК-команд по таймеру.

![Скриншот Timed Remote на Flipper Zero](/pack/screens/timed_remote.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/timed_remote.fap` |
| **Автор** | A. Damsgaard |
| **Версия** | `0.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/timed_remote) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/anders-dc/timed-remote" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → Timed Remote` и выберите сохранённый файл `.ir` и сигнал из `/ext/infrared/`.
- Выберите `Countdown` (задержка `HH:MM:SS`) или `Scheduled` (точное время суток) и настройте `Repeat` (`Off`, `Unlimited` или `1`–`99` в режиме таймера).
- Нажмите `>> Start Timer <<` и держите ИК-светодиод направленным на цель; нажмите `Back` в любой момент для отмены.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/anders-dc/timed-remote)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/timed-remote)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/timed_remote)
- [← Все приложения паков](/ru/apps/pack/)
