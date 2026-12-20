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

- Откройте `Apps → Sub-GHz → Sensors → wM-Buster`, настройте `Mode` (T1/C1/T+C/S1), `Filter`, `Sort by` и `Module` в `Settings`, затем запустите `Scan` (только приём).
- Добавьте ключи AES-128 mode 5 в `Keys` и включите `Log to SD`, чтобы сохранять захваты в `/ext/apps_data/wmbuster`.
- При желании подключите внешний радиомодуль по `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` с `5V GPIO (pin 1)`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/i12bp8/wmbuster)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Все приложения паков](/ru/apps/pack/)
