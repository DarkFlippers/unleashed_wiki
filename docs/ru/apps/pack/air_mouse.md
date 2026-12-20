---
title: "[BMI/LSM] Air Mouse"
description: "Управление курсором компьютерной мыши наклонами Flipper Zero с помощью внешнего IMU-датчика BMI160 или LSM6DS3 через GPIO."
pack: extra
category: "GPIO"
appid: "air_mouse"
lastUpdated: false
original: ["https://github.com/ginkage/FlippAirMouse/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse"]
---
# [BMI/LSM] Air Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/air_mouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Управление курсором компьютерной мыши наклонами Flipper Zero с помощью внешнего IMU-датчика BMI160 или LSM6DS3 через GPIO.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `VGM` |
| **Путь на SD** | `/ext/apps/GPIO/VGM/air_mouse.fap` |
| **Автор** | ginkage |
| **Версия** | `1.4` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/air_mouse) |

## Как пользоваться

- Подключите внешний IMU-датчик BMI160 или LSM6DS3 по I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`), затем откройте `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Сначала выполните `Calibration` (сохраняется в `/ext/apps_data/air_mouse/calibration.data`), затем выберите `Bluetooth` или `USB`, чтобы управлять курсором наклонами.
- Используйте `Clear Bluetooth Pairings` при сопряжении с новым хостом.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/ginkage/FlippAirMouse/)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Все приложения паков](/ru/apps/pack/)
