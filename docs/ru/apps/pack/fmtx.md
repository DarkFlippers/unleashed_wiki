---
title: "FM TX"
description: "Экспериментальная передача MP3-аудио в FM-диапазоне через CC1101."
pack: extra
category: "Sub-GHz"
appid: "fmtx"
lastUpdated: false
original: ["https://github.com/yo3gnd/fmtx", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmtx"]
---
# FM TX

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmtx.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Экспериментальная передача MP3-аудио в FM-диапазоне через CC1101.

![Скриншот FM TX на Flipper Zero](/pack/screens/fmtx.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/fmtx.fap` |
| **Автор** | @yo3gnd |
| **Версия** | `0.0.10` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/fmtx) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/yo3gnd/fmtx" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → FM TX`, выберите файл `.mp3` через `Choose file` или подключите USB для потоковой передачи моно USB-аудио `48 kHz` с хоста.
- Задайте `Transmit frequency` в `Settings` и нажмите `Start` для вещания через встроенный CC1101 или внешний передатчик.
- Настройте портативный радиоприёмник или рацию на ту же частоту для прослушивания (демонстрационная FSK/PDM FM-модуляция).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/yo3gnd/fmtx)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmtx)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fmtx)
- [← Все приложения паков](/ru/apps/pack/)
