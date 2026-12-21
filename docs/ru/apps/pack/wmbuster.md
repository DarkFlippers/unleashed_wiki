---
title: "wM-Buster"
description: "Приёмник европейского стандарта wM-Bus: T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, драйверы производителей. Только приём (RX-only)."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Приёмник европейского стандарта wM-Bus: T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, драйверы производителей. Только приём (RX-only).

![Скриншот wM-Buster на Flipper Zero](/pack/screens/wmbuster.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Автор** | wm-buster |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/i12bp8/wmbuster" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Sensors → wM-Buster` для пассивного приёма европейских счётчиков wireless M-Bus 868 МГц (строго только приём; используйте только на своих счётчиках).
- Настройте `Mode` (по умолчанию `T+C` декодирует T1 и C1, либо `T1`/`C1`/`S1`), `Filter`, `Sort by` и `Module` в `Settings`, затем запустите `Scan`.
- Выберите любой счётчик в списке RSSI/пакетов, чтобы увидеть разобранные значения EN 13757-3, сырой hex и статистику кадров.
- Добавьте ключи AES-128 mode 5 в `Keys` (или положите `keys.csv` на SD) и включите `Log to SD` для сохранения телеграмм в `/ext/apps_data/wmbuster/` для `wmbusmeters`/`rtl_433`.
- Опциональный внешний CC1101 подключается по `SPI` (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) и `5V` (`pin 1`).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/i12bp8/wmbuster)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Все приложения паков](/ru/apps/pack/)
