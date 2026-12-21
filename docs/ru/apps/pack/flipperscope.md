---
title: "Scope"
description: "Осциллограф: подайте сигнал напряжением от 0 до 2,5 В на пин 16/PC0 и землю на пин 18/GND."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Осциллограф: подайте сигнал напряжением от 0 до 2,5 В на пин 16/PC0 и землю на пин 18/GND.

![Скриншот Scope на Flipper Zero](/pack/screens/flipperscope.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Автор** | anfractuosity |
| **Версия** | `0.4` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flipperscope) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/anfractuosity/flipperscope" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите входной сигнал (от `0V` до `2.5V` макс.) к контакту 16 (`PC0`), а землю — к контакту 18 (`GND`).
- Откройте `Apps → GPIO → Testers → Scope`, настройте `Time period`, `Scale`, `FFT window` и `Measurement` в `Setup`, затем выберите `Run`.
- Нажмите `OK`, чтобы приостановить или возобновить осциллограмму; измеряет частоту (Гц), min/max/`Vpp` напряжение и выполняет спектральный FFT-анализ.
- Сохранённые записи `.dat` содержат сырые 16-битные беззнаковые отсчёты АЦП в little-endian (`<H`), переводимые в вольты по формуле `(raw / 2500) * 2.5 V`.

## Заметки пака

Исправлены проблемы с furi_bus от @xMasterX.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/anfractuosity/flipperscope)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipperscope)
- [← Все приложения паков](/ru/apps/pack/)
