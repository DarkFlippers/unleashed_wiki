---
title: "DCF77 Transmitter"
description: "Лаборатория эмуляции радиочасов с поддержкой DCF77, MSF, WWVB, JJY и других стандартов, а также расширенными средствами отладки."
pack: extra
category: "Tools"
appid: "dcf77"
lastUpdated: false
original: ["https://github.com/arha/flipper-dcf77", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77"]
---
# DCF77 Transmitter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты / Clocks</span>
</div>

Лаборатория эмуляции радиочасов с поддержкой DCF77, MSF, WWVB, JJY и других стандартов, а также расширенными средствами отладки.

![Скриншот DCF77 Transmitter на Flipper Zero](/pack/screens/dcf77.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Подпапка** | `Clocks` |
| **Путь на SD** | `/ext/apps/Tools/Clocks/dcf77.fap` |
| **Автор** | @arha |
| **Версия** | `2.0` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/dcf77) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/arha/flipper-dcf77" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Clocks → DCF77 Transmitter`, выберите протокол (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` или `HBG`) в `Signal & LF` и нажмите `Start`.
- В `Advanced` доступны `Time warp` (пауза, обратный ход или масштаб минут в реальную секунду), `Tx Ratio` (передача `x/y` кадров для имитации слабого приёма) и произвольная LF-частота (`20–200 kHz`).
- Дальность встроенного LF на `77.5 kHz` очень мала; попробуйте `125 kHz` (резонансная частота Flipper) вплотную к часам или подключите настроенную ферритовую антенну с транзисторным драйвером к GPIO RF-выходу.
- Включите выходы `SubGHz` (слышно на портативной рации) или `Debug` (настраиваемые GPIO baseband/RF, светодиод, пищалка); настройки сохраняются в `/ext/apps_data/dcf77`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/arha/flipper-dcf77)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Все приложения паков](/ru/apps/pack/)
