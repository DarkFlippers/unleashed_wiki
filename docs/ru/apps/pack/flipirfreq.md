---
title: "FlipIRFreq"
description: "Передача ИК-сигналов с несущей или в режиме низкочастотных импульсов (пакетный или непрерывный вывод)."
pack: extra
category: "Infrared"
appid: "flipirfreq"
lastUpdated: false
original: ["https://github.com/jsammarco/FlipIRFreq", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq"]
---
# FlipIRFreq

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipirfreq.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Передача ИК-сигналов с несущей или в режиме низкочастотных импульсов (пакетный или непрерывный вывод).

![Скриншот FlipIRFreq на Flipper Zero](/pack/screens/flipirfreq.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/flipirfreq.fap` |
| **Автор** | jsammarco |
| **Версия** | `0.2` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/jsammarco/FlipIRFreq" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → FlipIRFreq` и задайте `Signal Type`: `CARR` (`10 kHz`–`1 MHz`) или `PULSE` (`10.0 Hz`–`500.0 Hz`).
- Настройте `Frequency` кнопками `Left`/`Right` (`CARR`: короткое ±`100 Hz`, удержание ±`1 kHz`; `PULSE`: короткое ±`0.1 Hz`, удержание ±`1.0 Hz`), `Duty Cycle` (`1%`–`99%`) и `Burst Time` (`1 ms`–`5000 ms` для `BURST` против `CONT`).
- Выберите `IR Output` (`AUTO`, `INT` или `EXT` на GPIO `PA7`, контакт 2) и нажмите `Transmit` (кнопка сменится на `STOP` во время передачи).
- Настройки сохраняются между запусками в `/ext/apps_data/flipirfreq/flipirfreq.settings`.

## Заметки пака

Передача ИК с несущей или низкочастотными импульсами с настройкой частоты, скважности и режима вывода.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/jsammarco/FlipIRFreq)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq)
- [← Все приложения паков](/ru/apps/pack/)
