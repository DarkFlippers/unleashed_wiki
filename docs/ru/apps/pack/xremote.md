---
title: "Cross Remote"
description: "Отправка серии команд в одно нажатие."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Отправка серии команд в одно нажатие.

![Скриншот Cross Remote на Flipper Zero](/pack/screens/xremote.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/xremote.fap` |
| **Автор** | Leedave |
| **Версия** | `3.5` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/leedave/flipper-zero-cross-remote" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → Cross Remote`, выберите `New Command Chain` и соберите цепочку из шагов `Infrared` (`.ir` из `/ext/infrared`), `SubGhz` (`.sub`) и `Pause`.
- Запускайте и редактируйте сохранённые цепочки в `/ext/apps_data/xremote` через `Run Saved Command` или `Edit / Delete Command`.
- Настраивайте `IR time ms`, `SubG. time ms` (только для кодированных сигналов; RAW воспроизводится полностью), `Loop transmit`, `LED FX` и `External IR & 5V on GPIO` (`pin 1`) в настройках.
- Внимание: перемещение, переименование или удаление используемых файлов `.sub` сломает шаги Sub-GHz в существующих цепочках.

## Заметки пака

Макро-пульт в одно нажатие: отправляет несколько команд ИК и Sub-GHz.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/leedave/flipper-zero-cross-remote)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Все приложения паков](/ru/apps/pack/)
