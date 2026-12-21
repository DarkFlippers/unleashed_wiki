---
title: "TPMS Bridge"
description: "Чтение автомобильных датчиков давления в шинах (TPMS): 39 протоколов, давление, температура и уровень сигнала."
pack: extra
category: "Sub-GHz"
appid: "tpms_bridge"
lastUpdated: false
original: ["https://github.com/VishovVladimir/flipper-zero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge"]
---
# TPMS Bridge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms_bridge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Чтение автомобильных датчиков давления в шинах (TPMS): 39 протоколов, давление, температура и уровень сигнала.

![Скриншот TPMS Bridge на Flipper Zero](/pack/screens/tpms_bridge.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/Sub-GHz/Sensors/tpms_bridge.fap` |
| **Автор** | Vishov Vladimir |
| **Версия** | `1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/tpms_bridge) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/VishovVladimir/flipper-zero-tpms" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Sensors → TPMS Bridge`, чтобы одновременно сканировать 39 автомобильных протоколов TPMS через CC1101.
- Просматривайте обнаруженные датчики с уровнем сигнала на экране и открывайте любую запись для просмотра давления, температуры и подробностей.
- Декодированные кадры также передаются построчным JSON через USB CLI для построения графиков на ПК и экспорта в CSV.
- Примечание: у Jeep/Citroen и Schrader 3039/Subaru SMD3MA4 форматы кадров пересекаются, что может искажать масштаб отображаемого давления.

## Заметки пака

Чтение датчиков давления в шинах TPMS.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/VishovVladimir/flipper-zero-tpms)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/tpms_bridge)
- [← Все приложения паков](/ru/apps/pack/)
