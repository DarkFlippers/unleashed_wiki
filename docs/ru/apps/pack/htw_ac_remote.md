---
title: "HTW"
description: "ИК-пульт для кондиционеров HTW."
pack: extra
category: "Infrared"
appid: "htw_ac_remote"
lastUpdated: false
original: ["https://github.com/sokogen/flipperzero-htw-ac-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/htw_ac_remote"]
---
# HTW

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/htw_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт / ACs</span>
</div>

ИК-пульт для кондиционеров HTW.

![Скриншот HTW на Flipper Zero](/pack/screens/htw_ac_remote.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Подпапка** | `ACs` |
| **Путь на SD** | `/ext/apps/Infrared/ACs/htw_ac_remote.fap` |
| **Автор** | sokogen |
| **Версия** | `1.2` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/htw_ac_remote) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/sokogen/flipperzero-htw-ac-remote" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → ACs → HTW` (вертикальная ориентация) и направьте ИК-светодиод Flipper на кондиционер HTW.
- Переходите по строкам кнопками `Up`/`Down`, по кнопкам в строке — `Left`/`Right`, `OK` активирует/выбирает, `Back` возвращает или выходит.
- Настраивайте `Mode` (`Off`/`Cool`/`Auto`/`Dry`/`Heat`/`Fan`), `Fan` (`Auto`/`Low`/`Med`/`High`), температуру (`17–30°C` через `-`/`+`) и функции (`Swing`, `Turbo`, `Fresh`, `LED`, `Clean`).
- Используйте `Timer` (`Left`/`Right` от `0.5h` до `24h`, `OK` для отправки) для авто-включения/выключения и включите `Save state` в `Setup` для сохранения в `/ext/apps_data/htw_ac_remote/state.txt`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/sokogen/flipperzero-htw-ac-remote)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/htw_ac_remote)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/htw_ac_remote)
- [← Все приложения паков](/ru/apps/pack/)
