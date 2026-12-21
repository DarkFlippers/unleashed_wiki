---
title: "Pause Timer"
description: "Ставит воспроизведение на паузу по окончании рекламной паузы."
pack: extra
category: "Infrared"
appid: "pause_timer"
lastUpdated: false
original: ["https://github.com/Matt-London/pause_timer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pause_timer"]
---
# Pause Timer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pause_timer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Ставит воспроизведение на паузу по окончании рекламной паузы.

![Скриншот Pause Timer на Flipper Zero](/pack/screens/pause_timer.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/pause_timer.fap` |
| **Автор** | Matt-London |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/pause_timer) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Matt-London/pause_timer" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → Pause Timer` и нажмите `LEARN`, чтобы записать ИК-команду (например, паузу или выключение) с вашего пульта (не сохраняется между запусками).
- Задайте время обратного отсчёта и нажмите `START`; держите ИК-светодиод Flipper направленным на ТВ или медиаплеер для отправки команды по истечении таймера.
- Поддерживается питание `5V` на GPIO (контакт 1) для внешнего ИК-передатчика.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Matt-London/pause_timer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pause_timer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pause_timer)
- [← Все приложения паков](/ru/apps/pack/)
