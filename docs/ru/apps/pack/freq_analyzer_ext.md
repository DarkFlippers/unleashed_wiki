---
title: "Frequency Analyzer"
description: "Анализатор частот Sub-GHz, вынесенный из прошивки Unleashed, с поддержкой внешних модулей CC1101."
pack: extra
category: "Sub-GHz"
appid: "freq_analyzer_ext"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext"]
---
# Frequency Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/freq_analyzer_ext.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Анализатор частот Sub-GHz, вынесенный из прошивки Unleashed, с поддержкой внешних модулей CC1101.

![Скриншот Frequency Analyzer на Flipper Zero](/pack/screens/freq_analyzer_ext.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Подпапка** | `Analyzers` |
| **Путь на SD** | `/ext/apps/Sub-GHz/Analyzers/freq_analyzer_ext.fap` |
| **Автор** | bolknote |
| **Версия** | `1.3` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/hangman) |

## Как пользоваться

- Откройте `Apps → Sub-GHz → Analyzers → Frequency Analyzer` и нажмите кнопку на ближайшем Sub-GHz передатчике, чтобы измерить его частоту и уровень сигнала.
- При желании подключите внешний CC1101 по `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` и `5V GPIO (pin 1)`; пользовательские списки загружаются из `/ext/subghz/assets/setting_user`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Все приложения паков](/ru/apps/pack/)
