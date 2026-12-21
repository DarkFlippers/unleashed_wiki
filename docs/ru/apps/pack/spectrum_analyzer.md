---
title: "Spectrum Analyzer"
description: "Отображает спектрограмму для визуального анализа радиосигналов вокруг вас."
pack: base
category: "Sub-GHz"
appid: "spectrum_analyzer"
lastUpdated: false
original: ["https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer"]
---
# Spectrum Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spectrum_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Отображает спектрограмму для визуального анализа радиосигналов вокруг вас.

![Скриншот Spectrum Analyzer на Flipper Zero](/pack/screens/spectrum_analyzer.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Подпапка** | `Analyzers` |
| **Путь на SD** | `/ext/apps/Sub-GHz/Analyzers/spectrum_analyzer.fap` |
| **Автор** | @xMasterX & @theY4Kman & @ALEEF02 & @LittleHelper00 (original by @jolcese) |
| **Версия** | `1.6` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/spectrum_analyzer) |

## Как пользоваться

- Откройте `Apps → Sub-GHz → Analyzers → Spectrum Analyzer`, чтобы видеть график амплитуды Sub-GHz-сигналов по частотам в реальном времени.
- Используйте `Left`/`Right` для смены диапазонов, `Up`/`Down` для масштаба, `OK` для настройки ширины полосы обзора и долгое нажатие `OK` для переключения режима `DEFAULT`/`NARROW` (58 кГц).
- Короткие всплески отображаются в постоянной метке пика `Last:`; настройки отображения сохраняются автоматически при выходе.

## Заметки пака

Режим Ultra Narrow, сканирование несмежных каналов и множество улучшений от @ALEEF02 и @LittleHelper00.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/jolcese/flipperzero-firmware/tree/spectrum/applications/spectrum_analyzer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spectrum_analyzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/spectrum_analyzer)
- [← Все приложения паков](/ru/apps/pack/)
