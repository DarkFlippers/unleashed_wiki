---
title: "[BME280] Vario"
description: "Вариометр для парапланеризма и походов на базе датчика давления BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Вариометр для парапланеризма и походов на базе датчика давления BME280.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Автор** | xumbax |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите датчик давления BME280 по I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`).
- Откройте `Apps → GPIO → Sensors → [BME280] Vario` для отслеживания скорости подъёма/снижения и высоты; логи сеансов сохраняются в `/ext/VarioLog.csv`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/xumbax/flipper-vario)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Все приложения паков](/ru/apps/pack/)
