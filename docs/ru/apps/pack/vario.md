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

![Скриншот [BME280] Vario на Flipper Zero](/pack/screens/vario.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Автор** | xumbax |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/xumbax/flipper-vario" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите BME280 или BMP280 по I2C (автоопределение `0x76`/`0x77`): `pin 9` (`3.3V`)→`VCC`, `pin 11`→`GND`, `pin 16` (`C0`)→`SCL`, `pin 15` (`C1`)→`SDA`.
- Откройте `Apps → GPIO → Sensors → [BME280] Vario`, чтобы видеть высоту, вертикальную скорость с фильтром Калмана (шкала `±5 m/s` и график ~228 с), температуру и давление.
- На главном экране нажмите `Up` для отключения звука (`M` = без звука), `Down` для постоянной подсветки, `OK` для меню и `Back` для выхода.
- Корректируйте высоту через `Correct Alt.` в меню (`Up`/`Down` ±10 м, `OK` применить); `/ext/VarioLog.csv` записывается каждые 30 с и очищается при каждом запуске.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/xumbax/flipper-vario)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Все приложения паков](/ru/apps/pack/)
