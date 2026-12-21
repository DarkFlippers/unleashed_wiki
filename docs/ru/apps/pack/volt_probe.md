---
title: "Volt Probe"
description: "Вольтметр, тестер предохранителей и силовой пробник для GPIO Flipper Zero. АЦП 0–2,048 В напрямую, ×6/×11 с внешним делителем. Проверка предохранителей — только по наличию напряжения (не омметр). Проверено на реальном оборудовании."
pack: extra
category: "GPIO"
appid: "volt_probe"
lastUpdated: false
original: ["https://github.com/Leeak82/Volt-Probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe"]
---
# Volt Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/volt_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Вольтметр, тестер предохранителей и силовой пробник для GPIO Flipper Zero. АЦП 0–2,048 В напрямую, ×6/×11 с внешним делителем. Проверка предохранителей — только по наличию напряжения (не омметр). Проверено на реальном оборудовании.

![Скриншот Volt Probe на Flipper Zero](/pack/screens/volt_probe.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/volt_probe.fap` |
| **Автор** | Anthony Lee |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Leeak82/Volt-Probe" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → GPIO → Testers → Volt Probe` и сначала прочтите `Wiring & Safety`; проверьте работу на известном источнике (например, батарейке AA 1.5 В на `x1` `PA7`) до работы с авто.
- В `Voltmeter` выбирайте измерительный пин кнопками `Up`/`Down` (`PA7`/`2`, `PA6`/`3`, `PA4`/`4`, `PC3`/`7`, `PC1`/`15`, `PC0`/`16`), диапазон — `Left`/`Right`, фиксацию — `OK`.
- Диапазоны: `x1` напрямую (`0`–`2.048 V`, никогда не подавайте выше `3.3 V` на пин), `x6` (делитель `10k`+`2k`, ~`12.29 V`), `x11` (`10k`+`1k`, ~`22.53 V`).
- Для `Fuse Tester` (питание выключено, предохранитель извлечён) соберите цепь `3V3` (`pin 9`) → `1k` → предохранитель → `PA7` (`pin 2`) с подтяжкой `10k` к `GND` (проверка напряжением, не омметр).
- Используйте `Power Probe` только для слаботочных выходов `5V`/`3.3V`/`PB2` (макс. 20 мА на пинах 3.3V; нельзя питать моторы или лампы).

## Заметки пака

GPIO-вольтметр (0–2,048 В напрямую, делитель ×6/×11), тестер предохранителей и пробник питания 5V/3.3V/PB2 + исправления выхода, АЦП/GPIO и интерфейса.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Leeak82/Volt-Probe)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← Все приложения паков](/ru/apps/pack/)
