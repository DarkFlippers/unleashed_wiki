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

![Скриншот Pot Tester на Flipper Zero](/pack/screens/gbhobbytech_pot_tester.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Автор** | Enlighten Tech |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/gbhobbytech/flipper-pot-tester" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите изолированный обесточенный потенциометр к контакту `6` (`PB2`, крайний/VCC), контакту `7` (`PC3`, бегунок) и контакту `8` (`GND`, крайний/GND) — никогда не подавайте внешнее напряжение и не подключайте запитанные или цифровые модули.
- Откройте `Apps → GPIO → Testers → Pot Tester` и дважды нажмите `OK` в главном меню для схемы подключения (`Left`/`Right` листает справку).
- Выберите `Live Test` (фиксация крайних положений, позиция/АЦП в реальном времени; удержание `OK` для перекалибровки), `Sweep Analysis` (3 плавных прохода по 3–5 с для поиска дефектных зон) или `Identify Pot` (крайние точки + середина для оценки сопротивления и характеристики).
- Для `Calibration` отключите потенциометр, подключите резистор `4.7`, `10`, `22` или `47 kΩ` между объединёнными контактами `6`+`7` и контактом `8` и выполните замер; калибровка сохраняется в `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Заметки пака

Тестер пассивных потенциометров (подтяжка PB2 + АЦП PC3) — индикатор положения в реальном времени, 3-проходный анализ, определение сопротивления/характеристики и калибровка эталонным резистором.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/gbhobbytech/flipper-pot-tester)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Все приложения паков](/ru/apps/pack/)
