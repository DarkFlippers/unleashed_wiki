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

- Откройте `Apps → Tools → Clocks → DCF77 Transmitter`, выберите сигнал времени (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` или `HBG`) в `Signal & LF` и нажмите `Start`.
- В разделе `Advanced` можно настроить `Time warp` (пауза, обратный ход или ускорение времени), `Tx Ratio` или произвольную НЧ-частоту (`20–200 kHz`).
- Включите выходы `SubGHz` или `Debug` (настраиваемые GPIO baseband/RF, светодиод, зуммер); настройки сохраняются в `/ext/apps_data/dcf77`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/arha/flipper-dcf77)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Все приложения паков](/ru/apps/pack/)
