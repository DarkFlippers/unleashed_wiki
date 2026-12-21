---
title: "SubGHz Signal Generator"
description: "Генератор сигналов Sub-GHz для Flipper Zero."
pack: extra
category: "Sub-GHz"
appid: "subghz_signal_gen"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_signal_generator"]
---
# SubGHz Signal Generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_signal_gen.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Генератор сигналов Sub-GHz для Flipper Zero.

![Скриншот SubGHz Signal Generator на Flipper Zero](/pack/screens/subghz_signal_gen.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/subghz_signal_gen.fap` |
| **Автор** | @RocketGod-git |
| **Версия** | `0.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- При использовании внешнего модуля CC1101 (поддерживается `5V` на `pin 1`) подключите его к разъёму GPIO до запуска приложения.
- Откройте `Apps → Sub-GHz → SubGHz Signal Generator` и выберите частоту в диапазонах `300–348 MHz`, `387–464 MHz` или `779–928 MHz`.
- Нажимайте `Left`/`Right` для перехода между разрядами частоты и `Up`/`Down` для изменения выбранной цифры (значения вне диапазона автокорректируются).
- Выберите режим модуляции/сигнала (например, непрерывная несущая OOK 650 кГц) и запустите или остановите передачу на экране.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/RocketGod-Git/Flipper-Zero-SubGHz-Signal-Generator)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_signal_generator)
- [← Все приложения паков](/ru/apps/pack/)
