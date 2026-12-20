---
title: "Fake Chip Detector"
description: "Проверка, действительно ли I2C-датчик является заявленной микросхемой, ещё до пайки."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Проверка, действительно ли I2C-датчик является заявленной микросхемой, ещё до пайки.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Автор** | hleserg |
| **Версия** | `0.13` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите I2C-датчик (сначала землю, строго 3.3V): контакт 8 → GND, контакт 9 → 3V3, контакт 15 → SDA, контакт 16 → SCL.
- Откройте `Apps → GPIO → Programmers → Fake Chip Detector` и выберите `Scan I2C bus` или `Scan 1-Wire` (подробнее в `How to wire`).
- Используйте `Live tests`, `UART self-test` и `Settings` для настройки скорости опроса, уведомлений и автосохранения логов.

## Заметки пака

Читает заводской регистр ID датчика по I2C, чтобы определить его подлинность.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/hleserg/flipper-fake-chip-detector)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Все приложения паков](/ru/apps/pack/)
