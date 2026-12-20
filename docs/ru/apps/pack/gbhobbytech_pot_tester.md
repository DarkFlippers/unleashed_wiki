---
title: "Pot Tester"
description: "Тестирование пассивных потенциометров и анализ их электрических характеристик."
pack: extra
category: "GPIO"
appid: "gbhobbytech_pot_tester"
lastUpdated: false
original: ["https://github.com/gbhobbytech/flipper-pot-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester"]
---
# Pot Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_pot_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестирование пассивных потенциометров и анализ их электрических характеристик.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Автор** | Enlighten Tech |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите пассивный потенциометр к Flipper: `B2` (контакт 6, подтяжка), `C3` (контакт 7, АЦП) и GND.
- Откройте `Apps → GPIO → Testers → Pot Tester` для отображения шкалы положения, запуска 3-проходного анализа и определения сопротивления и характеристики (taper).
- Выполните калибровку по эталонному резистору; данные калибровки сохраняются в `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Заметки пака

Тестер пассивных потенциометров (подтяжка PB2 + АЦП PC3) — индикатор положения в реальном времени, 3-проходный анализ, определение сопротивления/характеристики и калибровка эталонным резистором.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/gbhobbytech/flipper-pot-tester)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Все приложения паков](/ru/apps/pack/)
